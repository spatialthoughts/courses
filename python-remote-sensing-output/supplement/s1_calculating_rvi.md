### Overview

Optical satellite images, such as Sentinel-2, cannot see through clouds. In regions with a long cloudy season - such as the monsoon in South Asia - we can go for months without a single clear image. Synthetic Aperture Radar (SAR) sensors, such as Sentinel-1, send their own microwave signal that passes through clouds and collect images in all weather conditions.

In this notebook, we will compute the *Radar Vegetation Index* (RVI) from Sentinel-1 images and compare it with NDVI from Sentinel-2 images. We first compare the two indices on a cloud-free date, and then extract a time-series of both indices at a farm location for a full year to see how radar fills the gaps in the cloudy months.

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
    drive_data_folder = 'python-remote-sensing'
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
        dask['distributed'] jupyter-server-proxy
```

Import all required libraries. Make sure to import everything at the beginning as certain Xarray extensions are activated on import and registers certain accesors, like `.rio` and `.odc` for Xarray objects.


```python
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import planetary_computer as pc
import pyproj
import pystac_client
import rioxarray  # noqa: F401 - registers the .rio accessor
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

### Define the Location

We define a location and year of interest. This is a farm in northern India, where the monsoon brings persistent clouds from June to September.


```python
latitude = 27.163
longitude = 82.608
year = 2023
```

Define a small bounding box around the chosen point. We will load only the pixels within this box.


```python
km2deg = 1.0 / 111
r = 3 * km2deg  # radius in degrees
bbox = (longitude - r, latitude - r, longitude + r, latitude + r)
```

