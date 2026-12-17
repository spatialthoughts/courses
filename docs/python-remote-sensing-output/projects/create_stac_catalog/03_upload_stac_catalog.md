### Overview

A static STAC catalog is just a set of JSON files sitting next to the data, so it can be hosted on any cloud storage bucket. Once uploaded, anyone can search and load the data with STAC-aware tools, without downloading the whole dataset.

### Overview of the Task

In the previous notebook, we created a self-contained STAC catalog on our local machine. We will now upload the catalog and its COGs to a Google Cloud Storage (GCS) bucket. We then test the uploaded catalog by reading it from its public URL and loading data into XArray.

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
import matplotlib.pyplot as plt
import os
import pystac
from dask.distributed import Client
from google.cloud import storage
from matplotlib.colors import ListedColormap
from odc import stac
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

### Read the Local Catalog

Open the catalog we created in the previous notebook with [`pystac.Catalog.from_file()`](https://pystac.readthedocs.io/en/stable/api/catalog.html#pystac.Catalog.from_file).


```python
catalog_path = os.path.abspath(os.path.join(output_folder, 'catalog.json'))
catalog = pystac.Catalog.from_file(catalog_path)
catalog.describe()
```

### Create a Cloud Storage Bucket

To host the catalog, you need a Google Cloud Storage (GCS) bucket where you have write access. Follow the [Create a Bucket](https://courses.spatialthoughts.com/google-cloud-storage.html#create-a-bucket) section of our Google Cloud Storage guide to create one. Since we want anyone to be able to read the catalog, uncheck the *Enforce public access prevention on this bucket* option when creating the bucket. Then [make the bucket publicly readable](https://docs.cloud.google.com/storage/docs/access-control/making-data-public#buckets) by granting the *Storage Object Viewer* role to `allUsers`.

Next, follow the [Setup a CORS configuration](https://courses.spatialthoughts.com/google-cloud-storage.html#setup-a-cors-configuration) section of the guide. Python clients such as pystac and odc-stac do not need CORS, but browser-based tools such as [STAC Browser](https://radiantearth.github.io/stac-browser/) are blocked from reading the catalog without it.

### Upload the Catalog to Google Cloud Storage

We now upload the catalog to the bucket so that it is accessible by anyone. Because the catalog is self-contained, we only need to copy the files keeping the same folder structure. Replace the values below with your own project id, bucket name and the folder within the bucket where the catalog should be saved.


```python
# Specify your project ID and Bucket name
project_id = 'python-363014'
bucket_name = 'spatialthoughts-public-data'
sub_folder = 'python-remote-sensing/stac-catalog'
```

If you are running this notebook in Colab, authenticate with your Google account. Colab Enterprise runtimes are already authenticated, so no extra step is needed. On a local machine, install the [gcloud CLI](https://cloud.google.com/sdk/docs/install) and run `gcloud auth application-default login` once in a terminal to set up your [Application Default Credentials](https://cloud.google.com/docs/authentication/provide-credentials-adc).


```python
if environment == 'colab':
    from google.colab import auth
    auth.authenticate_user()

storage_client = storage.Client(project=project_id)
bucket = storage_client.get_bucket(bucket_name)

print(f'Google Cloud Storage client initialized for project: {project_id}')
print(f'Bucket {bucket_name} selected.')
```

Collect the files to upload by walking the catalog: the root catalog, each collection and its assets, each item and its assets. This makes sure we upload only the files that are part of the catalog.


```python
catalog_files = [catalog.get_self_href()]
for collection in catalog.get_collections():
    catalog_files.append(collection.get_self_href())
    for asset in collection.assets.values():
        catalog_files.append(asset.get_absolute_href())
    for item in collection.get_items():
        catalog_files.append(item.get_self_href())
        for asset in item.assets.values():
            catalog_files.append(asset.get_absolute_href())
print(f'{len(catalog_files)} files to upload')
```

Upload each file to the same relative path within the bucket. The COGs that already exist in the bucket are skipped. The JSON files and thumbnails are always uploaded so the bucket has the latest version of the catalog.


```python
%%time
catalog_root = os.path.dirname(catalog.get_self_href())

for local_path in catalog_files:
    relative_path = os.path.relpath(local_path, catalog_root)
    gcs_blob_path = f'{sub_folder}/{relative_path}'
    blob = bucket.blob(gcs_blob_path)

    if local_path.endswith('.tif') and blob.exists():
        print(f'{gcs_blob_path} already exists in GCS. Skipping.')
        continue

    blob.upload_from_filename(local_path)
    print(f'Uploaded gs://{bucket_name}/{gcs_blob_path}')
```

### Test the Remote Catalog

The catalog is now available at a public URL. Anyone can open it with pystac or any other STAC client.


```python
catalog_url = f'https://storage.googleapis.com/{bucket_name}/{sub_folder}/catalog.json'
remote_catalog = pystac.Catalog.from_file(catalog_url)
remote_catalog.describe()
```

You can also explore the catalog in a web browser with [STAC Browser](https://github.com/radiantearth/stac-browser). Open the link below to browse the collections and items, see their thumbnails and view the COGs on a map.


```python
browser_prefix = 'https://browser.moregeo.it/external/'
browser_url = browser_prefix + catalog_url.removeprefix('https://')
print(browser_url)
```

The relative links in the catalog now resolve to URLs in the bucket. Get an item from the surface water collection and check the location of its asset.


```python
remote_collection = remote_catalog.get_child('jrc-gsw-monthly-history-2024')
remote_item = remote_collection.get_item('jrc_gsw_monthly_history_2024_06')
print(remote_item.assets['water'].get_absolute_href())
```

Load the item with [`odc.stac.load()`](https://odc-stac.readthedocs.io/en/latest/_api/odc.stac.load.html), reprojected to the local UTM zone at the native 30m resolution. The pixels are streamed directly from the bucket.


```python
remote_ds = stac.load(
    [remote_item],
    bands=['water'],
    crs='utm',
    resolution=30,
    chunks={'x': 1024, 'y': 1024},
)
remote_ds
```

Mask the nodata pixels and plot the water map for the month.


```python
water_da = remote_ds['water'].isel(time=0)
water_da = water_da.where(water_da != water_da.nodata).compute()

water_cmap = ListedColormap(['#cccccc', '#f5f0e1', '#0000ff'])

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7, 6)
water_da.plot.imshow(
    ax=ax, cmap=water_cmap, vmin=-0.5, vmax=2.5, add_colorbar=False)
ax.set_title('Water Detected in June 2024 (gray: no observations, beige: not water, blue: water)',
             fontsize=9)
ax.set_axis_off()
ax.set_aspect('equal')
plt.show()
```


    
![](python-remote-sensing-output/projects/create_stac_catalog/03_upload_stac_catalog_files/03_upload_stac_catalog_31_0.png)
    

