### Overview

In the previous notebook, we created speckle-filtered Sentinel-1 mosaics from before and after the 2018 Kerala floods. In this notebook, we will detect the flooded areas by comparing the two mosaics.

### Overview of the Task

We first compute a difference image and select the pixels that changed by more than a threshold to get an initial estimate of the flooded area. We then refine this estimate by masking permanent water, steep slopes and isolated pixels. Finally, we save the flooded area as a Cloud-Optimized GeoTIFF.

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
  !pip install pystac-client odc-stac planetary-computer rioxarray xarray-spatial
```

Import all required libraries.


```python
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import odc.geo.xr  # noqa: F401 - registers the .odc accessor
import planetary_computer as pc
import pystac
import pystac_client
import rasterio.features
import rioxarray as rxr
import xrspatial
from matplotlib.colors import ListedColormap
from odc.stac import load
from shapely.geometry import box, shape
```

### Load the Mosaics

Load the filtered *before* and *after* mosaics created in the previous notebook. The pixel values are backscatter in decibels (dB). Setting `chunks=True` loads them lazily as Dask arrays, so the data is read only when needed. We use [`squeeze()`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.squeeze.html) to remove the `band` dimension, as each file has a single band.


```python
before_path = os.path.join(output_folder, 'before.tif')
after_path = os.path.join(output_folder, 'after.tif')

before = rxr.open_rasterio(before_path, masked=True, chunks=True).squeeze(drop=True)
after = rxr.open_rasterio(after_path, masked=True, chunks=True).squeeze(drop=True)
before
```

We will visualize the results for a 10km x 10km area around Aluva, a town on the banks of the Periyar river that was severely flooded. Convert the location to the CRS of our mosaics and define the area around it.


```python
roi_latitude = 10.11
roi_longitude = 76.35
roi = gpd.GeoSeries.from_xy([roi_longitude], [roi_latitude], crs='EPSG:4326').to_crs(before.rio.crs)
x, y = roi.x[0], roi.y[0]
subset = dict(x=slice(x - 5000, x + 5000), y=slice(y + 5000, y - 5000))
```

### Detect Changes

A difference image can be created by dividing the *after* image by the *before* image. Since the backscatter values in dB are negative, a ratio greater than 1 means that the pixel became darker after the flood. By considering a 25% change, we select all pixels with a ratio greater than 1.25. This threshold is arbitrary and can be updated by trial and error for any region. In general, considering a 25% change is a common initial assumption.


```python
difference = after / before
```

Apply the threshold. The result is a boolean image, where `True` represents the potentially flooded pixels.


```python
diff_threshold = 1.25
flooded = difference > diff_threshold
```

Plot the initial estimate of the flooded area over the *after* image.


```python
fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7, 7)

after.sel(**subset).plot.imshow(
    ax=ax, cmap='gray', vmin=-25, vmax=-5, add_colorbar=False)
flooded_subset = flooded.sel(**subset)
flooded_subset.where(flooded_subset).plot.imshow(
    ax=ax, cmap=ListedColormap(['orange']), add_colorbar=False)

ax.set_axis_off()
ax.set_aspect('equal')
ax.set_title('Initial Flood Area')
plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/02_detect_flooded_regions_files/02_detect_flooded_regions_17_0.png)
    


### Apply Masks

The initial flood map shows all the areas where the possibility of water is detected. But this contains both noise and permanent water. We can mask out the other pixels based on our need to get the exact flooded area. Here, we will mask:

- Permanent water
- Areas with steep slopes
- Isolated pixels

The permanent water mask comes from a dataset on Planetary Computer. Open the catalog and get the bounding box of our mosaics in Lat/Lon to search for the matching items. The datasets have a different CRS and resolution than our mosaics. We load them directly on the same pixel grid as our mosaics by passing the *GeoBox* of the mosaics - which has the CRS, extent and resolution - to the `geobox` parameter of `load()`.


```python
catalog = pystac_client.Client.open(
    'https://planetarycomputer.microsoft.com/api/stac/v1')

bbox = before.rio.transform_bounds('EPSG:4326')
geobox = before.odc.geobox
```

#### Permanent Water

