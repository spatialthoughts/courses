### Overview

[`XArray`](https://docs.xarray.dev/en/stable/) has emerged as one of the key Python libraries to work with gridded raster datasets. It can natively handle time-series data making it ideal for working with Remote Sensing datasets. It builds on NumPy/Pandas for fast arrays/indexing and is orders of magnitude faster than other Python libraries like `rasterio`. It has a growing ecosystem of extensions `rioxarray`, `xarray-spatial`, `XEE` and more allowing it to be used for geospatial analysis. XArray offers the flexibility to seamlessly work with local datasets along with cloud-hosted datasets in a variety of optimized data formats.

In this section, we will learn about XArray basics and learn how to work with a time-series of Sentinel-2 satellite imagery to create and visualize a median composite image.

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

print(f'Environment: {environment}')
```

If we are on Google Colab, install the required packages. Local runtimes are expected to have the packages already installed.


```python
%%capture
if environment in ['colab', 'colab_enterprise']:
      !pip install pystac-client odc-stac rioxarray dask['distributed'] botocore
```

Import all required libraries. Make sure to import everything at the beginning as certain Xarray extensions are activated on import and registers certain accesors, like `.rio` and `.odc` for Xarray objects.


```python
import matplotlib.pyplot as plt
import os
import pystac_client
import rioxarray as rxr
import xarray as xr
from odc.stac import configure_s3_access, stac_load
```

### Get Satellite Imagery

We define a location and time of interest to get some satellite imagery.


```python
latitude = 27.163
longitude = 82.608
year = 2023
```

Let's use Element84 search endpoint to look for items from the sentinel-2-l2a collection on AWS.


```python
catalog = pystac_client.Client.open(
    'https://earth-search.aws.element84.com/v1')

# Configure settings for reading from Earth Search STAC
configure_s3_access(
    aws_unsigned=True,
)

# Define a small bounding box around the chosen point
km2deg = 1.0 / 111
x, y = (longitude, latitude)
r = 1 * km2deg  # radius in degrees
bbox = (x - r, y - r, x + r, y + r)

search = catalog.search(
    collections=['sentinel-2-c1-l2a'],
    bbox=bbox,
    datetime=f'{year}',
    query={'eo:cloud_cover': {'lt': 30}},
)
items = search.item_collection()
```

Load the matching images as a XArray Dataset.


```python
ds = stac_load(
    items,
    bands=['red', 'green', 'blue', 'nir'],
    resolution=10,
    crs='utm',
    bbox=bbox,
    chunks={},  # <-- use Dask
    groupby='solar_day',
)
```


```python
%%time
ds = ds.compute()
```

### XArray Terminology

We now have a `xarray.Dataset` object. Let's understand what is contained in a Dataset.

* *Variables*: This is similar to a band in a raster dataset. Each variable contains an array of values.
* *Dimensions*: This is similar to number of array axes.
* *Coordinates*: These are the labels for values in each dimension.
* *Attributes*: This is the metadata associated with the dataset.

<img src='https://courses.spatialthoughts.com/images/common/xarray_terminology.png' width=800/>

Let's see our `Dataset` and see what variables, coordinates and dimensions it contains.


```python
ds
```

A Dataset consists of one or more `xarray.DataArray` object. This is the main object that consists of a single variable with dimension names, coordinates and attributes. You can access each variable using `dataset[variable_name]` or `dataset.varaible_name` syntax.


```python
da = ds['red']
da
```

### Selecting Data

XArray provides a very powerful way to select subsets of data, using similar framework as Pandas. Similar to Panda's `loc` and `iloc` methods, XArray provides `sel` and `isel` methods. Since DataArray dimensions have names, these methods allow you to specify which dimension to query.

Let's select the image for the last time step. Since we know the index (-1) of the data we can use `isel` method.


```python
da.isel(time=-1)
```

You can call `.values` on a DataArray to get an array of the values.


```python
da.isel(time=-1).values
```

You can query for a values at using multiple dimensions.


```python
da.isel(time=-1, x=-1, y=-1).values
```

You can use `.item()` on any output to get the standard Python scalar object.


```python
da.isel(time=-1, x=-1, y=-1).values.item()
```

We can also specify a value to query using the `sel()` method.

Let's see what are the values of `time` variable.


```python
dates = da.time.values
dates
```

We can query using the value of a coordinate using the `sel()` method.


```python
da.sel(time='2023-11-16T05:11:11.658000000')
```

The `sel()` method also support nearest neighbor lookups. This is useful when you do not know the exact label of the dimension, but want to find the closest one.

> Tip: You can use `interp()` instead of `sel()` to interpolate the value instead of closest lookup.


```python
da.sel(time='2023-01-01', method='nearest')
```

We can query using partial data strings for broad matches as well.


```python
da.sel(time='2023-01')
```

The `sel()` method also allows specifying range of values using Python's built-in `slice()` function. The code below will select all observations during January 2023.


```python
da.sel(time=slice('2023-01-01', '2023-01-31'))
```

### Aggregating Data

A very-powerful feature of XArray is the ability to easily aggregate data across dimensions - making it ideal for many remote sensing analysis. Let's create a median composite from all the individual images.

We apply the `.median()` aggregation across the `time` dimension.


```python
median = ds.median(dim='time')
median
```

### Visualizing Data

XArray provides a `plot.imshow()` method based on Matplotlib to plot DataArrays.

Reference : [xarray.plot.imshow ](https://docs.xarray.dev/en/stable/generated/xarray.plot.imshow.html)

To visualize our Dataset, we first convert it to a DataArray using the `to_dataarray()` method. All the variables will be converted to a new dimension. Since our variables are image bands, we give the name of the new dimesion as `band`.


```python
median_da = median.to_dataarray('band')
median_da
```

The easy way to visualize the data without the outliers is to pass the parameter `robust=True`. This will use the 2nd and 98th percentiles of the data to compute the color limits. We also specify the `set_aspect('equal')` to ensure the original aspect ratio is maintained and the image is not stretched.


```python
fig, ax = plt.subplots(1, 1)
fig.set_size_inches(5,5)
median_da.sel(band=['red', 'green', 'blue']).plot.imshow(
    ax=ax,
    robust=True)
ax.set_title('RGB Visualization')
ax.set_axis_off()
ax.set_aspect('equal')
plt.show()
```


    
![](python-remote-sensing-output/module_01/01_xarray_basics_files/01_xarray_basics_50_0.png)
    


### Exercise

Display the median composite for the month of May.

The snippet below takes our time-series and aggregate it to a monthly median composites `groupby()` method.


```python
monthly = ds.groupby('time.month').median(dim='time')
monthly
```

You now have a new dimension named `month`. Start your exercise by first converting the Dataset to a DataArray. Then extract the data for the chosen month using `sel()` method and plot it.
