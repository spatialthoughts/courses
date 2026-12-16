### Overview

This notebook is an alternative to the `03_extract_ndvi_time_series` notebook. It runs the same workflow, using the [Google Earth Engine Python API](https://developers.google.com/earth-engine/guides/python_install) in place of a local Dask cluster. We extract a per-field, per-date NDVI time series for the field boundaries sampled in the first notebook. All the processing runs on Earth Engine servers, so we don't need to split the work into grid tiles.

Earth Engine finishes much faster than a laptop, but commercial and paid use is billed for the compute it consumes. At the end of this notebook we read the compute used by our export and convert it into an estimated cost.

*Note: You must have a Google Earth Engine account and a Cloud Project registered with Earth Engine to complete this section. If you do not have one, [follow our guide](https://courses.spatialthoughts.com/gee-sign-up.html) to sign up.*

### Overview of the Task

We load the field boundaries as an Earth Engine `FeatureCollection` and build an NDVI `ImageCollection` with the same filtering, masking and scaling steps as the original notebook. We then use `reduceRegions()` to compute the mean NDVI and a count of valid pixels for each field on each date. The post-processing also runs on the server. The final CSV is created by a batch export to Google Drive.

### Setup

Determine our runtime environment and connect to Google Drive if needed.


```python
import os

if 'COLAB_RELEASE_TAG' in os.environ:
    environment = 'colab'
    if os.environ.get('VERTEX_PRODUCT') == 'COLAB_ENTERPRISE':
        environment = 'colab_enterprise'
else:
    environment = 'local'

# Set to True to use Google Drive for data storage in Colab
use_google_drive = True

# Google Drive is available only in 'colab' environment
if environment == 'colab' and use_google_drive:
    from google.colab import drive
    drive.mount('/content/drive')
    drive_folder_root = 'MyDrive'
    drive_data_folder = 'python-remote-sensing/ndvi_time_series'
    drive_folder_path = os.path.join('/content/drive', drive_folder_root, drive_data_folder)
    data_folder = drive_folder_path
    output_folder = drive_folder_path
else:
    data_folder = 'data'
    output_folder = 'data'

if not os.path.exists(data_folder):
    os.makedirs(data_folder)
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

print(f'Environment: {environment}')
print(f'Data folder: {data_folder}')
print(f'Output folder: {output_folder}')
```

Import all required libraries. The Earth Engine API (`earthengine-api`) comes pre-installed on Colab. Local runtimes are expected to have it installed already.


```python
import ee
import geopandas as gpd
import os
import time
```

### Initialize Earth Engine

Replace the value of the `cloud_project` variable with your own project id that is linked with GEE. Unlike the XEE notebook in Module 3, we use the standard endpoint here, not the [High-Volume Endpoint](https://developers.google.com/earth-engine/guides/processing_environments#high-volume_endpoint). This workflow does most of its processing on the server and finishes with a batch export, which the standard endpoint is designed for.


```python
cloud_project = 'spatialthoughts' # replace with your project id

try:
    ee.Initialize(project=cloud_project)
except Exception:
    ee.Authenticate()
    ee.Initialize(project=cloud_project)
```

### Load Field Boundaries

Load the field boundaries saved by the first notebook. We don't need the grid from the second notebook, as Earth Engine handles splitting the work across its servers.


```python
ftw_edition = 1

fields_filepath = os.path.join(data_folder, f'field_boundaries_v{ftw_edition}.gpkg')
if not os.path.exists(fields_filepath):
    print(f'Field boundaries file not found at {fields_filepath}.',
          'Using default field boundaries.')
    fields_filepath = (
        'https://storage.googleapis.com/spatialthoughts-public-data'
        '/python-remote-sensing/field_boundaries_v1.gpkg')

fields_gdf = gpd.read_file(fields_filepath)
print(f'{len(fields_gdf)} fields')
```

Convert the GeoDataFrame to an Earth Engine [FeatureCollection](https://developers.google.com/earth-engine/guides/feature_collections). We keep only the `field_id` column and the geometry. This uploads the 100 field polygons with each request, which is fine for a small dataset. For many thousands of fields, upload them as an Earth Engine table asset instead.


```python
fields_fc = ee.FeatureCollection(
    fields_gdf[['field_id', 'geometry']].__geo_interface__)
```

The original notebook loads the data cube in the local UTM zone. We find the matching CRS so that Earth Engine computes the statistics on the same 10m UTM pixel grid.


```python
utm_crs = fields_gdf.estimate_utm_crs().to_string()
utm_crs
```

### Build an NDVI Image Collection

We build an NDVI `ImageCollection` for the fields. Earth Engine evaluates it lazily, the same way Dask does: nothing is computed until we request results.


```python
year = 2025
```

Earth Engine's [Harmonized Sentinel-2 Level-2A](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED) collection is the equivalent of the `sentinel-2-c1-l2a` collection on Earth Search. We filter it to scenes that intersect the fields, in the selected year, with less than 30% cloud cover. We keep only the `B4` (red), `B8` (NIR) and `SCL` bands and rename them to match the original notebook.


```python
s2 = ee.ImageCollection('COPERNICUS/S2_SR_HARMONIZED')

filtered = s2 \
    .filter(ee.Filter.bounds(fields_fc.geometry())) \
    .filter(ee.Filter.date(f'{year}-01-01', f'{year + 1}-01-01')) \
    .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 30)) \
    .select(['B4', 'B8', 'SCL'], ['red', 'nir', 'scl'])

filtered.size().getInfo()
```

Each Sentinel-2 scene in Earth Engine covers a single tile, so the same date can have multiple images. The original notebook merges them with `groupby='solar_day'`. We do the same by making a list of unique dates and creating a [mosaic()](https://developers.google.com/earth-engine/apidocs/ee-imagecollection-mosaic) of all images from each date.


```python
dates = filtered.aggregate_array('system:time_start') \
    .map(lambda t: ee.Date(t).format('YYYY-MM-dd')) \
    .distinct()

def mosaic_by_date(date):
    start = ee.Date(date)
    images = filtered.filter(ee.Filter.date(start, start.advance(1, 'day')))
    return images.mosaic().set({
        'system:time_start': start.millis(),
        'date': date
    })

daily = ee.ImageCollection(dates.map(mosaic_by_date))
daily.size().getInfo()
```

Next we write a function that computes NDVI for one image. It applies the same steps as the original notebook.

- NoData: Earth Engine images carry their own mask, so NoData pixels are already masked. We don't need the `ds.where(ds != 0)` step.
- Scale and offset: The harmonized collection has already removed the offset of 1000 added to newer scenes, so we only apply a scale factor of `0.0001`.
- Cloud masking: We mask SCL classes 3, 8, 9 and 10 (cloud shadow, cloud medium probability, cloud high probability and cirrus) with [updateMask()](https://developers.google.com/earth-engine/apidocs/ee-image-updatemask).
- NDVI: Earth Engine masks a pixel when it divides by zero, so it never produces `inf`. We still use [clamp()](https://developers.google.com/earth-engine/apidocs/ee-image-clamp) to enforce the valid NDVI range of -1 to 1.


```python
def compute_ndvi(image):
    scale = 0.0001
    scaled = image.select(['red', 'nir']).multiply(scale)

    scl = image.select('scl')
    cloud = scl.eq(3).Or(scl.eq(8)).Or(scl.eq(9)).Or(scl.eq(10))
    masked = scaled.updateMask(cloud.Not())

    red = masked.select('red')
    nir = masked.select('nir')
    ndvi = nir.subtract(red).divide(nir.add(red))
    ndvi = ndvi.clamp(-1, 1).rename('ndvi')
    return ndvi.copyProperties(image, ['system:time_start', 'date'])

ndvi_collection = daily.map(compute_ndvi)
```

### Extract NDVI Time Series

We use [reduceRegions()](https://developers.google.com/earth-engine/apidocs/ee-image-reduceregions) to compute the mean NDVI and a count of valid pixels for every field on every date. Like `exactextract`, Earth Engine weights the mean by the fraction of each pixel that falls inside the field. The pixel count lets us later identify dates where a field was mostly cloud-masked.

Combine the `mean` and `count` reducers into one, so both statistics are computed in a single pass over the pixels.


```python
reducer = ee.Reducer.mean().combine(
    reducer2=ee.Reducer.count(), sharedInputs=True)
```

Write a function that computes the statistics for all fields in one image. Each output feature holds the `field_id`, the image `time`, `ndvi_mean` and `pixel_count`. We drop the geometry, as we only need the values.


```python
def zonal_stats(image):
    stats = image.reduceRegions(
        collection=fields_fc,
        reducer=reducer,
        scale=10,
        crs=utm_crs)

    def format_feature(feature):
        return ee.Feature(None, {
            'field_id': feature.get('field_id'),
            'time': image.get('date'),
            'ndvi_mean': feature.get('mean'),
            'pixel_count': feature.get('count')
        })
    return stats.map(format_feature)
```

Use `map()` to apply the function to every image in the collection. This gives a collection of FeatureCollections, one per date. We use [flatten()](https://developers.google.com/earth-engine/apidocs/ee-featurecollection-flatten) to merge them into a single tall table with one feature per field per date. Nothing is computed yet; the processing runs when we start the export below.


```python
ndvi_timeseries = ndvi_collection.map(zonal_stats).flatten()
```

### Post-Processing

We apply the same clean-up as the original notebook, but on the server. We drop observations where a field was only partially covered by valid pixels, and reshape the result into a wide table with one row per field and one column per date.

For each field, we find the highest pixel count across all dates, which is its full, unmasked footprint. We keep only the dates that reach this count. We then turn the remaining dates and NDVI values into a dictionary with [ee.Dictionary.fromLists()](https://developers.google.com/earth-engine/apidocs/ee-dictionary-fromlists) and set it as the feature's properties. Each date becomes a column.


```python
def to_wide(field):
    field_id = field.get('field_id')
    records = ndvi_timeseries.filter(ee.Filter.eq('field_id', field_id))
    full_pixel_count = records.aggregate_max('pixel_count')
    records = records.filter(ee.Filter.gte('pixel_count', full_pixel_count))
    values = ee.Dictionary.fromLists(
        records.aggregate_array('time'),
        records.aggregate_array('ndvi_mean'))
    return ee.Feature(None, values).set('field_id', field_id)

ndvi_wide = fields_fc.map(to_wide)
```

The export needs the list of columns. Fetch the list of dates from the server and sort it. A date where no field had full coverage appears as an empty column.


```python
date_columns = sorted(dates.getInfo())
selectors = ['field_id'] + date_columns
print(f'{len(date_columns)} dates')
```

### Export the Results

Start a batch export of the wide table to a CSV file in your Google Drive using [Export.table.toDrive()](https://developers.google.com/earth-engine/apidocs/export-table-todrive). The file will be saved in the `earthengine` folder in your Drive. Batch exports run on the server and have no time limit.


```python
task = ee.batch.Export.table.toDrive(
    collection=ndvi_wide,
    description='NDVI_Time_Series_Export',
    folder='earthengine',
    fileNamePrefix='field_boundaries_ndvi_timeseries',
    fileFormat='CSV',
    selectors=selectors)
task.start()
```

Wait for the export to finish. You can also follow its progress in the [Earth Engine Task Manager](https://code.earthengine.google.com/tasks).


```python
%%time
while task.active():
    print('Task status:', task.status()['state'])
    time.sleep(30)
print('Task status:', task.status()['state'])
```

### Estimate the Cost

Earth Engine measures compute in Earth Engine Compute Units (EECUs). Every batch task records the EECU-seconds it used, which we can read from the task's operation metadata with [ee.data.getOperation()](https://developers.google.com/earth-engine/apidocs/ee-data-getoperation).


```python
operation = ee.data.getOperation(
    f'projects/{cloud_project}/operations/{task.id}')
eecu_seconds = operation['metadata']['batchEecuUsageSeconds']
eecu_hours = eecu_seconds / 3600
print(f'EECU-hours used: {eecu_hours:.4f}')
```

    EECU-hours used: 0.4716


Convert the EECU-hours into a cost using the on-demand rate from the [Earth Engine pricing page](https://cloud.google.com/earth-engine/pricing). At the time of writing, both batch and online compute cost $0.40 per EECU-hour for the first 10,000 hours in a month. Paid plans include a monthly quota of EECU-hours, and noncommercial users can use Earth Engine for free within their quota. Check the pricing page for the current rates. We also compute the cost per 1,000 fields to help you estimate the cost of a larger run.


```python
price_per_eecu_hour = 0.40  # USD, on-demand rate
cost = eecu_hours * price_per_eecu_hour
cost_per_1000_fields = cost / len(fields_gdf) * 1000

print(f'Estimated cost for {len(fields_gdf)} fields: ${cost:.4f}')
print(f'Estimated cost per 1,000 fields: ${cost_per_1000_fields:.4f}')
```

    Estimated cost for 100 fields: $0.1887
    Estimated cost per 1,000 fields: $1.8866

