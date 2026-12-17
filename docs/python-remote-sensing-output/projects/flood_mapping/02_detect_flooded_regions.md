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
    drive_data_folder = 'python-remote-sensing/flood_mapping'
    drive_folder_path = os.path.join('/content/drive', drive_folder_root, drive_data_folder)
    data_folder = drive_folder_path
    output_folder = drive_folder_path
else:
    data_folder = 'data'
    output_folder = 'data'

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
  !pip install odc-stac rioxarray xarray-spatial \
      dask['distributed'] jupyter-server-proxy
```

Import all required libraries.


```python
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import odc.geo.xr  # noqa: F401 - registers the .odc accessor
import pystac
import rasterio.features
import rioxarray as rxr
import xrspatial
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from odc.stac import load
from rasterio.enums import Resampling
from rioxarray.merge import merge_arrays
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

### Load the Mosaics

Load the filtered *before* and *after* mosaics created in the previous notebook. If the files are not found locally, we use the default files hosted in cloud storage. The pixel values are backscatter in decibels (dB). Setting `chunks=True` loads them lazily as Dask arrays, so the data is read only when needed. We use [`squeeze()`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.squeeze.html) to remove the `band` dimension, as each file has a single band.


```python
before_path = os.path.join(output_folder, 'before.tif')
if not os.path.exists(before_path):
    print(f'Before mosaic not found at {before_path}.',
          'Using default mosaic.')
    before_path = (
        'https://storage.googleapis.com/spatialthoughts-public-data'
        '/python-remote-sensing/before.tif')

after_path = os.path.join(output_folder, 'after.tif')
if not os.path.exists(after_path):
    print(f'After mosaic not found at {after_path}.',
          'Using default mosaic.')
    after_path = (
        'https://storage.googleapis.com/spatialthoughts-public-data'
        '/python-remote-sensing/after.tif')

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

Run this computation using the local Dask cluster and load the data into memory using `.compute()`.


```python
%%time
flooded = flooded.compute()
```

Plot the initial estimate of the flooded area over the *after* image.


```python
fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7, 7)

after.sel(**subset).plot.imshow(
    ax=ax, cmap='gray', vmin=-25, vmax=-5, add_colorbar=False)
flooded_subset = flooded.sel(**subset)
flooded_subset.where(flooded_subset).plot.imshow(
    ax=ax, cmap=ListedColormap(['blue']), add_colorbar=False)

ax.set_axis_off()
ax.set_aspect('equal')
ax.set_title('Initial Flood Area')
plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/02_detect_flooded_regions_files/02_detect_flooded_regions_23_0.png)
    


### Apply Masks

The initial flood map shows all the areas where the possibility of water is detected. But this contains both noise and permanent water. We can mask out the other pixels based on our need to get the exact flooded area. Here, we will mask:

- Permanent water
- Areas with steep slopes
- Isolated pixels

The datasets for the masks have a different CRS and resolution than our mosaics. Get the bounding box of our mosaics in Lat/Lon to find the matching data, and the *GeoBox* of the mosaics - which has the CRS, extent and resolution - to load the data on the same pixel grid as our mosaics.


```python
bbox = before.rio.transform_bounds('EPSG:4326')
west, south, east, north = bbox
geobox = before.odc.geobox
```

#### Permanent Water