We will get both the Sentinel-2 and Sentinel-1 images from the [Planetary Computer STAC API](https://planetarycomputer.microsoft.com/docs/quickstarts/reading-stac/). Data on Planetary Computer is free to access, but the asset URLs must be signed with a short-lived token. We do this when loading the data by passing [`planetary_computer.sign`](https://planetarycomputer.microsoft.com/docs/concepts/sas/) to the `patch_url` parameter.


```python
catalog = pystac_client.Client.open(
    'https://planetarycomputer.microsoft.com/api/stac/v1')
```

### Calculate NDVI from Sentinel-2

Search for Sentinel-2 Level-2A scenes over our region with less than 30% cloud cover.


```python
s2_search = catalog.search(
    collections=['sentinel-2-l2a'],
    bbox=bbox,
    datetime=f'{year}',
    query={'eo:cloud_cover': {'lt': 30}},
)
s2_items = s2_search.item_collection()
len(s2_items)
```

Load the matching scenes as a lazy XArray Dataset. We only need the red and NIR bands to calculate NDVI and the Scene Classification Layer (SCL) for cloud masking.


```python
ds_s2 = load(
    s2_items,
    bands=['red', 'nir', 'SCL'],
    bbox=bbox,
    resolution=10,
    crs='utm',
    chunks={'x': 1024, 'y': 1024},  # Explicitly define chunk sizes
    groupby='solar_day',
    patch_url=pc.sign,
)
ds_s2
```

Mask the NoData values, apply the scale and offset to the spectral bands and mask the clouds and cloud shadows using the SCL band.


```python
# Mask nodata values
ds_s2 = ds_s2.where(ds_s2 != 0)

# Apply scale/offset
scale = 0.0001
offset = -0.1
red = ds_s2['red'] * scale + offset
nir = ds_s2['nir'] * scale + offset

# Mask cloud shadows, medium and high probability clouds and cirrus
cloud_mask = ds_s2['SCL'].isin([3, 8, 9, 10])
red = red.where(~cloud_mask)
nir = nir.where(~cloud_mask)
```

Calculate NDVI.


```python
ndvi = (nir - red)/(nir + red)
ndvi = ndvi.where(np.isfinite(ndvi))  # guard against divide-by-zero producing inf
ndvi = ndvi.clip(-1, 1)               # enforce the valid NDVI range
```

### Find a Cloud-Free Scene

The `eo:cloud_cover` property is the cloud cover of the full Sentinel-2 tile, which is much larger than our region. To find a scene that is cloud-free over our region, we compute the fraction of valid (not cloud-masked) NDVI pixels for each date.


```python
%%time
valid_fraction = ndvi.notnull().mean(dim=['x', 'y']).compute()
```

Select the date with the highest fraction of valid pixels using [`idxmax()`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.idxmax.html).


```python
s2_date = valid_fraction.idxmax('time').values
print('Cloud-free date:', np.datetime_as_string(s2_date, unit='D'))
print('Valid pixels:', valid_fraction.sel(time=s2_date).values)
```

Load the NDVI for this date into memory.


```python
ndvi_scene = ndvi.sel(time=s2_date).compute()
```

### Calculate RVI from Sentinel-1

Sentinel-1 images have 2 bands: VV (vertical transmit and vertical receive) and VH (vertical transmit and horizontal receive). Vegetation canopies scatter the radar signal in many directions (*volume scattering*), which increases the VH backscatter relative to VV. The *Radar Vegetation Index* (RVI) for dual-polarized Sentinel-1 data uses this property ([Nasirzadehdizaji et al., 2019](https://www.mdpi.com/2076-3417/9/4/655)):

RVI = 4 * VH / (VV + VH)

Low RVI values indicate water, bare soil and urban areas, while high values indicate dense vegetation. Unlike NDVI, the RVI values are not limited to the range 0-1 and can be higher than 1.

Search for scenes from the [Sentinel-1 Radiometrically Terrain Corrected (RTC)](https://planetarycomputer.microsoft.com/dataset/sentinel-1-rtc) collection.


```python
s1_search = catalog.search(
    collections=['sentinel-1-rtc'],
    bbox=bbox,
    datetime=f'{year}',
    query={
        'sar:instrument_mode': {'eq': 'IW'},
        'sar:polarizations': {'eq': ['VV', 'VH']},
        'sat:orbit_state': {'eq': 'descending'},
    },
)
s1_items = s1_search.item_collection()
len(s1_items)
```

Load the matching scenes as a lazy XArray Dataset.


```python
ds_s1 = load(
    s1_items,
    bands=['vv', 'vh'],
    bbox=bbox,
    resolution=10,
    crs='utm',
    chunks={'x': 1024, 'y': 1024},  # Explicitly define chunk sizes
    groupby='solar_day',
    patch_url=pc.sign,
)
ds_s1
```

The Sentinel-1 RTC scenes come with a NoData value of -32768. We set the correct NoData value before further processing.


```python
ds_s1 = ds_s1.where(ds_s1 != -32768)
```

Apply a Lee speckle filter to reduce the grainy noise in the radar images.


```python
def lee_filter(da, size=7, enl=4.4):
    """Lee speckle filter for SAR images in linear power units."""
    window = da.rolling(x=size, y=size, center=True, min_periods=1)
    mean = window.mean()
    variance = window.var(ddof=1)
    cu2 = 1 / enl
    ci2 = variance / mean**2
    weight = (1 - cu2 / ci2).clip(0, 1)
    return weight * da + (1 - weight) * mean

ds_s1_filtered = lee_filter(ds_s1, size=7)
```

Calculate RVI. The index must be computed on backscatter values in linear power units, not in decibels. The Sentinel-1 RTC values are already in linear power units.


```python
vv = ds_s1_filtered['vv']
vh = ds_s1_filtered['vh']

rvi = 4 * vh / (vv + vh)
```

### Compare NDVI and RVI

Sentinel-1 and Sentinel-2 images are not collected on the same days. Select the Sentinel-1 image closest to our cloud-free Sentinel-2 date.


```python
rvi_scene = rvi.sel(time=s2_date, method='nearest').compute()
print('Sentinel-2 date:', np.datetime_as_string(s2_date, unit='D'))
print('Sentinel-1 date:', np.datetime_as_string(rvi_scene.time.values, unit='D'))
```

Plot both indices side-by-side. As RVI has a different range of values, we use a different color scale for it. Even after speckle filtering, the RVI image is noisier than NDVI, but it shows the same broad pattern of vegetated and bare fields.


```python
fig, axes = plt.subplots(1, 2)
fig.set_size_inches(14, 6)

ndvi_scene.plot.imshow(
    ax=axes[0], cmap='Greens', vmin=0, vmax=1,
    cbar_kwargs={'label': 'NDVI', 'shrink': 0.8})
axes[0].set_title('Sentinel-2 NDVI')

rvi_scene.plot.imshow(
    ax=axes[1], cmap='Greens', vmin=0, vmax=1.5,
    cbar_kwargs={'label': 'RVI', 'shrink': 0.8})
axes[1].set_title('Sentinel-1 RVI')

for ax in axes:
    ax.set_axis_off()
    ax.set_aspect('equal')

plt.show()
```


    
![](python-remote-sensing-output/supplement/s1_calculating_rvi_files/s1_calculating_rvi_45_0.png)
    


### Extract Time-Series

We now extract the NDVI and RVI values at our location for the full year. Our location coordinates are in EPSG:4326 Lat/Lon. Convert them to the CRS of the datasets so we can query them. Both datasets were loaded in the same UTM zone.


```python
crs = ds_s2.rio.crs
transformer = pyproj.Transformer.from_crs('EPSG:4326', crs, always_xy=True)
x, y = transformer.transform(longitude, latitude)
x, y
```

Radar values at a single pixel are noisy, even after speckle filtering. So instead of a single pixel, we take the average value within a 100m x 100m area around our location for both indices.


```python
%%time
buffer = 50  # meters
area = dict(x=slice(x - buffer, x + buffer), y=slice(y + buffer, y - buffer))

ndvi_time_series = ndvi.sel(**area).mean(dim=['x', 'y']).compute()
rvi_time_series = rvi.sel(**area).mean(dim=['x', 'y']).compute()
```

Plot both time-series one below the other. Both indices show the same crop cycle: a winter crop that is harvested in March-April, bare fields until the monsoon, and a monsoon crop that grows from July to October. Notice the gap in NDVI during the monsoon months, when almost every Sentinel-2 image was either filtered out or cloud-masked. Sentinel-1 continued to collect an image every 12 days, and the RVI captures the growth of the monsoon crop through this period.


```python
fig, axes = plt.subplots(2, 1, sharex=True)
fig.set_size_inches(15, 8)

ndvi_time_series.plot.line(
    ax=axes[0], x='time',
    marker='o', color='#238b45',
    linestyle='-', linewidth=1, markersize=4)
axes[0].set_title('Sentinel-2 NDVI')
axes[0].set_ylabel('NDVI')
axes[0].set_ylim(bottom=0)
axes[0].set_xlabel('')

rvi_time_series.plot.line(
    ax=axes[1], x='time',
    marker='^', color='#2171b5',
    linestyle='-', linewidth=1, markersize=4)
axes[1].set_title('Sentinel-1 RVI')
axes[1].set_ylabel('RVI')
axes[1].set_ylim(bottom=0)

# Format the x-axis to display dates as YYYY-MM
axes[1].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
axes[1].xaxis.set_major_locator(mdates.MonthLocator(interval=1))

plt.show()
```


    
![](python-remote-sensing-output/supplement/s1_calculating_rvi_files/s1_calculating_rvi_51_0.png)
    


Close the Dask client. This prevents multiple clients being instantiated when running different notebooks on the same machine. This is not required on Colab but a good practice when you are running it on a local machine. Uncomment and run to shut down the Dask cluster.


```python
#client.shutdown()
```