We use the [JRC Global Surface Water](https://planetarycomputer.microsoft.com/dataset/jrc-gsw) dataset to find permanent water. The `seasonality` band has the number of months in a year when the pixel was covered by water. Load it on the grid of our mosaics. We use the nearest neighbor resampling, as the values are counts of months.


```python
gsw_items = catalog.search(collections=['jrc-gsw'], bbox=bbox).item_collection()

gsw = load(
    gsw_items,
    bands=['seasonality'],
    geobox=geobox,
    resampling='nearest',
    chunks={},
    patch_url=pc.sign,
)
seasonality = gsw['seasonality'].squeeze('time', drop=True)
```

Consider the pixels that were covered with water for 5 or more months as permanent water and remove them from the flooded pixels.


```python
permanent_water = seasonality >= 5
flooded = flooded & ~permanent_water
```

#### Steep Slopes

Water cannot collect on steep slopes, so we remove the flooded pixels in such areas. To compute slopes, we need a *Digital Terrain Model* (DTM) that has the elevation of the bare ground. Most global elevation datasets are *Digital Surface Models* (DSM) that include the heights of trees and buildings, which create false slopes even in flat floodplains.

We use the bare-earth DTM from [GEM-15](https://developers.google.com/earth-engine/datasets/catalog/projects_climate-and-sustainability_assets_gem-15_v1_1), a near-global 15m elevation dataset by Google that is designed for applications such as flood and inundation modeling. The data is available as Cloud-Optimized GeoTIFFs with a static STAC catalog. A static catalog does not support search, so we find the matching items ourselves. The catalog is organized in blocks of 10x10 degrees, named after the latitude and longitude of their lower-left corner (`p0_p70` is the block from 0°N to 10°N and 70°E to 80°E). Find the blocks that cover our region.


```python
gem_url = 'https://storage.googleapis.com/climate-and-sustainability/gem-15_v1.1.0/stac/gem-15'

def block_name(lat, lon):
    lat10 = int(np.floor(lat / 10) * 10)
    lon10 = int(np.floor(lon / 10) * 10)
    return f"{'p' if lat10 >= 0 else 'm'}{abs(lat10)}_{'p' if lon10 >= 0 else 'm'}{abs(lon10)}"

west, south, east, north = bbox
blocks = {block_name(lat, lon) for lat in [south, north] for lon in [west, east]}
blocks
```

Read the items from these blocks and keep the ones that intersect our region.


```python
%%time
region = box(*bbox)
gem_items = []
for block in blocks:
    block_catalog = pystac.Catalog.from_file(f'{gem_url}/{block}/catalog.json')
    for item in block_catalog.get_items():
        if shape(item.geometry).intersects(region):
            gem_items.append(item)
len(gem_items)
```

Load the `dtm` band on the grid of our mosaics using bilinear resampling.


```python
gem = load(
    gem_items,
    bands=['dtm'],
    geobox=geobox,
    resampling='bilinear',
    chunks={},
)
elevation = gem['dtm'].squeeze('time', drop=True)
```

Compute the slope in degrees using [`xrspatial.slope()`](https://xarray-spatial.readthedocs.io/en/stable/reference/_autosummary/xrspatial.slope.slope.html) and remove the flooded pixels with a slope of 5 degrees or more. GEM-15 has no data over water bodies, so the slope is `NaN` there. We keep the flooded pixels in these areas by removing only the pixels where the slope is known to be steep.


```python
slope = xrspatial.slope(elevation)
flooded = flooded & ~(slope >= 5)
```

#### Isolated Pixels

Speckle and other noise create small groups of isolated flooded pixels. We remove all groups smaller than 8 connected pixels using the [`rasterio.features.sieve()`](https://rasterio.readthedocs.io/en/stable/api/rasterio.features.html#rasterio.features.sieve) function. It uses the GDAL sieve algorithm, which replaces each small group with the value of its largest neighboring group.

The function works on NumPy arrays, so it needs the full image in memory. So far all our operations have been lazy. We now load the result into memory using `compute()`. This is the step where the data is actually read and processed.


```python
%%time
flooded = flooded.compute()
```

Apply the sieve. The function needs integer values, so we convert the boolean image to 0 and 1 values. We put the result back into a DataArray with the same coordinates and set the pixels outside the district to `NaN`.


```python
sieved = rasterio.features.sieve(flooded.values.astype('uint8'), size=8, connectivity=8)

flooded_sieved = flooded.copy(data=sieved)
flooded_sieved = flooded_sieved.where(before.notnull())
```

Compare the initial estimate with the final flooded area.


```python
initial = (difference > diff_threshold).sel(**subset)
final = flooded_sieved.sel(**subset)

fig, axes = plt.subplots(1, 2)
fig.set_size_inches(14, 7)

for ax, result, title in zip(axes, [initial, final], ['Initial Flood Area', 'Final Flood Area']):
    after.sel(**subset).plot.imshow(
        ax=ax, cmap='gray', vmin=-25, vmax=-5, add_colorbar=False)
    result.where(result == 1).plot.imshow(
        ax=ax, cmap=ListedColormap(['orange']), add_colorbar=False)
    ax.set_axis_off()
    ax.set_aspect('equal')
    ax.set_title(title)

plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/02_detect_flooded_regions_files/02_detect_flooded_regions_37_0.png)
    


### Save the Flooded Area

Save the flooded area as a Cloud-Optimized GeoTIFF. Pixels with value 1 are flooded, 0 are not flooded and the pixels outside the district are NoData.


```python
flooded_path = os.path.join(output_folder, 'flooded.tif')
flooded_sieved.rio.write_nodata(np.nan).rio.to_raster(flooded_path, driver='COG')
print(f'Saved {flooded_path}')
```
