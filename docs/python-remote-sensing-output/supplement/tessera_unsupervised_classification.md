### Overview

[TESSERA](https://github.com/ucam-eo/geotessera) is an open foundation model for Earth observation that learns such embeddings from satellite yearly time-series of Sentinel-1 and Sentinel-2 satellite imagery. The resulting embeddings are produced at 10m resolution have 128-dimensions. They represent the pixel's full annual history and can be directly used for downstream tasks. Here we use the precomputed embeddings as input features for unsupervised classification task.

The embeddings are available as a cloud-native [Zarr](https://zarr.dev/) store hosted by [dClimate](https://github.com/dClimate/tessera-embeddings). We stream only the pixels covering our region of interest and process them lazily in chunks using XArray and Dask, without downloading entire tiles.

Instead of using all the 128-bands, we first use Uniform Manifold Approximation and Projection (UMAP) to reduce the dimensions to 3. We train a [Parametric UMAP](https://umap-learn.readthedocs.io/en/latest/transform_landmarked_pumap.html) model on a subset of the input pixels and apply it on the entire dataset. Once we have the representation of the original embeddings in a 3-dimensional space, we apply a clustering model and apply the [WaterDetect algorithm](https://courses.spatialthoughts.com/python-remote-sensing.html#unsupervised-classification) to automatically detect the water cluster.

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
    !pip install rioxarray dask['distributed'] scikit-learn \
      icechunk numcodecs[pcodec] umap-learn tensorflow
```

Import all required libraries. Make sure to import everything at the beginning as certain Xarray extensions are activated on import and registers certain accesors, like `.rio` and `.odc` for Xarray objects.


```python
import geopandas as gpd
import icechunk
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import os
import rasterio
import rioxarray as rxr
import xarray as xr
from odc.geo.geobox import GeoBox
from odc.geo.xr import xr_reproject
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from umap.parametric_umap import ParametricUMAP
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

### Load Multiband Composite

Load the multiband composite saved by the previous notebook in this section `01_preparing_composites.ipynb`. The composite contains 13 bands: 6 raw spectral bands (red, green, blue, nir, swir16, swir22), 5 precomputed indices (ndvi, ndbi, bsi, mndwi, ndwi), 2 bands derived from a DEM (elevation, slope) and 2 bands of X and Y coordinates.


```python
multiband_composite_path = os.path.join(data_folder, 'multiband_composite.tif')
if not os.path.exists(multiband_composite_path):
    print(f'Composite file not found at {multiband_composite_path}.',
          'Using default composite.')
    multiband_composite_path = (
        'https://storage.googleapis.com/spatialthoughts-public-data'
        '/python-remote-sensing/multiband_composite.tif')

band_names = ['red', 'green', 'blue', 'nir', 'swir16', 'swir22',
              'ndvi', 'ndbi', 'bsi', 'mndwi', 'ndwi', 'elevation', 'slope',
              'x_coord', 'y_coord']
composite_da = rxr.open_rasterio(
    multiband_composite_path,
    masked=True,
    chunks={'x': 1024, 'y': 1024},
)
composite_da = composite_da.assign_coords(band=band_names)
composite = composite_da.to_dataset('band')
composite
```

### Load Area of Interest

Read the file containing the city boundary.


```python
aoi_filepath = os.path.join(data_folder, 'aoi.geojson')

if not os.path.exists(aoi_filepath):
    print(f'AOI file not found at {aoi_filepath}. Using default AOI.')
    aoi_filepath = ('https://storage.googleapis.com/spatialthoughts-public-data'
                    '/python-remote-sensing/aoi.geojson')

aoi_gdf = gpd.read_file(aoi_filepath)
geometry = aoi_gdf.geometry.union_all()
geometry
```

### Load TESSERA Embeddings

The global TESSERA embeddings are stored in an [Icechunk](https://icechunk.io/) repository - a transactional storage engine for Zarr. The repository contains one Zarr group per UTM zone (e.g. `43N` or `17S`), with all years of embeddings for that zone in its native UTM projection.

Our AOI may span more than one UTM zone. We find all the zones that cover the AOI from its bounding box. UTM zones are 6 degrees wide and are numbered from 1 starting at 180°W, so the zone number for a longitude is `(longitude + 180) // 6 + 1`. Zones north of the equator end in `N` and zones south of it end in `S`.


```python
minlon, minlat, maxlon, maxlat = aoi_gdf.total_bounds

first_zone = int((minlon + 180) // 6) + 1
last_zone = int((maxlon + 180) // 6) + 1

zones = []
for zone_number in range(first_zone, last_zone + 1):
    if maxlat >= 0:
        zones.append(f'{zone_number:02d}N')
    if minlat < 0:
        zones.append(f'{zone_number:02d}S')
print(f'UTM zones covering the AOI: {zones}')
```

Open the Icechunk repository from the public S3 bucket with anonymous access using [`Repository.open()`](https://icechunk.io/en/latest/reference/#icechunk.Repository.open) and start a [`readonly_session()`](https://icechunk.io/en/latest/reference/#icechunk.Repository.readonly_session) on the `main` branch.


```python
storage = icechunk.s3_storage(
    bucket='tessera-embeddings',
    prefix='v1.1/dclimate.icechunk',
    region='us-west-2',
    anonymous=True,
)
repo = icechunk.Repository.open(storage)
session = repo.readonly_session(branch='main')
```

We now load the embeddings for each zone. For every zone we:

1. Open its group with [`xarray.open_zarr()`](https://docs.xarray.dev/en/stable/generated/xarray.open_zarr.html). A zone covers a very large area and is stored in millions of chunks. We set `chunks=None` so XArray opens the data lazily *without* creating a Dask array for the entire zone. No embedding values are read at this stage.
2. Select the embeddings for our region and year with [`.sel()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.sel.html). The data is in the zone's UTM CRS (stored in the `crs` attribute), so we reproject the AOI to it and select its bounding box using the `northing` and `easting` coordinates. Northing values decrease from top to bottom, so that slice goes from `maxy` to `miny`. We rename the dimensions to `y` and `x` and set the CRS with `rio.write_crs()` so the result works with `rioxarray`.
3. Convert the subset to Dask arrays with explicit chunk sizes using [`.chunk()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.chunk.html). A 512x512 chunk with 128 bands is 128 MB once converted to 32-bit floats. The `band` dimension must be in a single chunk, since the models need all 128 values for every pixel.
4. Convert the 8-bit embeddings to the original 32-bit floating point values by multiplying them with the per-pixel `scales` value. Pixels without embeddings have a `NaN` scale, so they become `NaN`. We also move the `band` dimension to the front to get the `(band, y, x)` order used by `rioxarray`.

Each zone has a different CRS, so the results cannot be stored in a single `DataArray`. Instead, we store them in an [`xarray.DataTree`](https://docs.xarray.dev/en/stable/user-guide/hierarchical-data.html) - a tree of datasets with one child node per zone.


```python
year = 2023

zone_datasets = {}
for zone in zones:
    ds = xr.open_zarr(
        session.store,
        group=zone,
        consolidated=False,
        decode_coords='all',
        chunks=None,
    )

    aoi_gdf_utm = aoi_gdf.to_crs(ds.attrs['crs'])
    minx, miny, maxx, maxy = aoi_gdf_utm.total_bounds

    subset = ds[['embeddings', 'scales']].sel(
        time=f'{year}-01-01',
        northing=slice(maxy, miny),
        easting=slice(minx, maxx),
    )
    subset = subset.rename({'northing': 'y', 'easting': 'x'})
    subset = subset.rio.write_crs(ds.attrs['crs'])
    subset = subset.chunk({'y': 512, 'x': 512, 'band': -1})

    embeddings = subset['embeddings'] * subset['scales']
    embeddings = embeddings.transpose('band', 'y', 'x').rename('embeddings')
    zone_datasets[zone] = embeddings.to_dataset()

tree = xr.DataTree.from_dict(zone_datasets)
tree
```

To classify the whole AOI in one go, we need all zones on a common pixel grid. We create a `odc.geo.geobox.GeoBox` object which is a representation of the bounding box with a specific CRS and pixel grid. Setting `crs='utm'` picks the UTM zone at the center of the AOI.


```python
geobox = GeoBox.from_bbox(
    bbox=aoi_gdf.total_bounds,
    crs='utm',
    resolution=10,
)
geobox.crs
```

We reproject each zone in the tree to the target GeoBox using [`odc.geo.xr.xr_reproject()`](https://odc-geo.readthedocs.io/en/latest/_api/odc.geo.xr.xr_reproject.html). We use `nearest` resampling, so the embedding values are copied, not averaged. The reprojection is lazy and runs chunk by chunk with Dask. All the reprojected zones now share the same grid, so we merge them with [`.combine_first()`](https://docs.xarray.dev/en/stable/generated/xarray.Dataset.combine_first.html). It takes values from the first zone and fills the `NaN` pixels from the next ones.


```python
combined = None
for zone in tree.children:
    reprojected = xr_reproject(tree[zone].ds, geobox, resampling='nearest')
    if combined is None:
        combined = reprojected
    else:
        combined = combined.combine_first(reprojected)

embeddings_da = combined['embeddings']
embeddings_da
```

### Reduce Dimensionality with UMAP

TESSERA embeddings have 128 dimensions. We reduce them to 3 dimensions with UMAP before clustering, standardizing first with scikit-learn's [StandardScaler](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html) since UMAP relies on distances between points.

First, we draw a random sample of pixels to train the dimensionality reduction and clustering models.


```python
sample_size = 20000

# Stack spatial dims into a single point dimension
stacked = embeddings_da.stack(point=['y', 'x'])

# Oversample to account for NaN pixels at the data boundary
random_generator = np.random.default_rng(seed=42)
random_indices = random_generator.choice(
    len(stacked.point), size=sample_size * 2, replace=False)
random_pixels = stacked.isel(point=random_indices)
```


```python
%%time
random_pixels = random_pixels.compute()
```

Scikit-Learn requires a 2D array of values. We transform the extracted random subset into an array of shape `(n_pixels, 128)`. We then remove the null values and get our training set.


```python
transposed = random_pixels.T.astype(np.float64)  # (n, 128)
valid = ~np.isnan(transposed).any(axis=1)
sample = transposed[valid][:sample_size]
sample
```

Train a [Parametric UMAP](https://umap-learn.readthedocs.io/en/latest/transform_landmarked_pumap.html) model.


```python
scaler = StandardScaler()
sample_scaled = scaler.fit_transform(sample)

umap_n_components = 3
umap_n_neighbors = 15
umap_min_dist = 0.1
umap_metric = 'euclidean'

reducer = ParametricUMAP(
    n_components=umap_n_components,
    n_neighbors=umap_n_neighbors,
    min_dist=umap_min_dist,
    metric=umap_metric,
    random_state=42,
)
```


```python
%%time
sample_reduced = reducer.fit_transform(sample_scaled)
sample_reduced
```

Apply the trained scaler and UMAP model to all pixels using [`xarray.apply_ufunc`](https://docs.xarray.dev/en/stable/generated/xarray.apply_ufunc.html). It lets us wrap any function that works on NumPy arrays and run it over a labeled, Dask-backed `DataArray`.

`input_core_dims=[['band']]` tells XArray that our function operates along the `band` dimension, so `reduce_pixels` receives one `(y, x, band)` block at a time. The function replaces the 128 bands with 3 UMAP components, so we declare the new dimension with `output_core_dims=[['component']]` and give its size in `output_sizes`.

Parametric UMAP learns a small neural network, called the *encoder*, that maps the 128 embedding values to the 3 UMAP components. Dask needs to send the function arguments to each worker, and the full `ParametricUMAP` object cannot be serialized, so we pass only the trained `reducer.encoder` and call its `predict()` method.


```python
def reduce_pixels(block, scaler, encoder, n_components):
    # block: (y, x, band) - apply_ufunc moves the core dim 'band' to the end
    h, w, bands = block.shape
    pixels = block.reshape(-1, bands)
    valid = ~np.isnan(pixels).any(axis=1)
    result = np.full((h * w, n_components), np.nan, dtype='float32')
    if valid.any():
        result[valid] = encoder.predict(
            scaler.transform(pixels[valid]), batch_size=4096, verbose=0)
    return result.reshape(h, w, n_components)

umap_da = xr.apply_ufunc(
    reduce_pixels,
    embeddings_da,
    input_core_dims=[['band']],
    output_core_dims=[['component']],
    kwargs={
        'scaler': scaler,
        'encoder': reducer.encoder,
        'n_components': umap_n_components
    },
    dask='parallelized',
    output_dtypes=[np.float32],
    dask_gufunc_kwargs={'output_sizes': {'component': umap_n_components}},
).rename('umap')

umap_da
```

### Train a Clusterer

Here we use scikit-learn's [KMeans](https://scikit-learn.org/stable/modules/generated/sklearn.cluster.KMeans.html) with a fixed `n_clusters`. We train it on the UMAP-reduced sample. Adjust this value if water bodies are split across multiple clusters or merged with other land cover types.


```python
n_clusters = 6

model = KMeans(n_clusters=n_clusters, random_state=42, n_init='auto')
model.fit(sample_reduced.astype(np.float64))
print(f'Trained KMeans with {n_clusters} clusters')
```

Apply the trained clusterer to the UMAP bands, again using `xarray.apply_ufunc`. This time the function operates along the `component` dimension and returns a single cluster label for each pixel.


```python
def predict_pixels(block, model):
    # block: (y, x, component) - apply_ufunc moves the core dim to the end
    h, w, bands = block.shape
    pixels = block.reshape(-1, bands).astype(float)
    valid = ~np.isnan(pixels).any(axis=1)
    result = np.full(h * w, np.nan)
    if valid.any():
        result[valid] = model.predict(pixels[valid]).astype(float)
    return result.reshape(h, w)

clustered = xr.apply_ufunc(
    predict_pixels,
    umap_da,
    input_core_dims=[['component']],
    kwargs={'model': model},
    dask='parallelized',
    output_dtypes=[np.float64],
).rename('cluster')

clustered
```

Before we compute the clusters, let's also extract the MNDWI band from the composite. We will need the MNDWI values to identify the water cluster, and the UMAP bands for visualization, so we compute all of them together. We use [`reindex_like()`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.reindex_like.html) to match the MNDWI pixels to the embeddings grid. The composite and the embeddings use the same CRS, but each stores it in its own `spatial_ref` coordinate. We drop the composite's `spatial_ref` so the two can be combined into one Dataset.


```python
mndwi_da = composite['mndwi'].reindex_like(clustered, method='nearest')
mndwi_da = mndwi_da.drop_vars('spatial_ref')
stacked = xr.Dataset({
    'umap': umap_da,
    'clustered': clustered,
    'mndwi': mndwi_da
})
stacked
```

Run the computation to reduce the embeddings and predict the clusters.


```python
%%time
stacked = stacked.compute()
```

Clip the results to the AOI.


```python
aoi_gdf_reprojected = aoi_gdf.to_crs(stacked.rio.crs)
stacked = stacked.rio.clip(aoi_gdf_reprojected.geometry)
```

### Visualize the UMAP RGB Composite

Display the 3 UMAP components as a false-color RGB image using the percentile stretch computed from the training sample.


```python
def normalize_to_rgb(values, p_low, p_high):
    clipped = np.clip(values, p_low, p_high)
    scaled = (clipped - p_low) / (p_high - p_low)
    return (scaled * 255).astype('uint8')

rgb_p_low = np.percentile(sample_reduced, 2, axis=0)
rgb_p_high = np.percentile(sample_reduced, 98, axis=0)
```


```python
preview_umap = stacked['umap'].transpose('component', 'y', 'x').rio.reproject(
    stacked.rio.crs, resolution=100)

# Pixels outside the AOI are NaN after clipping. normalize_to_rgb() cannot
# represent NaN in uint8, so add an alpha band and make those pixels
# transparent instead of opaque black.
valid = ~np.isnan(preview_umap.values).any(axis=0)
rgb = normalize_to_rgb(preview_umap.values.transpose(1, 2, 0), rgb_p_low, rgb_p_high)
alpha = np.where(valid, 255, 0).astype('uint8')
rgba = np.dstack([rgb, alpha])

preview_rgb_umap = xr.DataArray(
    rgba,
    dims=('y', 'x', 'band'),
    coords={'y': preview_umap.y, 'x': preview_umap.x, 'band': [0, 1, 2, 3]},
)

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(6, 6)
preview_rgb_umap.plot.imshow(ax=ax, rgb='band')
ax.set_title('UMAP RGB Composite')
ax.set_axis_off()
ax.set_aspect('equal')
plt.tight_layout()
plt.show()
```


    
![](python-remote-sensing-output/supplement/tessera_unsupervised_classification_files/tessera_unsupervised_classification_49_0.png)
    


Visualize the clusters.


```python
# Random distinct colors for each cluster
rng_colors = np.random.default_rng(0)
cluster_colors = rng_colors.random((n_clusters, 3))
cmap_clusters = mcolors.ListedColormap(cluster_colors)
preview_clusters = stacked['clustered'].rio.reproject(
    stacked.rio.crs, resolution=50)


fig, ax = plt.subplots(1, 1)
fig.set_size_inches(6, 6)

preview_clusters.plot.imshow(
    ax=ax,
    cmap=cmap_clusters,
    vmin=-0.5, vmax=n_clusters - 0.5,
    add_colorbar=False)
# Add cluster number labels to legend
handles = [mpatches.Patch(color=cluster_colors[c], label=f'Cluster {c}') for c in range(n_clusters)]
ax.legend(handles=handles, loc='upper right', fontsize=7)
ax.set_title('Clusters')
ax.set_axis_off()
ax.set_aspect('equal')

plt.tight_layout()
plt.show()
```


    
![](python-remote-sensing-output/supplement/tessera_unsupervised_classification_files/tessera_unsupervised_classification_51_0.png)
    


### Identify the Water Cluster

We compute the mean MNDWI for every cluster. Water bodies have distinctively high MNDWI values (typically > 0), so the cluster with the highest mean MNDWI is the water cluster.


```python
mndwi = stacked['mndwi']
clustered = stacked['clustered']

# Group MNDWI by cluster label and compute mean per cluster
cluster_mndwi_mean = mndwi.groupby(clustered).mean()
```


```python
water_cluster = int(cluster_mndwi_mean.idxmax())

print('Mean MNDWI per cluster:')
for label, value in zip(cluster_mndwi_mean.clustered.values, cluster_mndwi_mean.values):
    marker = ' <-- water' if label == water_cluster else ''
    print(f'  Cluster {int(label)}: {float(value):+.4f}{marker}')

print(f'\nWater cluster: {water_cluster}')
```

Select all pixels belonging to the water cluster.


```python
water_mask = (clustered == water_cluster).astype('uint8')
water_mask = water_mask.rio.write_nodata(0)
water_mask
```

### Visualize Results

Plot the extracted water mask.


```python
# Low-resolution preview
preview_water = water_mask.rio.reproject(water_mask.rio.crs, resolution=100)

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(6, 6)

water_cmap = mcolors.ListedColormap(['white', 'blue'])
preview_water.plot.imshow(
    ax=ax,
    cmap=water_cmap,
    vmin=0, vmax=1,
    add_colorbar=False)
ax.set_title('Water Mask')

# Show AOI boundary
aoi_gdf_reprojected = aoi_gdf.to_crs(water_mask.rio.crs)
aoi_gdf_reprojected.boundary.plot(ax=ax, color='black', linewidth=1)

ax.set_axis_off()
ax.set_aspect('equal')

plt.tight_layout()
plt.show()
```


    
![](python-remote-sensing-output/supplement/tessera_unsupervised_classification_files/tessera_unsupervised_classification_58_0.png)
    


### Save the Results

Save the result as a paletted Cloud-Optimized GeoTIFF to the configured output folder.


```python
clusters_file = f'clusters_{n_clusters}.tif'
clusters_path = os.path.join(output_folder, clusters_file)
clustered.rio.to_raster(clusters_path, driver='COG')
print(f'Wrote {clusters_path}')
```


```python
def write_cog_with_colormap(data_array, output_path, color_table):
    if data_array.dtype != np.dtype('uint8'):
        raise TypeError(f'data_array must be uint8 for a color table to attach')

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


```python
output_file = f'water_mask_{n_clusters}.tif'
output_path = os.path.join(output_folder, output_file)

# Define the color table: 0 for transparent, 1 for blue (RGBA)
color_table = {0: (0, 0, 0, 0), 1: (0, 0, 255, 255)}

write_cog_with_colormap(water_mask, output_path, color_table)
print(f'Saved {output_path}')
```
