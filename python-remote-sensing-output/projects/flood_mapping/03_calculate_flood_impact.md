### Overview

In the previous notebook, we detected the flooded areas in the Ernakulam district from the 2018 Kerala floods. In this notebook, we will quantify the impact of the flood by calculating the total inundated area and the area of cropland that was affected.

### Overview of the Task

We first calculate the total inundated area by counting the flooded pixels. We then load a global landcover dataset, select the cropland pixels and calculate the area of cropland that was flooded.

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
use_google_drive = False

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
  !pip install rioxarray dask['distributed'] jupyter-server-proxy
```

Import all required libraries.


```python
import matplotlib.pyplot as plt
import rioxarray as rxr
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from rasterio.enums import Resampling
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

### Load the Flooded Area

Load the flooded area created in the previous notebook. If the file is not found locally, we use the default file hosted in cloud storage. The flooded pixels have the value 1 and all other pixels have the value 0. We use [`squeeze()`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.squeeze.html) to remove the `band` dimension, as the file has a single band.


```python
flooded_path = os.path.join(output_folder, 'flooded.tif')
if not os.path.exists(flooded_path):
    print(f'Flooded area file not found at {flooded_path}.',
          'Using default flooded area.')
    flooded_path = (
        'https://storage.googleapis.com/spatialthoughts-public-data'
        '/python-remote-sensing/flooded.tif')

flooded = rxr.open_rasterio(flooded_path, chunks=True).squeeze(drop=True)
flooded
```

Run this computation using the local Dask cluster and load the data into memory using `.compute()`.


```python
%%time
flooded = flooded.compute()
```

### Calculate the Total Inundated Area

Our image is in a projected CRS (UTM), so each pixel covers the same area on the ground. We can count the flooded pixels and multiply the count by the area of a single pixel to get the total area. Get the pixel size using [`rio.resolution()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.rioxarray.XRasterBase.resolution) and compute the area of one pixel in square meters.


```python
res_x, res_y = flooded.rio.resolution()
pixel_area_m2 = abs(res_x * res_y)
pixel_area_m2
```

Count the flooded pixels. The sum of a boolean image is the number of `True` pixels. Convert the area from square meters to hectares (1 hectare = 10,000 square meters).


```python
flooded_pixels = (flooded == 1).sum().item()
flooded_area_ha = flooded_pixels * pixel_area_m2 / 10000
print(f'Total inundated area: {flooded_area_ha:,.0f} hectares')
```

    Total inundated area: 3,254 hectares


### Load the Cropland

We use the [UMD GLAD Global Land Cover and Land Use (GLCLUC)](https://glad.umd.edu/dataset/GLCLUC2020) dataset to find the cropland. The dataset is available for every 5 years from 2000 to 2020. There is no map for 2018, so we use the closest year - 2020. The data is available as a single global Cloud-Optimized GeoTIFF on the [OpenLandMap STAC Catalog](https://stac.openlandmap.org/).


```python
glad_url = ('https://s3.openlandmap.org/arco/'
            'lc_glad.glcluc_c_30m_s_20200101_20201231_go_epsg.4326_v20230901.tif')
glad = rxr.open_rasterio(glad_url, chunks=True).squeeze(drop=True)
glad
```

This is a global image in Lat/Lon. Get the bounding box of our flooded area in Lat/Lon and clip the image to it using [`rio.clip_box()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.clip_box).


```python
bbox = flooded.rio.transform_bounds('EPSG:4326')
glad = glad.rio.clip_box(*bbox)
```

The GLAD data has a resolution of 30m, while our flooded area has a resolution of 10m. Reproject the clipped image to match the grid of the flooded area using [`rio.reproject_match()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.reproject_match). We use the nearest neighbor resampling to keep the original class values. Each 30m pixel is split into 3x3 pixels of 10m, so we can compare both images pixel by pixel.


```python
glad = glad.rio.reproject_match(flooded, resampling=Resampling.nearest)
```

GLCLUC encodes land cover, tree height and change type in pixel values from 0 to 254. The values 244 to 249 represent cropland. Select the cropland pixels. The result is a boolean image, where `True` represents the cropland.

The GLAD image covers the full bounding box of the district. Load the *before* mosaic from the first notebook, which has `NaN` values outside the district, and keep only the cropland pixels inside the district.


```python
cropland = (glad >= 244) & (glad <= 249)

before_path = os.path.join(output_folder, 'before.tif')
if not os.path.exists(before_path):
    print(f'Before mosaic not found at {before_path}.',
          'Using default mosaic.')
    before_path = (
        'https://storage.googleapis.com/spatialthoughts-public-data'
        '/python-remote-sensing/before.tif')

before = rxr.open_rasterio(before_path, masked=True, chunks=True).squeeze(drop=True)
cropland = cropland & before.notnull()
```

Run this computation using the local Dask cluster and load the data into memory using `.compute()`.


```python
%%time
cropland = cropland.compute()
```

### Calculate the Affected Cropland Area

A pixel is affected cropland if it is both flooded and cropland. Combine both images using the `&` (and) operator, then count the pixels and convert the count to hectares.


```python
flooded_cropland = (flooded == 1) & cropland

flooded_cropland_pixels = flooded_cropland.sum().item()
flooded_cropland_area_ha = flooded_cropland_pixels * pixel_area_m2 / 10000
print(f'Affected cropland area: {flooded_cropland_area_ha:,.0f} hectares')
```

    Affected cropland area: 230 hectares


Calculate the share of the inundated area that was cropland.


```python
cropland_share = flooded_cropland_area_ha / flooded_area_ha * 100
print(f'{cropland_share:.1f}% of the inundated area was cropland')
```

    7.1% of the inundated area was cropland


### Visualize the Affected Cropland

Combine the images into a single image with one value for each category: 1 for cropland that was not flooded, 2 for flooded areas that were not cropland and 3 for flooded cropland. Plotting a full resolution image of the district is slow, so we create a preview at 100m resolution using [`rio.reproject()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.reproject). Each preview pixel covers 10x10 pixels of the original image. We use the maximum resampling, so a preview pixel shows the highest category within it. This ensures that small flooded patches remain visible in the preview.


```python
categories = cropland * 1 + (flooded == 1) * 2
categories = categories.astype('uint8').rio.write_nodata(0)
preview = categories.rio.reproject(
    categories.rio.crs, resolution=100, resampling=Resampling.max)
```


```python
fig, ax = plt.subplots(1, 1)
fig.set_size_inches(10, 7)

colors = ['#f0c000', '#4a90d9', '#d7191c']
preview.where(preview > 0).plot.imshow(
    ax=ax, cmap=ListedColormap(colors), vmin=0.5, vmax=3.5, add_colorbar=False)

legend_items = [
    Patch(color=colors[0], label='Cropland'),
    Patch(color=colors[1], label='Flooded (other)'),
    Patch(color=colors[2], label='Flooded cropland'),
]
ax.legend(handles=legend_items, loc='lower left')
ax.set_axis_off()
ax.set_aspect('equal')
ax.set_title('Cropland Affected by the 2018 Floods')
plt.show()
```


    
![](python-remote-sensing-output/projects/flood_mapping/03_calculate_flood_impact_files/03_calculate_flood_impact_36_0.png)
    


Close the Dask client. This prevents multiple clients being instantiated when running different notebooks on the same machine. This is not required on Colab but a good practice when you are running it on a local machine. Uncomment and run to shut down the Dask cluster.


```python
#client.shutdown()
```