We use the [JRC Global Surface Water](https://global-surface-water.appspot.com/download) dataset to find permanent water. The `occurrence` layer has the percentage of observations from 1984 to 2024 in which the pixel was covered by water. The data is available as Cloud-Optimized GeoTIFFs in tiles of 10x10 degrees, named after the longitude and latitude of their top-left corner (`70E_20N` is the tile from 70°E to 80°E and 10°N to 20°N). Find the tiles that cover our region.


```python
def jrc_tile_name(lat, lon):
    lon10 = int(np.floor(lon / 10) * 10)
    lat10 = int(np.ceil(lat / 10) * 10)
    return f"{abs(lon10)}{'E' if lon10 >= 0 else 'W'}_{abs(lat10)}{'N' if lat10 >= 0 else 'S'}"

tiles = {jrc_tile_name(lat, lon) for lat in [south, north] for lon in [west, east]}
tiles
```

Open each tile and clip it to our region. Then merge the clipped tiles into a single image using [`merge_arrays()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.merge.merge_arrays).


```python
jrc_url = 'https://s3.waw4-1.cloudferro.com/swift/v1/global-surface-water/download2024/Aggregated/VER1-5/occurrence'

occurrence_tiles = []
for tile in tiles:
    tile_url = f'{jrc_url}/occurrence_{tile}_v1_5_2024.tif'
    tile_da = rxr.open_rasterio(tile_url, chunks=True).squeeze(drop=True)
    occurrence_tiles.append(tile_da.rio.clip_box(*bbox))

occurrence = merge_arrays(occurrence_tiles)
```

Reproject the merged image to match the grid of our mosaics using [`rio.reproject_match()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.reproject_match). We use the nearest neighbor resampling to keep the original values.


```python
occurrence = occurrence.rio.reproject_match(before, resampling=Resampling.nearest)
```

Consider the pixels that were covered with water in 80% or more of the observations as permanent water and remove them from the flooded pixels.


```python
permanent_water = occurrence >= 80
flooded_masked = flooded & ~permanent_water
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

Read all the items from these blocks. We do not need to filter them, as `load()` reads only the items that overlap our region.


```python
%%time
gem_items = []
for block in blocks:
    block_catalog = pystac.Catalog.from_file(f'{gem_url}/{block}/catalog.json')
    gem_items.extend(block_catalog.get_items())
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
flooded_masked = flooded_masked & ~(slope >= 5)
```

#### Isolated Pixels

Speckle and other noise create small groups of isolated flooded pixels. We remove all groups smaller than 8 connected pixels using the [`rasterio.features.sieve()`](https://rasterio.readthedocs.io/en/stable/api/rasterio.features.html#rasterio.features.sieve) function. It uses the GDAL sieve algorithm, which replaces each small group with the value of its largest neighboring group.

The function works on NumPy arrays, so it needs the full image in memory. We now load the updated flooded image into memory using `compute()`.


```python
%%time
flooded_masked = flooded_masked.compute()
```

Apply the sieve. The function needs integer values, so we convert the boolean image to 0 and 1 values. We put the result back into a DataArray with the same coordinates and set the pixels outside the district to `NaN`.


```python
sieved = rasterio.features.sieve(flooded_masked.astype('uint8'), size=8, connectivity=8)

flooded_sieved = flooded_masked.copy(data=sieved)
flooded_sieved = flooded_sieved.where(before.notnull())
```

Plot the final flooded area over the *after* image. The pixels from the initial estimate that were removed by the masks are shown in red.


```python
initial = flooded.sel(**subset)
final = flooded_sieved.sel(**subset) == 1
removed = initial & ~final

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(8, 8)

after.sel(**subset).plot.imshow(
    ax=ax, cmap='gray', vmin=-25, vmax=-5, add_colorbar=False)
removed.where(removed).plot.imshow(
    ax=ax, cmap=ListedColormap(['red']), add_colorbar=False)
final.where(final).plot.imshow(
    ax=ax, cmap=ListedColormap(['blue']), add_colorbar=False)

legend_items = [
    Patch(color='blue', label='Flooded'),
    Patch(color='red', label='Removed by masks'),
]
ax.legend(handles=legend_items, loc='lower right')
ax.set_axis_off()
ax.set_aspect('equal')
ax.set_title('Final Flood Area')
plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/02_detect_flooded_regions_files/02_detect_flooded_regions_47_0.png)
    


### Save the Flooded Area

Save the flooded area as a paletted Cloud-Optimized GeoTIFF. We convert the result to an image where the flooded pixels have the value 1 and all other pixels have the value 0. We set 0 as the NoData value, so only the flooded pixels are displayed in GIS software.


```python
flooded_mask = (flooded_sieved == 1).astype('uint8')
flooded_mask = flooded_mask.rio.write_nodata(0)
```

Define a function to save a single-band `uint8` image as a COG with a color table. We first save the image as a regular GeoTIFF, then copy it to a COG and attach the color table using [`write_colormap()`](https://rasterio.readthedocs.io/en/stable/topics/color.html#writing-colormaps).


```python
def write_cog_with_colormap(data_array, output_path, color_table):
    # Write to a temp file, add color table, then convert to COG
    tmp_path = output_path + '.tmp.tif'
    data_array.rio.to_raster(tmp_path)

    with rasterio.open(tmp_path) as src:
        profile = src.profile.copy()
        profile['driver'] = 'COG'
        data = src.read(1)
        with rasterio.open(output_path, 'w', **profile) as dst:
            dst.write(data, 1)
            dst.write_colormap(1, color_table)

    os.remove(tmp_path)
```

Save the flooded area colored blue.


```python
flooded_path = os.path.join(output_folder, 'flooded.tif')

# Define the color table: 0 for transparent, 1 for blue (RGBA)
color_table = {0: (0, 0, 0, 0), 1: (0, 0, 255, 255)}

write_cog_with_colormap(flooded_mask, flooded_path, color_table)
print(f'Saved {flooded_path}')
```

Close the Dask client. This prevents multiple clients being instantiated when running different notebooks on the same machine. This is not required on Colab but a good practice when you are running it on a local machine. Uncomment and run to shut down the Dask cluster.


```python
#client.shutdown()
```
