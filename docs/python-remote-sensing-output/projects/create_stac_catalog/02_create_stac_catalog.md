### Overview

[SpatioTemporal Asset Catalog (STAC)](https://stacspec.org/) is a standard way to describe geospatial data so that it can be searched and loaded by any STAC-aware tool. A *static* STAC catalog is just a set of JSON files sitting next to the data. It needs no server or database, so it can be hosted on any cloud storage bucket.

### Overview of the Task

In the previous notebook, we exported the ETH Global Canopy Height tiles and the JRC Global Surface Water monthly maps as COGs, along with their metadata. We will now use [pystac](https://pystac.readthedocs.io/) to create a static STAC catalog with one Collection per dataset and one Item per file. We then test the catalog by reading it back and loading the data into XArray with [odc-stac](https://odc-stac.readthedocs.io/). In the next notebook, we will upload the catalog to a cloud storage bucket so anyone can use it.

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
    drive_data_folder = 'python-remote-sensing/create_stac_catalog'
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

If we are on Google Colab, install the required packages. Local runtimes are expected to have the packages already installed.


```python
%%capture
if environment in ['colab', 'colab_enterprise']:
  !pip install pystac odc-stac rioxarray dask['distributed']
```

Import all required libraries.


```python
import geopandas as gpd
import json
import matplotlib.pyplot as plt
import os
import pystac
import rioxarray as rxr
from dask.distributed import Client
from odc import stac
from pystac.extensions.classification import Classification, ClassificationExtension
from pystac.extensions.projection import ProjectionExtension
from pystac.extensions.scientific import ScientificExtension
from pystac.utils import str_to_datetime
from shapely.geometry import mapping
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

### Review the Prepared Data

The previous notebook saved each dataset in its own folder, with three kinds of files:

- The COGs (`.tif`)
- `items.geojson`: one feature per file with its id, file name, date range and footprint
- `metadata.json`: information about the whole dataset such as the license, citation, resolution and band

Set the folders to include in the catalog.


```python
collection_folders = ['eth_canopy_height', 'jrc_gsw_monthly_history']
```

Let's look at the metadata of the surface water dataset.


```python
collection_folder = os.path.join(output_folder, 'jrc_gsw_monthly_history')
with open(os.path.join(collection_folder, 'metadata.json')) as f:
    metadata = json.load(f)
print(json.dumps(metadata, indent=2))
```

Read the item list. GeoPandas converts the date columns to timestamps automatically.


```python
items_gdf = gpd.read_file(os.path.join(collection_folder, 'items.geojson'))
items_gdf
```

### Create the STAC Catalog

A STAC catalog is a hierarchy of three types of objects:

- **[Catalog](https://pystac.readthedocs.io/en/stable/api/catalog.html)**: the root of the catalog that links to the collections.
- **[Collection](https://pystac.readthedocs.io/en/stable/api/collection.html)**: a dataset. It describes what is common to all its items, such as the license, the spatial and temporal extent and the citation.
- **[Item](https://pystac.readthedocs.io/en/stable/api/item.html)**: a single footprint and date range, with one or more *assets* (the actual files).

Create the root catalog.


```python
catalog = pystac.Catalog(
    id='stac-catalog',
    title='STAC Catalog',
    description='A STAC catalog created in Cloud Native Remote Sensing with Python course'
)
```

#### Create an Item

We write a function that creates a STAC Item from a row of `items.geojson`. Each Item has

- A footprint geometry and bounding box in WGS84 latitude/longitude, as required by STAC.
- A date range using the `start_datetime` and `end_datetime` fields. Both of our datasets cover a time period rather than a single moment, so `datetime` is set to `None`.
- The ground sample distance (`gsd`) of the data.
- A data asset pointing to the COG. The [STAC 1.1 `bands`](https://github.com/radiantearth/stac-spec/blob/master/commons/common-metadata.md#bands) array lists the bands in the file with the name, description and unit of each. Our files have a single band, but a multi-band file would have one entry per band, in the same order as in the file. The `data_type` and `nodata` are the same for all bands of a GeoTIFF, so they are set on the asset itself. These fields tell readers how to interpret the pixel values.
- A thumbnail asset pointing to the PNG preview of the COG. The `thumbnail` role tells STAC clients to use it as the preview image of the Item.
- The [Projection extension](https://github.com/stac-extensions/projection) with the CRS, shape and transform of the file. Tools like odc-stac use these to plan the data loading without opening each file. We read these values from the file using `rioxarray`, which only reads the file header.
- The [Classification extension](https://github.com/stac-extensions/classification) for categorical data such as the water classes. Each class has a value, a name, a description and a `color_hint` (a hex color without the `#`) that tells clients such as [STAC Browser](https://radiantearth.github.io/stac-browser/) which color to use when displaying it.


```python
def create_item(row, collection_folder, metadata):
    asset_path = os.path.abspath(os.path.join(collection_folder, row.href))
    da = rxr.open_rasterio(asset_path)

    item = pystac.Item(
        id=row.id,
        geometry=mapping(row.geometry),
        bbox=list(row.geometry.bounds),
        datetime=None,
        start_datetime=row.start_datetime.to_pydatetime(),
        end_datetime=row.end_datetime.to_pydatetime(),
        properties={'gsd': metadata['gsd']}
    )

    band = metadata['bands'][0]
    asset = pystac.Asset(
        href=asset_path,
        media_type=pystac.MediaType.COG,
        roles=['data'],
        title=band['description'],
        extra_fields={
            'data_type': metadata['data_type'],
            'nodata': metadata['nodata'],
            'bands': metadata['bands'],
        }
    )
    item.add_asset(band['name'], asset)

    thumbnail = pystac.Asset(
        href=os.path.abspath(os.path.join(collection_folder, row.thumbnail)),
        media_type=pystac.MediaType.PNG,
        roles=['thumbnail'],
        title='Thumbnail'
    )
    item.add_asset('thumbnail', thumbnail)

    proj = ProjectionExtension.ext(item, add_if_missing=True)
    proj.code = metadata['crs']
    proj.shape = list(da.rio.shape)
    proj.transform = list(da.rio.transform())[:6]

    if 'classes' in metadata:
        classes = [
            Classification.create(
                value=c['value'], name=c['name'], description=c['description'],
                color_hint=c['color_hint'])
            for c in metadata['classes']
        ]
        ClassificationExtension.ext(asset, add_if_missing=True).classes = classes

    return item
```

Test the function on the first row.


```python
item = create_item(items_gdf.iloc[0], collection_folder, metadata)
item
```

#### Create a Collection

The Collection is created from `metadata.json`. Its [extent](https://pystac.readthedocs.io/en/stable/api/collection.html#pystac.Extent) covers the footprints and dates of all its items. We add the citation and DOI with the [Scientific Citation extension](https://github.com/stac-extensions/scientific), and a link to the dataset page. The collection thumbnail is added as a collection-level asset. We also add [`item_assets`](https://github.com/radiantearth/stac-spec/blob/master/collection-spec/collection-spec.md#item_assets) to describe the assets that every Item in the collection has. This lets users and tools such as STAC Browser see the available bands without opening an Item. When the license is not a standard [SPDX license](https://spdx.org/licenses/), STAC uses `other` and expects a `license` link explaining the terms.


```python
def create_collection(metadata, items_gdf, collection_folder):
    extent = pystac.Extent(
        spatial=pystac.SpatialExtent([items_gdf.total_bounds.tolist()]),
        temporal=pystac.TemporalExtent([[
            str_to_datetime(metadata['start_datetime']),
            str_to_datetime(metadata['end_datetime'])
        ]])
    )

    description = metadata['description']
    if 'attribution' in metadata:
        description = f'{description} Attribution: {metadata["attribution"]}'

    collection = pystac.Collection(
        id=metadata['id'],
        title=metadata['title'],
        description=description,
        extent=extent,
        license=metadata['license'],
        summaries=pystac.Summaries({'gsd': [metadata['gsd']]})
    )

    sci = ScientificExtension.ext(collection, add_if_missing=True)
    sci.citation = metadata['citation']
    if 'doi' in metadata:
        sci.doi = metadata['doi']

    collection.add_link(pystac.Link(
        rel='about', target=metadata['source_url'],
        media_type='text/html', title='Dataset page'))
    if metadata['license'] == 'other':
        collection.add_link(pystac.Link(
            rel='license', target=metadata['source_url'],
            media_type='text/html', title=metadata['license_text']))

    thumbnail = pystac.Asset(
        href=os.path.abspath(os.path.join(collection_folder, metadata['thumbnail'])),
        media_type=pystac.MediaType.PNG,
        roles=['thumbnail'],
        title='Thumbnail'
    )
    collection.add_asset('thumbnail', thumbnail)

    band = metadata['bands'][0]
    collection.item_assets = {
        band['name']: pystac.ItemAssetDefinition.create(
            title=band['description'], description=None,
            media_type=pystac.MediaType.COG, roles=['data'],
            extra_fields={
                'data_type': metadata['data_type'],
                'nodata': metadata['nodata'],
                'bands': metadata['bands'],
            }),
        'thumbnail': pystac.ItemAssetDefinition.create(
            title='Thumbnail', description=None,
            media_type=pystac.MediaType.PNG, roles=['thumbnail']),
    }

    return collection
```

#### Build the Catalog

We now create a Collection for each folder, add its Items and add it to the catalog.

We also decide where each JSON file will be saved by setting its *self href*. We follow the [STAC catalog layout best practice](https://github.com/radiantearth/stac-spec/blob/master/best-practices.md#catalog-layout) of one folder per collection, with the root `catalog.json` in the parent folder. The COGs are already in the collection folders, so we save each `collection.json` and Item JSON file in the same folder, next to the COGs they describe.


```python
catalog.set_self_href(os.path.join(output_folder, 'catalog.json'))

for folder in collection_folders:
    collection_folder = os.path.join(output_folder, folder)
    with open(os.path.join(collection_folder, 'metadata.json')) as f:
        metadata = json.load(f)
    items_gdf = gpd.read_file(os.path.join(collection_folder, 'items.geojson'))

    collection = create_collection(metadata, items_gdf, collection_folder)
    catalog.add_child(collection)
    collection.set_self_href(os.path.join(collection_folder, 'collection.json'))

    for row in items_gdf.itertuples():
        item = create_item(row, collection_folder, metadata)
        collection.add_item(item)
        item.set_self_href(os.path.join(collection_folder, f'{item.id}.json'))

    print(f'Created collection {collection.id} with {len(items_gdf)} items')
```

Print the structure of the catalog with [`describe()`](https://pystac.readthedocs.io/en/stable/api/catalog.html#pystac.Catalog.describe).


```python
catalog.describe()
```

#### Save the Catalog

We save it as a [*self-contained*](https://pystac.readthedocs.io/en/stable/concepts.html#self-contained-catalogs) catalog. All links between the JSON files, and the links to the COGs, are stored as relative paths. This makes the catalog portable: we can copy the whole folder to a cloud bucket and it still works without any changes.


```python
catalog.make_all_asset_hrefs_relative()
catalog.save(catalog_type=pystac.CatalogType.SELF_CONTAINED)
print(f'Saved catalog to {catalog.get_self_href()}')
```

Validate all the JSON files against the STAC specification and extension schemas with [`validate_all()`](https://pystac.readthedocs.io/en/stable/api/catalog.html#pystac.Catalog.validate_all). It returns the number of valid objects and raises an error if any object is invalid.


```python
n_valid = catalog.validate_all()
print(f'{n_valid} STAC objects are valid')
```

Let's look at one of the saved Item JSON files.


```python
item_path = os.path.join(output_folder, 'jrc_gsw_monthly_history', 'jrc_gsw_monthly_history_2024_06.json')
with open(item_path) as f:
    print(f.read())
```

### Test the Catalog

We now read the catalog back from disk just like any user would, and load the data into XArray.


```python
catalog_path = os.path.join(output_folder, 'catalog.json')
local_catalog = pystac.Catalog.from_file(catalog_path)
for collection in local_catalog.get_collections():
    print(collection.id, '-', collection.title)
```

Get the items of the canopy height collection.


```python
canopy_collection = local_catalog.get_child('eth-canopy-height-2020')
canopy_items = list(canopy_collection.get_items())
canopy_items
```

Load the items with [`odc.stac.load()`](https://odc-stac.readthedocs.io/en/latest/_api/odc.stac.load.html). The tiles are combined into a single mosaic. Setting `crs='utm'` reprojects the data to the local UTM zone, so the `resolution` is in meters. For a quick preview, we request a coarser resolution of 50m. Since the files are COGs, only the overviews are read instead of the full resolution pixels. The tiles are clipped to the region, so we pass the bounding box of the collection to load only the area covered by the data.


```python
canopy_ds = stac.load(
    canopy_items,
    bands=['canopy_height'],
    bbox=canopy_collection.extent.spatial.bboxes[0],
    crs='utm',
    resolution=50,
    chunks={'x': 1024, 'y': 1024},
)
canopy_ds
```

The nodata value from the catalog is attached to the band. Mask the nodata pixels and plot the mosaic.


```python
canopy_da = canopy_ds['canopy_height'].squeeze()
canopy_da = canopy_da.where(canopy_da != canopy_da.nodata).compute()

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7, 6)
canopy_da.plot.imshow(
    ax=ax, cmap='YlGn', vmin=0, vmax=30,
    cbar_kwargs={'label': 'Canopy height (m)', 'orientation': 'horizontal',
                 'shrink': 0.5, 'pad': 0.02})
ax.set_title(canopy_collection.title)
ax.set_axis_off()
ax.set_aspect('equal')
plt.show()
```


    
![](python-remote-sensing-output/projects/create_stac_catalog/02_create_stac_catalog_files/02_create_stac_catalog_43_0.png)
    


Load the surface water collection at 100m resolution for a quick preview. Each monthly item becomes one step along the `time` dimension.


```python
water_collection = local_catalog.get_child('jrc-gsw-monthly-history-2024')
water_items = list(water_collection.get_items())

water_ds = stac.load(
    water_items,
    bands=['water'],
    crs='utm',
    resolution=100,
    chunks={'x': 1024, 'y': 1024},
)
water_ds
```

Count the number of months in which water was detected (class value 2) at each pixel, and mask the pixels outside the region.


```python
water_da = water_ds['water']
water_months = (water_da == 2).sum(dim='time')
water_months = water_months.where((water_da != water_da.nodata).any(dim='time'))
water_months = water_months.compute()

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7, 6)
water_months.plot.imshow(
    ax=ax, cmap='Blues', vmin=0, vmax=12,
    cbar_kwargs={'label': 'Months with water', 'orientation': 'horizontal',
                 'shrink': 0.5, 'pad': 0.02})
ax.set_title('Number of Months with Water Detected (2024)')
ax.set_axis_off()
ax.set_aspect('equal')
plt.show()
```


    
![](python-remote-sensing-output/projects/create_stac_catalog/02_create_stac_catalog_files/02_create_stac_catalog_47_0.png)
    

