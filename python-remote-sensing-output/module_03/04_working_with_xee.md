### Overview

Google Earth Engine (GEE) is a cloud-based platform that has a large public data catalog and computing infrastructure. The [XEE](https://github.com/google/Xee) extension makes it possible to obtain pre-processed data cube directly from GEE as a XArray Dataset. In this section, we will learn how to process the GEE data using XArray and Dask on local compute infrastructure using the time-series processing capabilities of XArray.


*Note: You must have a Google Earth Engine account to complete this section. If you do not have one, [follow our guide](https://courses.spatialthoughts.com/gee-sign-up.html) to sign up.*

### Setup

Determine our runtime environment.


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
  !pip install xee rioxarray dask['distributed'] xvec exactextract
```

Import all required libraries.


```python
import datetime
import ee
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import os
import pandas as pd
import pyproj
import rioxarray as rxr
import xarray as xr
from xee import helpers
import xvec
import exactextract

```

### Initialize EE and Dask Cluster

Initialize EE with the [High-Volume EndPoint](https://developers.google.com/earth-engine/guides/processing_environments#high-volume_endpoint) which is recommended to be used with XEE for workflows that do not use a lot of server side processing and are primarily for extracting data from stored collections. Replace the value of the `cloud_project` variable with your own project id that is linked with GEE.



```python
cloud_project = 'spatialthoughts' # replace with your project id

try:
    ee.Initialize(
        project=cloud_project,
        opt_url='https://earthengine-highvolume.googleapis.com')
except:
    ee.Authenticate()
    ee.Initialize(
        project=cloud_project,
        opt_url='https://earthengine-highvolume.googleapis.com')
```

Setup a local Dask cluster.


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

Each of our Dask workers need Earth Engine authentication. Initialize Dask workers using `ee.Initialize()`.


```python
from dask.distributed import WorkerPlugin

class EEPlugin(WorkerPlugin):
    def __init__(self):
        pass
    def setup(self, worker):
        self.worker = worker
        try:
            ee.Initialize(
                project=cloud_project,
                opt_url='https://earthengine-highvolume.googleapis.com')
        except:
            ee.Authenticate()
            ee.Initialize(
                project=cloud_project,
                opt_url='https://earthengine-highvolume.googleapis.com')

ee_plugin = EEPlugin()
client.register_plugin(ee_plugin)

```

### Load Area of Interest


Read the file containing the city boundary.


```python
aoi_filepath = os.path.join(data_folder, 'aoi.geojson')

if not os.path.exists(aoi_filepath):
    print(f'AOI file not found at {aoi_filepath}. Using default AOI.')
    aoi_filepath = ('https://storage.googleapis.com/spatialthoughts-public-data'
                    '/python-remote-sensing/aoi.geojson')
```

Read the GeoJSON.


```python
aoi_gdf = gpd.read_file(aoi_filepath)
```

Extract the geometry.


```python
geometry = aoi_gdf.geometry.union_all()
geometry
```

### Load Data from GEE

We will load the [VIIRS Stray Light Corrected Nighttime Day/Night Band Composites Version 1](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMSLCFG) dataset.

Configure the time period and variables. Note that this dataset is available from 2014-current.


```python
start_year = 2014
end_year = 2025
```

Define the ImageCollection and apply filters using the Earth Engine Python API syntax.


```python
start_date = ee.Date.fromYMD(start_year, 1, 1)
end_date = ee.Date.fromYMD(end_year + 1, 1, 1)

ntlCol = ee.ImageCollection('NOAA/VIIRS/DNB/MONTHLY_V1/VCMSLCFG')

filtered = ntlCol \
  .filter(ee.Filter.date(start_date, end_date))
```

We now read the filtered collecting using XEE. XEE requires explicit grid parameters. We extract these using the helper function [`extract_grid_params`](hhttps://xee.readthedocs.io/en/latest/_autosummary/xee.extract_grid_params.html#xee.extract_grid_params).


```python
grid_params = helpers.extract_grid_params(filtered)
grid_params
```

Open the ImageCollection as an XArray Dataset.


```python
ds = xr.open_dataset(
    filtered,
    engine='ee',
    **grid_params,
    chunks={'x': 1024, 'y': 1024} # Enable dask
)
ds
```

Select the variable. The `avg_rad` band contains the average DNB radiance values. Many XArray functions require all the dimensions to be sorted in ascending order. Make sure y and x are sorted.


```python
da = ds['avg_rad']
da = da.sortby(['y', 'x'])
da
```

This is a monthly-cadence dataset. Let's aggregate it to be an annual average.


```python
da_annual = da.groupby('time.year').mean(dim='time')
da_annual
```

Clip the raster to the bounds of the zones.




```python
bounds = aoi_gdf.total_bounds  # (minx, miny, maxx, maxy)
da_clipped = da_annual.rio.clip_box(*bounds)
da_clipped
```

We now call `.compute()` to load the data. Each worker in the Dask cluster will fetch the required pixels from Google Earth Engine in parallel and construct the output array.


```python
%%time
da_clipped = da_clipped.compute()
```

### Visualizing the Data


```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(3, 4)
fig.set_size_inches(10,5)
fig.suptitle('Average Annual Nighttime Lights (NTL)', fontsize=16)

# clip to the aoi geometry
da_clipped = da_clipped.rio.clip(aoi_gdf.geometry)

for i, ax in enumerate(axes.flat):
    # Check if we have enough time slices to plot
    if i < da_clipped.sizes['year']:
        time_slice = da_clipped.isel(year=i)
        # Using imshow to visualize the 2D data for each timestep
        # Pass the numpy array values to imshow
        im = ax.imshow(time_slice.values,
                       vmin=0, vmax=100, cmap='viridis', origin='lower')
        ax.set_title(f'Time: {time_slice.year.item()}')
        ax.set_axis_off()
        ax.set_aspect('equal')
    else:
        # Hide any unused subplots
        fig.delaxes(ax)

plt.tight_layout()

cbar_kwargs = {
    'orientation':'horizontal',
    'fraction': 0.03,
    'pad': 0.05,
    'extend':'neither',
}
plt.colorbar(im, ax=axes.ravel().tolist(), **cbar_kwargs)
plt.show()
```


    
![](python-remote-sensing-output/module_03/04_working_with_xee_files/04_working_with_xee_42_0.png)
    


### Compute Aggregated Time-Series

We will now use the [`xvec.zonal_stats()`](https://xvec.readthedocs.io/en/stable/zonal_stats.html) method to aggregates raster pixel values within each polygon.



```python
aggregated = da_clipped.xvec.zonal_stats(
    aoi_gdf.geometry,
    x_coords='x',
    y_coords='y',
    stats=['mean'],
    method='exactextract'
)
```

The input DataArray has a `time` dimension which will be kept intact and we will get a time-series of spatially aggregated values.


```python
aggregated
```

At this point we only have the geometries from the original vector data. It will be useful to add some attribues from the original GeoDataFrame. As we have am XArray vector data cube, this is done by adding it as a coordinate variable. The cell below adds the `NAME` attribute with the county name.


```python
aggregated['name'] = ('geometry', aoi_gdf['primary_name'].values)
aggregated = aggregated.assign_coords({'name': aggregated['name']})
aggregated
```

Convert the XArray Dataset back to a GeoDataFrame for tabular manipulation and export.


```python
aggregated_gdf = aggregated.xvec.to_geodataframe(name='ntl_mean', geometry='geometry')
aggregated_gdf
```

 Reset the index to convert the multi-index into columns, and select and rename columns to prepare the output.



```python
output_gdf = aggregated_gdf.reset_index()
output_gdf = output_gdf[['name', 'year', 'ntl_mean', 'geometry']]
output_gdf
```


```python
import matplotlib.pyplot as plt

# Create the plot
plt.figure(figsize=(8, 4))
plt.plot(output_gdf['year'], output_gdf['ntl_mean'], marker='o')

# Add labels and title
plt.xlabel('Year')
plt.ylabel('Average Nighttime Lights (nanoWatts/sr/cm$^2$)')
plt.title('Aggregated Nighttime Lights (NTL)')

# Set y-axis to start from 0
plt.ylim(ymin=0, ymax=60)

# Improve date formatting on x-axis
plt.xticks(rotation=45)
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()
```


    
![](python-remote-sensing-output/module_03/04_working_with_xee_files/04_working_with_xee_54_0.png)
    


### Exercise

The [GEE Community Catalog](https://gee-community-catalog.org/) is a large collection of community curated datasets hosted on Earth Engine. The XEE extension works equally well on these datasets.

Access the [Global Annual Simulated NPP-VIIRS Nighttime Light Dataset (1992-2023)](https://gee-community-catalog.org/projects/srunet_npp_viirs_ntl/) dataset and plot a time-series of average nighttime lights for your region of interest. Below is a starter code that opens the collection using XEE.


```python
ntlCol = ee.ImageCollection('projects/sat-io/open-datasets/srunet-npp-viirs-ntl')

grid_params = helpers.extract_grid_params(ntlCol)

ds = xr.open_dataset(
    ntlCol,
    engine='ee',
    **grid_params,
    chunks={'x': 1024, 'y': 1024} # Enable dask
)
ds
```

This dataset spans the years 1992 to 2023, but the `time` coordinates are integers from 0 to 31. Let's fix this to add the actual year.


```python
start_year = 1992
end_year = 2023

# Create a new time coordinate representing the years
years = pd.to_datetime([
    f'{year}-01-01' for year in range(start_year, end_year + 1)
])

# Assign the new time coordinate to the dataset
ds['time'] = years

ds
```


```python
# Add the code to process and visualize the new dataset as needed.
```
