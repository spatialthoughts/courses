### Overview

In this notebook, we will prepare the data for creating a [STAC](https://stacspec.org/) catalog for your chosen region of interest. The catalog will have two collections from two very different sources:

- **ETH Global Canopy Height (2020)**: a 10m canopy height model hosted on Google Earth Engine. A single band image that we fetch it with [XEE](https://github.com/google/Xee) and export it as a set of 10000 x 10000 pixel tiles.
- **JRC Global Surface Water Monthly History (2024)**: monthly water maps published by the European Commission Joint Research Centre as individual tiles for each month. We read only the pixels for our district directly from the cloud and save one file per month.

These datasets are representative of a typical workflow of publishing datasets which can be split by space (tiled across a region) and time (tiled by time step). You may replace the above datasets with any other dataset of your choice for this project.

### Overview of the Task

We first select an Admin2 (district) boundary using the FieldMaps administrative boundaries GeoParquet file. We then export the canopy height tiles and the monthly surface water maps as COGs. For each source, we also save the metadata (dates, resolution, license, etc.) needed to create the STAC catalog in the next notebook.

*Note: You must have a Google Earth Engine account to complete this section. If you do not have one, [follow our guide](https://courses.spatialthoughts.com/gee-sign-up.html) to sign up.*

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
    drive_data_folder = 'python-remote-sensing/projects/create_stac_catalog'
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
  !pip install xee rioxarray dask['distributed'] lonboard
```

Import all required libraries.


```python
import duckdb
import ee
import geopandas as gpd
import json
import math
import matplotlib.pyplot as plt
import os
import pandas as pd
import rioxarray as rxr
import xarray as xr
from dask.distributed import Client, WorkerPlugin
from lonboard import viz
from matplotlib.colors import ListedColormap
from rioxarray.merge import merge_arrays
from shapely.geometry import box, mapping
from xee import helpers
```

### Initialize EE and Dask Cluster

Initialize EE with the [High-Volume EndPoint](https://developers.google.com/earth-engine/guides/processing_environments#high-volume_endpoint) which is recommended to be used with XEE for workflows that primarily extract data from stored assets. Replace the value of the `cloud_project` variable with your own project id that is linked with GEE.


```python
cloud_project = 'spatialthoughts' # replace with your project id

try:
    ee.Initialize(
        project=cloud_project,
        opt_url='https://earthengine-highvolume.googleapis.com')
except Exception:
    ee.Authenticate()
    ee.Initialize(
        project=cloud_project,
        opt_url='https://earthengine-highvolume.googleapis.com')
```

Setup a local Dask cluster.


```python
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

Each of our Dask workers need Earth Engine authentication. Initialize Dask workers using `ee.Initialize()`.


```python
class EEPlugin(WorkerPlugin):
    def __init__(self):
        pass
    def setup(self, worker):
        self.worker = worker
        try:
            ee.Initialize(
                project=cloud_project,
                opt_url='https://earthengine-highvolume.googleapis.com')
        except Exception:
            ee.Authenticate()
            ee.Initialize(
                project=cloud_project,
                opt_url='https://earthengine-highvolume.googleapis.com')

ee_plugin = EEPlugin()
client.register_plugin(ee_plugin)
```

### Select the Target Admin Boundary

[FieldMaps](https://fieldmaps.io/data/) provides open datasets of global administrative boundaries. We use [DuckDB](https://duckdb.org/) to query the Admin2 boundaries GeoParquet file directly from the cloud and select a single district in Karnataka as our target.

Initialize DuckDB and enable the spatial extension.


```python
con = duckdb.connect()
con.install_extension('spatial')
con.load_extension('spatial')
```

The source is a single large GeoParquet file containing global Admin2 boundaries.


```python
parquet_url = 'https://data.fieldmaps.io/edge-matched/open/intl/adm2_polygons.parquet'
```

Query all Admin2 districts within the state of Karnataka, India. `adm0_src` is the [3-digit ISO code](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) for the country.


```python
country = 'IND'
adm1_name = 'Karnātaka'

query = f'''
SELECT adm1_name, adm1_id, adm2_name, adm2_id, ST_AsWKB(geometry) AS geometry
FROM read_parquet('{parquet_url}')
WHERE
  adm0_src = '{country}' and
  adm1_name = '{adm1_name}'
'''

admin2_df = con.sql(query).df()
admin2_df
```

Convert the query result to a GeoPandas GeoDataFrame.


```python
admin2_gdf = gpd.GeoDataFrame(
    admin2_df,
    geometry=gpd.GeoSeries.from_wkb(admin2_df['geometry'].apply(bytes)),
    crs='EPSG:4326')
admin2_gdf
```

Visualize all the districts of Karnataka to see the exact `adm2_name` spelling for the district you want to pick.


```python
viz(admin2_gdf)
```

Set the name of the district you want to use as your target boundary.


```python
selected = 'Mysore'
```

Filter the GeoDataFrame to the selected district.


```python
target_gdf = admin2_gdf[admin2_gdf['adm2_name'] == selected].reset_index(drop=True)
target_gdf
```

Visualize the selected district boundary.


```python
viz(target_gdf)
```

Extract the bounding box and geometry of the selected district. We will use these to select the tiles and pixels to export.


```python
bbox = target_gdf.total_bounds
xmin, ymin, xmax, ymax = bbox
district_geometry = target_gdf.geometry.union_all()
```

### Part 1: Export ETH Global Canopy Height Tiles

The [ETH Global Sentinel-2 10m Canopy Height (2020)](https://gee-community-catalog.org/projects/canopy/) dataset maps the height of the top of the canopy across the globe for the year 2020. It was created by combining GEDI spaceborne LiDAR measurements with Sentinel-2 imagery using a deep learning model. The dataset is available in Earth Engine via the [GEE Community Catalog](https://gee-community-catalog.org/).

Load the canopy height image. It has a single band `b1` containing the canopy height in meters.


```python
canopy_image = ee.Image('users/nlang/ETH_GlobalCanopyHeight_2020_10m_v1')
```

Extract the native pixel grid of the image using the XEE helper function [`extract_grid_params()`](https://xee.readthedocs.io/en/latest/_autosummary/xee.extract_grid_params.html). This gives us the CRS, the affine transform (pixel size and origin) and the dimensions of the global image.


```python
native_grid = helpers.extract_grid_params(canopy_image)
native_grid
```

The image stores the date range of the source imagery in the `system:time_start` and `system:time_end` properties. We extract them as [RFC 3339](https://datatracker.ietf.org/doc/html/rfc3339) strings, the date format required by STAC.


```python
date_format = "YYYY-MM-dd'T'HH:mm:ss'Z'"
canopy_start = ee.Date(canopy_image.get('system:time_start')).format(date_format).getInfo()
canopy_end = ee.Date(canopy_image.get('system:time_end')).format(date_format).getInfo()
print(canopy_start, canopy_end)
```

#### Design the Tile Grid

When splitting a large raster into tiles for a STAC catalog, a few [best practices](https://github.com/radiantearth/stac-spec/blob/master/best-practices.md) help keep the catalog consistent and easy to extend.

- Keep the native CRS and pixel grid of the source. No resampling means no loss of information, and every tile lines up exactly with its neighbours.
- Anchor the tiles to a fixed global grid starting at the origin of the dataset. Each tile then gets a stable row/column id. If you later export a neighbouring district, the shared tiles have the same id and never overlap.
- Use a fixed tile size. Each tile becomes one STAC Item, so the tile size controls how many Items the catalog has.
- Keep the full tile extent, but clip the data to the district. Every tile covers its complete block of the grid, while the pixels outside the district boundary are set to nodata. The nodata pixels compress very well, so they add little to the file size.

Set the tile size and extract the pixel size and origin from the native grid.


```python
tile_size = 10000
x_res, _, origin_x, _, y_res, origin_y = native_grid['crs_transform']
tile_width = tile_size * x_res
tile_height = tile_size * -y_res
print(f'Each tile covers {tile_width:.4f} x {tile_height:.4f} degrees')
```

Find the range of tile rows and columns covering the bounding box of the district. Rows are counted southwards from the top of the grid and columns eastwards from the left edge.


```python
col_start = math.floor((xmin - origin_x) / tile_width)
col_end = math.floor((xmax - origin_x) / tile_width)
row_start = math.floor((origin_y - ymax) / tile_height)
row_end = math.floor((origin_y - ymin) / tile_height)
print(f'Rows: {row_start}-{row_end}, Columns: {col_start}-{col_end}')
```

Create a polygon for each tile using [`shapely.geometry.box()`](https://shapely.readthedocs.io/en/stable/reference/shapely.box.html) and keep only the tiles that intersect the district.


```python
tiles = []
for row in range(row_start, row_end + 1):
    for col in range(col_start, col_end + 1):
        tile_xmin = origin_x + col * tile_width
        tile_ymax = origin_y - row * tile_height
        tiles.append({
            'tile_id': f'r{row:04d}_c{col:04d}',
            'row': row,
            'col': col,
            'geometry': box(tile_xmin, tile_ymax - tile_height,
                            tile_xmin + tile_width, tile_ymax)
        })

tiles_gdf = gpd.GeoDataFrame(tiles, crs=native_grid['crs'])
tiles_gdf = tiles_gdf[tiles_gdf.intersects(district_geometry)].reset_index(drop=True)
print(f'{len(tiles_gdf)} tiles intersect the district')
```

Visualize the tile grid with the district boundary.


```python
fig, ax = plt.subplots(1, 1)
fig.set_size_inches(6, 6)
tiles_gdf.boundary.plot(ax=ax, color='gray', linewidth=0.5)
target_gdf.boundary.plot(ax=ax, color='red', linewidth=1)
for tile in tiles_gdf.itertuples():
    center = tile.geometry.centroid
    ax.annotate(tile.tile_id, (center.x, center.y), ha='center', fontsize=6)
ax.set_title('Canopy Height Tile Grid')
ax.set_axis_off()
plt.show()
```


    
![](python-remote-sensing-output/projects/create_stac_catalog/01_prepare_data_files/01_prepare_data_49_0.png)
    


#### Clip the Image to the District

Convert the district boundary to an Earth Engine geometry and clip the image with [`ee.Image.clip()`](https://developers.google.com/earth-engine/apidocs/ee-image-clip). The clipping is done on the Earth Engine servers. The pixels outside the district are masked and XEE returns them as NaN values.


```python
district_ee = ee.Geometry(mapping(district_geometry))
canopy_clipped = canopy_image.clip(district_ee)
```

#### Read the Data with XEE

We now open the clipped image with XEE over the combined extent of all the tiles. The grid parameters use the native pixel size, with the origin at the top-left corner of the first tile, so every tile maps to an exact block of 10000 x 10000 pixels. XEE reads ImageCollections, so we wrap our image in an `ee.ImageCollection`. We use a chunk size of 2500 pixels, so each tile is split into 16 chunks that the Dask workers fetch from Earth Engine in parallel.


```python
grid_xmin = origin_x + col_start * tile_width
grid_ymax = origin_y - row_start * tile_height
n_cols = col_end - col_start + 1
n_rows = row_end - row_start + 1

grid_params = {
    'crs': native_grid['crs'],
    'crs_transform': (x_res, 0, grid_xmin, 0, y_res, grid_ymax),
    'shape_2d': (n_cols * tile_size, n_rows * tile_size),
}

ds = xr.open_dataset(
    ee.ImageCollection([canopy_clipped]),
    engine='ee',
    **grid_params,
    chunks={'x': 1024, 'y': 1024}
)
ds
```

Select the band and the single time step. XEE returns masked pixels as NaN values in a `float32` array. Canopy heights are whole numbers of meters, so we convert the data back to `uint8` to keep the files small. We use 255 as the nodata value, since no tree comes close to 255m in height, and register it with [`rio.write_nodata()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.write_nodata).


```python
canopy_nodata = 255
canopy_da = ds['b1'].isel(time=0).squeeze()
canopy_da = canopy_da.fillna(canopy_nodata).astype('uint8')
canopy_da = canopy_da.rio.write_nodata(canopy_nodata)
canopy_da
```

#### Export the Tiles as COGs

We follow the [STAC catalog layout best practice](https://github.com/radiantearth/stac-spec/blob/master/best-practices.md#catalog-layout) of keeping each collection in its own folder. Each tile is selected from the full array by its pixel offsets and written as a COG with [`rio.to_raster()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.to_raster) using the [GDAL COG driver](https://gdal.org/en/stable/drivers/raster/cog.html). The driver adds internal tiling and overviews automatically. Calling `to_raster()` triggers the Dask computation, and the workers fetch the pixels for each tile from Earth Engine in parallel. Tiles that already exist are skipped so you can re-run the cell if it is interrupted.


```python
canopy_folder = os.path.join(output_folder, 'eth_canopy_height')
if not os.path.exists(canopy_folder):
    os.mkdir(canopy_folder)
```


```python
%%time
for tile in tiles_gdf.itertuples():
    filename = f'eth_canopy_height_2020_{tile.tile_id}.tif'
    output_path = os.path.join(canopy_folder, filename)
    if os.path.exists(output_path):
        print(f'{output_path} already exists - skipping')
        continue
    y_start = (tile.row - row_start) * tile_size
    x_start = (tile.col - col_start) * tile_size
    tile_da = canopy_da.isel(
        y=slice(y_start, y_start + tile_size),
        x=slice(x_start, x_start + tile_size))
    tile_da.rio.to_raster(output_path, driver='COG', compress='DEFLATE')
    print(f'Saved {output_path}')
```

#### Preview the Tiles

COGs contain overviews (lower-resolution copies of the data). We can read an overview instead of the full resolution data using the `overview_level` parameter of [`rioxarray.open_rasterio()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray-open-rasterio), then combine all tiles with [`merge_arrays()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.merge.merge_arrays) for a quick preview.


```python
previews = []
for tile in tiles_gdf.itertuples():
    path = os.path.join(canopy_folder, f'eth_canopy_height_2020_{tile.tile_id}.tif')
    previews.append(rxr.open_rasterio(path, overview_level=2))

canopy_preview = merge_arrays(previews)
canopy_preview = canopy_preview.where(canopy_preview != canopy_nodata)

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7, 6)
canopy_preview.squeeze().plot.imshow(
    ax=ax, cmap='YlGn', vmin=0, vmax=30,
    cbar_kwargs={'label': 'Canopy height (m)'})
tiles_gdf.boundary.plot(ax=ax, color='gray', linewidth=0.5)
target_gdf.boundary.plot(ax=ax, color='red', linewidth=1)
ax.set_title('ETH Global Canopy Height 2020')
ax.set_axis_off()
ax.set_aspect('equal')
plt.show()
```


    
![](python-remote-sensing-output/projects/create_stac_catalog/01_prepare_data_files/01_prepare_data_60_0.png)
    


#### Create Thumbnails

STAC clients such as [STAC Browser](https://radiantearth.github.io/stac-browser/) show a small preview image for each Item and Collection. These are added to the catalog as [thumbnail assets](https://github.com/radiantearth/stac-spec/blob/master/best-practices.md#list-of-asset-roles): small PNG or JPEG images, ideally smaller than 600 x 600 pixels, that load quickly in a web browser.

We create a thumbnail for each tile by reading a coarser overview of the COG. Since the tiles are clipped, we crop it to the part of the tile within the district with [`rio.clip_box()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.clip_box) and save it with [`plt.imsave()`](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imsave.html) using the same colormap as our preview. The nodata pixels are set to NaN, which are saved as transparent pixels. Each thumbnail is saved next to its COG with the same name.


```python
for tile in tiles_gdf.itertuples():
    item_id = f'eth_canopy_height_2020_{tile.tile_id}'
    tile_preview = rxr.open_rasterio(
        os.path.join(canopy_folder, f'{item_id}.tif'), overview_level=3)
    footprint = tile.geometry.intersection(district_geometry)
    tile_preview = tile_preview.rio.clip_box(*footprint.bounds)
    tile_preview = tile_preview.where(tile_preview != canopy_nodata)
    output_path = os.path.join(canopy_folder, f'{item_id}.png')
    plt.imsave(output_path, tile_preview.squeeze(), cmap='YlGn', vmin=0, vmax=30)
    print(f'Saved {output_path}')
```

Create a thumbnail for the collection from a mosaic of all the tiles. We read the coarsest overview of each tile, merge them and crop the mosaic to the bounding box of the district.


```python
collection_previews = []
for tile in tiles_gdf.itertuples():
    path = os.path.join(canopy_folder, f'eth_canopy_height_2020_{tile.tile_id}.tif')
    collection_previews.append(rxr.open_rasterio(path, overview_level=4))

canopy_mosaic = merge_arrays(collection_previews)
canopy_mosaic = canopy_mosaic.rio.clip_box(*bbox)
canopy_mosaic = canopy_mosaic.where(canopy_mosaic != canopy_nodata)
output_path = os.path.join(canopy_folder, 'thumbnail.png')
plt.imsave(output_path, canopy_mosaic.squeeze(), cmap='YlGn', vmin=0, vmax=30)
print(f'Saved {output_path}')
```

#### Save the Metadata

The next notebook will turn each tile into a STAC Item and the dataset into a STAC Collection. We save the item-level metadata (id, file names of the COG and thumbnail, date range and footprint) as a GeoJSON file, with one feature per tile. The file name is stored relative to the collection folder so the catalog stays portable. Since the tiles are clipped, the footprint of each tile is the part of the tile that falls within the district.


```python
canopy_items = tiles_gdf.copy()
canopy_items['id'] = 'eth_canopy_height_2020_' + canopy_items['tile_id']
canopy_items['href'] = canopy_items['id'] + '.tif'
canopy_items['thumbnail'] = canopy_items['id'] + '.png'
canopy_items['geometry'] = canopy_items.intersection(district_geometry)
canopy_items['start_datetime'] = canopy_start
canopy_items['end_datetime'] = canopy_end
canopy_items = canopy_items[['id', 'tile_id', 'row', 'col', 'href', 'thumbnail',
                             'start_datetime', 'end_datetime', 'geometry']]

output_path = os.path.join(canopy_folder, 'items.geojson')
canopy_items.to_file(output_path)
print(f'Saved to {output_path}')
canopy_items
```

Collection-level metadata describes the whole dataset: its license, citation, pixel grid and band. The resolution and date range come from the data itself, and the descriptive fields come from the [dataset page](https://gee-community-catalog.org/projects/canopy/).


```python
canopy_metadata = {
    'id': 'eth-canopy-height-2020',
    'title': 'ETH Global Sentinel-2 10m Canopy Height (2020)',
    'description': ('Global canopy top height for the year 2020, estimated from '
                    'Sentinel-2 imagery using a deep learning model trained on '
                    'GEDI spaceborne LiDAR data.'),
    'license': 'CC-BY-4.0',
    'citation': ('Lang, N., Jetz, W., Schindler, K., & Wegner, J. D. (2023). '
                 'A high-resolution canopy height model of the Earth. '
                 'Nature Ecology & Evolution, 7, 1778-1789.'),
    'doi': '10.1038/s41559-023-02206-6',
    'source_url': 'https://gee-community-catalog.org/projects/canopy/',
    'ee_asset': 'users/nlang/ETH_GlobalCanopyHeight_2020_10m_v1',
    'thumbnail': 'thumbnail.png',
    'start_datetime': canopy_start,
    'end_datetime': canopy_end,
    'gsd': 10,
    'crs': native_grid['crs'],
    'resolution': [x_res, -y_res],
    'tile_size': [tile_size, tile_size],
    'data_type': 'uint8',
    'nodata': canopy_nodata,
    'bands': [{
        'name': 'canopy_height',
        'description': 'Canopy top height',
        'unit': 'm',
    }],
}

output_path = os.path.join(canopy_folder, 'metadata.json')
with open(output_path, 'w') as f:
    json.dump(canopy_metadata, f, indent=2)
print(f'Saved to {output_path}')
```

### Part 2: Export JRC Global Surface Water Monthly History

The [JRC Global Surface Water](https://global-surface-water.appspot.com/) dataset maps the location of surface water from 1984 onwards using Landsat imagery. Version 1.5 extends the data to 2024. The *Monthly Water History* product records whether water was detected in each pixel in each month.

| Value | Description |
|---|---|
| 0 | No observations |
| 1 | Not water |
| 2 | Water detected |

The [download page](https://global-surface-water.appspot.com/download) provides a Python script that downloads the data as 10 x 10 degree GeoTIFF tiles of 40000 x 40000 pixels. Each tile is around 40MB and our district covers a small part of it. These tiles are COGs, so instead of downloading whole tiles, we adapt the URL pattern from the script and read only the pixels within our district.

> Note: The *Yearly Water History* for 2022-2024 is only available as an Earth Engine asset, so we use the *Monthly Water History*, which is available for download as GeoTIFF files.

Set the base URL for the monthly history files and the year to export. The monthly history files are available for 2022, 2023 and 2024.


```python
base_url = ('https://s3.waw4-1.cloudferro.com/swift/v1/global-surface-water/'
            'download2024/monthlyhistory/VER1-5')
year = 2024
```

The tiles are named after their top-left corner, for example `70E_20N` covers longitudes 70E to 80E and latitudes 10N to 20N. Find the ids of all tiles covering the bounding box of our district.


```python
gsw_tiles = []
for lng in range(math.floor(xmin / 10) * 10, math.ceil(xmax / 10) * 10, 10):
    for lat in range(math.ceil(ymax / 10) * 10, math.floor(ymin / 10) * 10, -10):
        lng_str = f'{abs(lng)}W' if lng < 0 else f'{lng}E'
        lat_str = f'{abs(lat)}S' if lat < 0 else f'{lat}N'
        gsw_tiles.append(f'{lng_str}_{lat_str}')
gsw_tiles
```

#### Read, Clip and Export the Monthly Maps

For each month, we read the tiles covering the district and use [`rio.clip_box()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.clip_box) to read only the pixels within its bounding box. If the district spans multiple tiles, [`merge_arrays()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.merge.merge_arrays) stitches them together. We then clip the result to the district boundary with [`rio.clip()`](https://corteva.github.io/rioxarray/stable/rioxarray.html#rioxarray.raster_array.RasterArray.clip) and save it as a COG.

The source files have no nodata value, and 0 is a valid value meaning *No observations*. We set 255 as the nodata value so the pixels outside the district boundary are not confused with real data.

Unlike the canopy height data, the monthly maps are not split into tiles. Every month covers the same small area, so one file per month (one STAC Item per month) is the simplest structure.


```python
gsw_folder = os.path.join(output_folder, 'jrc_gsw_monthly_history')
if not os.path.exists(gsw_folder):
    os.mkdir(gsw_folder)
gsw_nodata = 255
```


```python
%%time
for month in range(1, 13):
    filename = f'jrc_gsw_monthly_history_{year}_{month:02d}.tif'
    output_path = os.path.join(gsw_folder, filename)
    if os.path.exists(output_path):
        print(f'{output_path} already exists - skipping')
        continue
    month_arrays = []
    for tile_id in gsw_tiles:
        url = (f'{base_url}/{year}/{year}_{month:02d}/'
               f'monthlyhistory_{tile_id}_v1_5_{year}_{month:02d}.tif')
        tile_da = rxr.open_rasterio(url, chunks={'x': 1024, 'y': 1024})
        month_arrays.append(tile_da.rio.clip_box(*bbox))
    month_da = merge_arrays(month_arrays)
    month_da = month_da.rio.write_nodata(gsw_nodata)
    month_da = month_da.rio.clip(target_gdf.geometry)
    month_da.rio.to_raster(output_path, driver='COG', compress='DEFLATE')
    print(f'Saved {output_path}')
```

#### Preview the Monthly Maps

Read the first overview of each file and plot the 12 months side by side. During the monsoon months, many pixels have *No observations* due to persistent cloud cover.


```python
gsw_cmap = ListedColormap(['#cccccc', '#f5f0e1', '#0000ff'])

fig, axes = plt.subplots(3, 4)
fig.set_size_inches(12, 9)
for month, ax in zip(range(1, 13), axes.flat):
    path = os.path.join(gsw_folder, f'jrc_gsw_monthly_history_{year}_{month:02d}.tif')
    preview = rxr.open_rasterio(path, overview_level=3, masked=True)
    preview.squeeze().plot.imshow(
        ax=ax, cmap=gsw_cmap, vmin=-0.5, vmax=2.5, add_colorbar=False)
    ax.set_title(f'{year}-{month:02d}')
    ax.set_axis_off()
    ax.set_aspect('equal')

fig.suptitle('JRC Monthly Water History (gray: no observations, beige: not water, blue: water)')
plt.tight_layout()
plt.show()
```


    
![](python-remote-sensing-output/projects/create_stac_catalog/01_prepare_data_files/01_prepare_data_78_0.png)
    


#### Create Thumbnails

Create a thumbnail for each month by reading the fourth overview of the file and saving it with the same colormap as the preview.


```python
for month in range(1, 13):
    item_id = f'jrc_gsw_monthly_history_{year}_{month:02d}'
    month_preview = rxr.open_rasterio(
        os.path.join(gsw_folder, f'{item_id}.tif'), overview_level=3, masked=True)
    output_path = os.path.join(gsw_folder, f'{item_id}.png')
    plt.imsave(output_path, month_preview.squeeze(), cmap=gsw_cmap, vmin=-0.5, vmax=2.5)
    print(f'Saved {output_path}')
```

For the collection thumbnail, we combine all 12 months to show the maximum water extent of the year. Since the class values are ordered (0: no observations, 1: not water, 2: water), taking the maximum value of each pixel across the months gives *Water* if water was detected in any month, *Not water* if the pixel was observed but never had water, and *No observations* otherwise.


```python
monthly_previews = []
for month in range(1, 13):
    path = os.path.join(gsw_folder, f'jrc_gsw_monthly_history_{year}_{month:02d}.tif')
    monthly_previews.append(rxr.open_rasterio(path, overview_level=3, masked=True))

max_extent = xr.concat(monthly_previews, dim='month').max(dim='month')
output_path = os.path.join(gsw_folder, 'thumbnail.png')
plt.imsave(output_path, max_extent.squeeze(), cmap=gsw_cmap, vmin=-0.5, vmax=2.5)
print(f'Saved {output_path}')
```

#### Save the Metadata

Each monthly file is one STAC Item covering the full month. We read the footprint and pixel size from the files we saved, and compute the start and end of each month with [`pd.offsets.MonthEnd`](https://pandas.pydata.org/docs/reference/api/pandas.tseries.offsets.MonthEnd.html).


```python
gsw_items = []
for month in range(1, 13):
    item_id = f'jrc_gsw_monthly_history_{year}_{month:02d}'
    path = os.path.join(gsw_folder, f'{item_id}.tif')
    item_da = rxr.open_rasterio(path)
    start = pd.Timestamp(year=year, month=month, day=1)
    end = start + pd.offsets.MonthEnd(1) + pd.Timedelta(hours=23, minutes=59, seconds=59)
    gsw_items.append({
        'id': item_id,
        'href': f'{item_id}.tif',
        'thumbnail': f'{item_id}.png',
        'start_datetime': start.strftime('%Y-%m-%dT%H:%M:%SZ'),
        'end_datetime': end.strftime('%Y-%m-%dT%H:%M:%SZ'),
        'geometry': box(*item_da.rio.bounds()),
    })

gsw_items = gpd.GeoDataFrame(gsw_items, crs=item_da.rio.crs)
gsw_resolution = [abs(r) for r in item_da.rio.resolution()]

output_path = os.path.join(gsw_folder, 'items.geojson')
gsw_items.to_file(output_path)
print(f'Saved to {output_path}')
gsw_items
```

Save the collection-level metadata. The descriptive fields come from the [download page](https://global-surface-water.appspot.com/download) and the Data Users Guide. The dataset is free to use but requires the attribution *Source: EC JRC/Google* on published maps.


```python
gsw_metadata = {
    'id': 'jrc-gsw-monthly-history-2024',
    'title': 'JRC Global Surface Water Monthly History 2024 (v1.5)',
    'description': ('Monthly maps of surface water detected from Landsat imagery, '
                    'produced by the European Commission Joint Research Centre.'),
    'license': 'other',
    'license_text': ('Produced under the Copernicus Programme and provided free '
                     'of charge, without restriction of use.'),
    'attribution': 'Source: EC JRC/Google',
    'citation': ('Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). '
                 'High-resolution mapping of global surface water and its '
                 'long-term changes. Nature, 540, 418-422.'),
    'doi': '10.1038/nature20584',
    'source_url': 'https://global-surface-water.appspot.com/download',
    'version': '1.5',
    'thumbnail': 'thumbnail.png',
    'start_datetime': gsw_items['start_datetime'].min(),
    'end_datetime': gsw_items['end_datetime'].max(),
    'gsd': 30,
    'crs': str(item_da.rio.crs),
    'resolution': gsw_resolution,
    'data_type': 'uint8',
    'nodata': gsw_nodata,
    'bands': [{
        'name': 'water',
        'description': 'Water detection for the month',
    }],
    'classes': [
        {'value': 0, 'name': 'no_observations', 'description': 'No observations',
         'color_hint': 'CCCCCC'},
        {'value': 1, 'name': 'not_water', 'description': 'Not water',
         'color_hint': 'F5F0E1'},
        {'value': 2, 'name': 'water', 'description': 'Water detected',
         'color_hint': '0000FF'},
    ],
}

output_path = os.path.join(gsw_folder, 'metadata.json')
with open(output_path, 'w') as f:
    json.dump(gsw_metadata, f, indent=2)
print(f'Saved to {output_path}')
```
