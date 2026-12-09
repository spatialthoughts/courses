### Overview

Embeddings are a way to compress large amounts of information into a smaller set of features that represent meaningful semantics. Instead of raw pixel values, each location is represented by a dense vector that captures the semantic content of the landscape.

[TESSERA](https://github.com/ucam-eo/geotessera) is an open foundation model for Earth observation that learns such embeddings from satellite yearly time-series of Sentinel-1 and Sentinel-2 satellite imagery. The resulting embeddings are produced at 10m resolution have 128-dimensions. They represent the pixel's full annual history and can be directly used for downstream tasks. Here we use the precomputed embeddings as input features for supervised land cover classification with a set of labeled Ground Control Points (GCPs).

The embeddings are available as a cloud-native [Zarr](https://zarr.dev/) store hosted by [dClimate](https://github.com/dClimate/tessera-embeddings). We stream only the pixels covering our region of interest and process them lazily in chunks using XArray and Dask, without downloading entire tiles.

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
if environment in ['colab', 'colab_enterprise']:
    !pip install rioxarray scikit-learn icechunk numcodecs[pcodec] dask[distributed]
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
from sklearn.neighbors import KNeighborsClassifier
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

### Load Training Data

The training data is a set of Ground Control Points (GCPs) — point features, each labeled with a land cover class. We load the GeoJSON file with GeoPandas.


```python
gcp_filepath = os.path.join(data_folder, 'gcps.geojson')

if not os.path.exists(gcp_filepath):
    print(f'GCP file not found at {gcp_filepath}. Using default GCPs.')
    gcp_filepath = (
        'https://storage.googleapis.com/spatialthoughts-public-data/'
        'python-remote-sensing/gcps.geojson'
    )

gcp_gdf = gpd.read_file(gcp_filepath)
gcp_gdf.head()
```

Let's check how many samples we have for each class.


```python
gcp_gdf['landcover'].value_counts(sort=False)
```


```python
class_colors = {
    0: '#cc6d8f', # Urban
    1: '#ffc107', # Bare
    2: '#1e88e5', # Water
    3: '#004d40', # Vegetation
}

class_names = {
    0: 'Urban',
    1: 'Bare',
    2: 'Water',
    3: 'Vegetation'
}
```


```python
fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7,7)
aoi_gdf.plot(
    ax=ax,
    facecolor='none',
    edgecolor='#969696')

# Plot the GCPs
for class_label, group in gcp_gdf.groupby('landcover'):
    group.plot(
        ax=ax,
        color=class_colors.get(class_label, 'red'),
        markersize=10,
        label=class_names.get(class_label, f'Unknown Class {class_label}')
    )

ax.legend(loc='upper right')
ax.set_title('Area of Interest with Training Samples')
ax.set_axis_off()
plt.show()
```


    
![](python-remote-sensing-output/supplement/tessera_supervised_classification_files/tessera_supervised_classification_20_0.png)
    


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

### Extract Embeddings at Training Samples

We reproject the GCP coordinates from WGS84 to the embeddings CRS, then use vectorized XArray selection to read the embedding values at each training point. Only the chunks containing the training points are read.


```python
gcp_gdf_reprojected = gcp_gdf.to_crs(embeddings_da.rio.crs)
x_coords = gcp_gdf_reprojected.geometry.x.values
y_coords = gcp_gdf_reprojected.geometry.y.values
```

Extract the pixel values.


```python
gcp_embeddings = embeddings_da.sel(
    x=xr.DataArray(x_coords, dims='gcp_id'),
    y=xr.DataArray(y_coords, dims='gcp_id'),
    method='nearest'
)
gcp_embeddings
```

We also need to have the `landcover` class values at each extraced sample for training the model.


```python
# Add landcover labels as a coordinate to the extracted embeddings
gcp_embeddings = gcp_embeddings.assign_coords(
    landcover=('gcp_id', gcp_gdf_reprojected['landcover'].values)
)
gcp_embeddings
```


```python
%%time
gcp_embeddings = gcp_embeddings.compute()
```

### Train a Classifier

We use [KNeighborsClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.neighbors.KNeighborsClassifier.html), a good choice for low-shot classification with a small number of labeled points.


```python
# Prepare the data for the classifier
X = gcp_embeddings.values.T # Transpose to have (n_samples, n_features)
y = gcp_embeddings['landcover'].values

# Initialize the KNeighborsClassifier
# Using n_neighbors=5 as a common starting point
classifier = KNeighborsClassifier(n_neighbors=5, weights='distance')

# Train the classifier
classifier.fit(X, y)
```

### Classify the Image

We apply the trained classifier to every pixel using [`xarray.apply_ufunc`](https://docs.xarray.dev/en/stable/generated/xarray.apply_ufunc.html). It lets us wrap any function that works on NumPy arrays, here scikit-learn's `predict`, and run it over a labeled, Dask-backed `DataArray`.


```python
def predict_pixels(block, model):
    # block: (y, x, band) - apply_ufunc moves the core dim 'band' to the end
    h, w, bands = block.shape
    pixels = block.reshape(-1, bands).astype(float)
    valid = ~np.isnan(pixels).any(axis=1)
    result = np.full(h * w, np.nan)
    if valid.any():
        result[valid] = model.predict(pixels[valid]).astype(float)
    return result.reshape(h, w)

classified = xr.apply_ufunc(
    predict_pixels,
    embeddings_da,
    input_core_dims=[['band']],
    kwargs={'model': classifier},
    dask='parallelized',
    output_dtypes=[np.float64],
).rename('landcover')
classified
```


```python
%%time
# Compute the predicted landcover map
classified = classified.compute()
```

### Visualize the Classification


```python
aoi_gdf_reprojected = aoi_gdf.to_crs(classified.rio.crs)
classified_clipped = classified.rio.clip(aoi_gdf_reprojected.geometry)
```


```python
sorted_labels = sorted(class_colors.keys())
cmap = mcolors.ListedColormap([class_colors[c] for c in sorted_labels])
cmap.set_bad(alpha=0)
norm = mcolors.BoundaryNorm(
    [i - 0.5 for i in range(len(sorted_labels) + 1)], cmap.N)

preview = classified_clipped.rio.reproject(
    classified_clipped.rio.crs, resolution=100)

fig, ax = plt.subplots(1, 1)
fig.set_size_inches(7, 7)
preview.plot.imshow(ax=ax, cmap=cmap, norm=norm, add_colorbar=False)
ax.legend(
    handles=[mpatches.Patch(
        color=class_colors[c],
        label=class_names[c]) for c in sorted_labels],
    loc='upper right'
)
ax.set_title('Classified Image (Embeddings)')
ax.set_axis_off()
ax.set_aspect('equal')
plt.show()
```


    
![](python-remote-sensing-output/supplement/tessera_supervised_classification_files/tessera_supervised_classification_48_0.png)
    


### Save Classified Image

Save the result as a Cloud-Optimized GeoTIFF to the configured output folder.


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
# Build rasterio color table from the class_colors hex dict
color_table = {
    label: tuple(int(c * 255) for c in mcolors.to_rgb(hex_color))
    for label, hex_color in class_colors.items()
}

# Set no-data
classified_clipped = classified_clipped.fillna(255).astype(np.uint8) \
    .rio.write_nodata(255)

output_file = f'classification_embeddings_tessera.tif'
output_path = os.path.join(output_folder, output_file)
write_cog_with_colormap(classified_clipped, output_path, color_table)
print(f'Wrote {output_path}')
```
