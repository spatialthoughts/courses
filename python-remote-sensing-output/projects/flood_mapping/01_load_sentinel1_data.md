### Overview

On 16 August 2018, severe floods affected the south Indian state of Kerala due to unusually high rainfall during the monsoon season. It was the worst flood in Kerala in nearly a century ([Wikipedia](https://en.wikipedia.org/wiki/2018_Kerala_floods)). In this project, we will map the flooded area in the Ernakulam district using Sentinel-1 Synthetic Aperture Radar (SAR) imagery. Radar can see through clouds, which makes it ideal for mapping floods during the monsoon.

In this notebook, we will load the Sentinel-1 images from before and after the flood for our district.

### Overview of the Task

We first select the Ernakulam district boundary using the FieldMaps administrative boundaries GeoParquet file. We then search the [Sentinel-1 Radiometrically Terrain Corrected (RTC)](https://planetarycomputer.microsoft.com/dataset/sentinel-1-rtc) collection on Microsoft Planetary Computer for images matching our criteria, and load them as a lazy XArray Dataset. We then create a *before* and an *after* mosaic, apply a speckle filter to reduce noise, save them as Cloud-Optimized GeoTIFFs and visualize them.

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
    drive_data_folder = 'python-remote-sensing/projects/flood_mapping'
    drive_folder_path = os.path.join('/content/drive', drive_folder_root, drive_data_folder)
    data_folder = drive_folder_path
    output_folder = drive_folder_path
else:
    data_folder = 'data'
    output_folder = 'output'

if not os.path.exists(data_folder):
    os.mkdir(data_folder)
if not os.path.exists(output_folder):
    os.mkdir(output_folder)

print(f'Environment: {environment}')
print(f'Data folder: {data_folder}')
print(f'Output folder: {output_folder}')
```

If we are on Google Colab, install the required packages. Local runtimes are expected to have the packages already installed.


```python
%%capture
if environment in ['colab', 'colab_enterprise']:
  !pip install pystac-client odc-stac planetary-computer rioxarray \
      dask['distributed'] lonboard jupyter-server-proxy "duckdb>=2.0.1"
```

Import all required libraries.


```python
import duckdb
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import planetary_computer as pc
import pystac_client
import rioxarray as rxr
from lonboard import viz
from odc.stac import load
```

Setup a local Dask cluster. This distributes the computation across multiple workers on your computer.


```python
from dask.distributed import Client
client = Client()  # set up local cluster on the machine
client
```

If you are running this notebook in Colab, you will need to create and use a proxy URL to see the dashboard running on the local server.


```python
if environment == 'colab':
    from google.colab import output
    port_to_expose = 8787  # This is the default port for Dask dashboard
    print(output.eval_js(f'google.colab.kernel.proxyPort({port_to_expose})'))
```

### Select the District Boundary

[FieldMaps](https://fieldmaps.io/data/) provides open datasets of global administrative boundaries. We use [DuckDB](https://duckdb.org/) to query the Admin2 boundaries GeoParquet file directly from the cloud and select the Ernakulam district in Kerala.

Initialize DuckDB and enable the spatial extension.


```python
con = duckdb.connect()
con.install_extension('spatial')
con.load_extension('spatial')
```

Query the boundary of the Ernakulam district. `adm0_src` is the [3-digit ISO code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) for the country.


```python
parquet_url = 'https://data.fieldmaps.io/edge-matched/open/intl/adm2_polygons.parquet'

country = 'IND'
adm1_name = 'Kerala'
adm2_name = 'Ernakulam'

query = f'''
SELECT adm1_name, adm2_name, ST_AsWKB(geometry) AS geometry
FROM read_parquet('{parquet_url}')
WHERE
  adm0_src = '{country}' and
  adm1_name = '{adm1_name}' and
  adm2_name = '{adm2_name}'
'''

admin2_df = con.sql(query).df()
admin2_df
```

Convert the query result to a GeoPandas GeoDataFrame.


```python
aoi_gdf = gpd.GeoDataFrame(
    admin2_df,
    geometry=gpd.GeoSeries.from_wkb(admin2_df['geometry'].apply(bytes)),
    crs='EPSG:4326')
aoi_gdf
```

Visualize the selected district boundary.


```python
viz(aoi_gdf)
```

Extract the bounding box and geometry of the district. We will use these to search and load the Sentinel-1 images.


```python
bbox = aoi_gdf.total_bounds
geometry = aoi_gdf.geometry.union_all()
```

### Search for Sentinel-1 Images

Sentinel-1 GRD scenes need several pre-processing steps before they can be used for analysis. Microsoft Planetary Computer provides the [Sentinel-1 RTC](https://planetarycomputer.microsoft.com/dataset/sentinel-1-rtc) collection, where each scene has already been calibrated, terrain corrected and projected to a UTM grid at 10m resolution. The pixel values are backscatter coefficients (gamma0) in linear power units.

Define the date ranges for the images before and after the flood. Both the start and end dates are included in the range.


```python
before_start = '2018-07-15'
before_end = '2018-08-09'
after_start = '2018-08-10'
after_end = '2018-08-22'
```

Open the Planetary Computer STAC catalog. Data on Planetary Computer is free to access, but the asset URLs must be signed with a short-lived token. We do this when loading the data by passing [`planetary_computer.sign`](https://planetarycomputer.microsoft.com/docs/concepts/sas/) to the `patch_url` parameter.


```python
catalog = pystac_client.Client.open(
    'https://planetarycomputer.microsoft.com/api/stac/v1')
```

Search for scenes intersecting the district, covering both date ranges. We apply the following filters using STAC properties:

- `sar:instrument_mode`: Interferometric Wide (IW) swath mode, the main acquisition mode over land.
- `sar:polarizations`: Dual-polarized scenes with both VV and VH bands.
- `sat:orbit_state`: Descending pass only. Images from the same orbit direction have the same viewing geometry, so they can be compared directly.


```python
search = catalog.search(
    collections=['sentinel-1-rtc'],
    intersects=geometry,
    datetime=f'{before_start}/{after_end}',
    query={
        'sar:instrument_mode': {'eq': 'IW'},
        'sar:polarizations': {'eq': ['VV', 'VH']},
        'sat:orbit_state': {'eq': 'descending'},
    },
)
items = search.item_collection()
len(items)
```

Check the acquisition dates of the scenes we found.


```python
for item in items:
    print(item.id, item.datetime.date())
```

### Load the Images

Each Sentinel-1 image has 2 bands: VV (vertical transmit and vertical receive) and VH (vertical transmit and horizontal receive). Most research shows that the VH band is best for detecting floods, as water has low backscatter in the VH band and is easy to detect. So we load only the `vh` band.

Load the matching scenes as a lazy XArray Dataset using [`odc.stac.load()`](https://odc-stac.readthedocs.io/en/latest/_api/odc.stac.load.html). Passing `bbox` ensures we only read the pixels within our district, not the full Sentinel-1 scenes. Using `groupby='solar_day'` combines adjacent scenes from the same pass into a single time step.


```python
ds = load(
    items,
    bands=['vh'],
    resolution=10,
    crs='utm',
    bbox=bbox,
    chunks={'x': 1024, 'y': 1024},  # Explicitly define chunk sizes
    groupby='solar_day',
    patch_url=pc.sign,
)
ds
```

The Sentinel-1 RTC scenes come with a NoData value of -32768. We set the correct NoData value before further processing.


```python
ds = ds.where(ds != -32768)
```

### Create Before and After Mosaics

Split the time series into the images before and after the flood using the date ranges defined earlier. Selecting with a [`slice`](https://docs.xarray.dev/en/stable/user-guide/indexing.html) of date strings includes all images from the start date up to and including the end date.


```python
before_collection = ds.sel(time=slice(before_start, before_end))
after_collection = ds.sel(time=slice(after_start, after_end))

print('Before:', before_collection.time.dt.date.values)
print('After:', after_collection.time.dt.date.values)
```

Create a mosaic from each collection. Where images overlap, we keep the pixel from the most recent image. We do this by filling each missing pixel with the last valid value along the time dimension using [`ffill()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.ffill.html), and then selecting the last time step.


```python
before = before_collection.ffill('time').isel(time=-1)
after = after_collection.ffill('time').isel(time=-1)
```

The backscatter values are in linear power units. SAR images are usually analyzed and visualized in decibels (dB), so we convert the mosaics using `10 * log10(x)`. We use [`np.log10()`](https://numpy.org/doc/stable/reference/generated/numpy.log10.html), which works lazily on the Dask-backed Datasets.


```python
before_db = 10 * np.log10(before)
after_db = 10 * np.log10(after)
```

### Visualize the Speckle

SAR images have *speckle* - a grainy salt-and-pepper noise caused by the interference of radar echoes from many scatterers within each pixel. Speckle is only visible at full resolution, so we zoom into a 10km x 10km area around Aluva, a town on the banks of the Periyar river that was severely flooded. Convert the location of Aluva to the CRS of our mosaics and define the area around it.


```python
roi_latitude = 10.11
roi_longitude = 76.35
roi = gpd.GeoSeries.from_xy([roi_longitude], [roi_latitude], crs='EPSG:4326').to_crs(before.rio.crs)
x, y = roi.x[0], roi.y[0]
subset = dict(x=slice(x - 5000, x + 5000), y=slice(y + 5000, y - 5000))
```

Plot the before and after mosaics for this area. Areas that turned dark after the flood are potentially flooded. Notice the grainy salt-and-pepper texture in both images, even within the dark water areas.


```python
fig, axes = plt.subplots(1, 2)
fig.set_size_inches(12, 6)

for ax, image, title in zip(axes, [before_db, after_db], ['Before', 'After']):
    image.vh.sel(**subset).plot.imshow(
        ax=ax, cmap='gray', vmin=-25, vmax=-5, add_colorbar=False)
    ax.set_axis_off()
    ax.set_aspect('equal')
    ax.set_title(f'{title} Flood (VH)')

plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/01_load_sentinel1_data_files/01_load_sentinel1_data_45_0.png)
    


### Apply a Speckle Filter

Speckle makes it harder to separate water from land, so we reduce it using the Lee filter. The filter computes the mean and variance of the pixels in a moving window and compares the local variation to the variation expected from speckle alone:

- In uniform areas, such as open water, the variation is mostly speckle and the pixel is replaced by the window mean.
- Near edges and bright targets, the variation is mostly real signal and the original pixel value is preserved.

The expected speckle variation depends on the *Equivalent Number of Looks* (ENL) of the sensor. Sentinel-1 IW GRD high resolution products have an ENL of 4.4 ([ESA Sentinel-1 Technical Guide](https://sentinel.esa.int/web/sentinel/technical-guides/sentinel-1-sar/products-algorithms/level-1-algorithms/ground-range-detected/iw)). Our implementation matches the Lee filter in ESA's SNAP software ([source code](https://github.com/senbox-org/microwave-toolbox/blob/master/sar-op-sar-processing/src/main/java/eu/esa/sar/sar/gpf/filtering/SpeckleFilters/Lee.java)). The filter must be applied on backscatter values in linear power units, so we apply it on the `before` and `after` mosaics and not on their decibel versions.

Define a function for the Lee filter. We compute the local mean and variance using [`rolling()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.rolling.html), which works lazily on the Dask-backed Dataset.


```python
def lee_filter(da, size=7, enl=4.4):
    """Lee speckle filter for SAR images in linear power units."""
    window = da.rolling(x=size, y=size, center=True, min_periods=1)
    mean = window.mean()
    variance = window.var(ddof=1)
    # Squared coefficient of variation of the speckle noise
    cu2 = 1 / enl
    # Squared coefficient of variation within the window
    ci2 = variance / mean**2
    # Weight of the original pixel: 0 = use window mean, 1 = keep original
    weight = (1 - cu2 / ci2).clip(0, 1)
    return weight * da + (1 - weight) * mean
```

Apply the filter with a 7x7 window to both mosaics.


```python
before_filtered = lee_filter(before, size=7)
after_filtered = lee_filter(after, size=7)
```

Convert the filtered values to decibels.


```python
before_filtered_db = 10 * np.log10(before_filtered)
after_filtered_db = 10 * np.log10(after_filtered)
```

Compare the original and the filtered *after* mosaic for the same area. The filter smooths out the speckle while preserving the edges between water and land.


```python
fig, axes = plt.subplots(1, 2)
fig.set_size_inches(12, 6)

for ax, image, title in zip(axes, [after_db, after_filtered_db], ['Original', 'Lee Filtered']):
    image.vh.sel(**subset).plot.imshow(
        ax=ax, cmap='gray', vmin=-25, vmax=-5, add_colorbar=False)
    ax.set_axis_off()
    ax.set_aspect('equal')
    ax.set_title(f'{title} (VH)')

plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/01_load_sentinel1_data_files/01_load_sentinel1_data_54_0.png)
    


### Clip and Save the Mosaics

So far all our operations have been lazy. We now load both filtered mosaics into memory using [`compute()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.compute.html). This is the step where the data is actually read and processed.


```python
%%time
before_filtered_db = before_filtered_db.compute()
after_filtered_db = after_filtered_db.compute()
```

Select the `vh` band and clip each mosaic to the district boundary using [`rio.clip()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.clip). The boundary must be in the same CRS as the mosaics. Before clipping, we set the NoData value to `NaN` using [`rio.write_nodata()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.write_nodata), so the pixels outside the district are filled with `NaN` and recognized as NoData by GIS software.


```python
admin2_reprojected = aoi_gdf.to_crs(before_filtered_db.rio.crs)

before_clipped = before_filtered_db.vh.rio.write_nodata(np.nan).rio.clip(admin2_reprojected.geometry)
after_clipped = after_filtered_db.vh.rio.write_nodata(np.nan).rio.clip(admin2_reprojected.geometry)
```

Save the filtered and clipped mosaics as Cloud-Optimized GeoTIFFs (COGs) using [`rio.to_raster()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.to_raster). Each file has a single VH band. The COG driver also creates overviews - lower resolution copies of the image - that we will use for visualization.


```python
before_path = os.path.join(output_folder, 'before.tif')
after_path = os.path.join(output_folder, 'after.tif')

before_clipped.rio.to_raster(before_path, driver='COG')
after_clipped.rio.to_raster(after_path, driver='COG')
print(f'Saved {before_path} and {after_path}')
```

### Visualize the Mosaics

Instead of reading the full resolution images, we load a lower resolution overview from each COG using the `overview_level` parameter of [`rxr.open_rasterio()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray-open-rasterio). Overview level 2 has a pixel size of 80m.


```python
before_preview = rxr.open_rasterio(before_path, overview_level=2, masked=True)
after_preview = rxr.open_rasterio(after_path, overview_level=2, masked=True)
```

Plot the images before and after the flood. Open water appears dark in SAR images, since its smooth surface reflects the radar signal away from the sensor. Areas that turn dark in the *after* image are potentially flooded. We will detect these changes in the next notebook.


```python
fig, axes = plt.subplots(1, 2)
fig.set_size_inches(12, 7)

for ax, preview, title in zip(axes, [before_preview, after_preview], ['Before', 'After']):
    preview.squeeze().plot.imshow(
        ax=ax, cmap='gray', vmin=-25, vmax=-5, add_colorbar=False)
    ax.set_axis_off()
    ax.set_aspect('equal')
    ax.set_title(f'{title} Flood (VH)')

plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/01_load_sentinel1_data_files/01_load_sentinel1_data_64_0.png)
    


Close the Dask client. This prevents multiple clients being instantiated when running different notebooks on the same machine. This is not required on Colab but a good practice when you are running it on a local machine. Uncomment and run to shut down the Dask cluster.


```python
#client.shutdown()
```
