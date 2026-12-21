---
title: "Mapping and Data Visualization with Python (Full Course)"
description: "A comprehensive guide for creating static and dynamic visualizations with spatial data."
comments: true
---





# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=E8v9aLebKyY&list=PLppGmFLhQ1HLzGl8auwYkdUMu_z0Hz7G6" >}}
This is an intermediate-level course that teaches you how to use Python for creating charts, plots, animations, and maps.
{{< /intro-media >}}

# Get the Presentations

The presentations used in this course are available as Google Slides.

- Introduction and Course Overview: [Google Slides](https://docs.google.com/presentation/d/1Mc8O7zXJt-0LwUocPjpfjvkqYj-0qRnUMUIFpftVZFw/edit?usp=sharing)
- Matplotlib Basics: [Google Slides](https://docs.google.com/presentation/d/1KjHC137pQQkl8Fs9Pj6T7wzBn-Mrj04vfRJ8bp-wLzE/edit?usp=sharing)
- XArray Basics: [Google Slides](https://docs.google.com/presentation/d/1k6mVu-u2Fq5OuAB8WJWngRh2GcTAst1SfripWrHo0J0/edit?usp=sharing)
- Streamlit Basics: [Google Slides](https://docs.google.com/presentation/d/1aHJPScvjx4ioGkBUSBm2od8FoxKwARdgBJiJ2TSfySs/edit?usp=sharing)

# Get the Course Videos

The course is accompanied by a set of videos covering the all the modules. These videos are recorded from our live instructor-led classes and are edited to make them easier to consume for self-study. We have 2 versions of the videos:

### YouTube

We have created a YouTube Playlist with separate videos for each notebook and exercise to enable effective online-learning. [Access the YouTube Playlist &#8599;](https://www.youtube.com/watch?v=E8v9aLebKyY&list=PLppGmFLhQ1HLzGl8auwYkdUMu_z0Hz7G6)

### Vimeo

We are also making combined full-length video for each module available on Vimeo. These videos can be downloaded for offline learning. [Access the Vimeo Playlist &#8599;](https://vimeo.com/showcase/11442350?share=copy)


# Notebooks and Datasets

This course uses Google Colab for all exercises. You do not need to install any packages or download any datasets. 

The notebooks can be accessed by clicking on the **Open in Colab** buttons at the beginning of each section. Once you have opened the notebook in Colab, you can copy it to your own account by going to *File &rarr; Save a Copy in Drive*. 


![](images/common/colab1.png)

Once the notebooks are saved to your drive, you will be able to modify the code and save the updated copy. You can also click the *Share* button and share a link to the notebook with others.

![](images/common/colab2.png)




# Hello Colab

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/00_hello_colab.ipynb" >}}


{{% notebook "python_dataviz/00_hello_colab.ipynb" %}}

----

# Matplotlib Basics

{{< intro-media video="https://www.youtube.com/watch?v=IlVFJ3MUllQ&list=PLppGmFLhQ1HLzGl8auwYkdUMu_z0Hz7G6&index=3" >}}

{{< /intro-media >}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/01_matplotlib_basics.ipynb" >}}


{{% notebook "python_dataviz/01_matplotlib_basics.ipynb" %}}

----

# Creating Charts

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/02_creating_charts.ipynb" >}}


{{% notebook "python_dataviz/02_creating_charts.ipynb" %}}

----

# Creating Maps

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/03_creating_maps.ipynb" >}}

{{% notebook "python_dataviz/03_creating_maps.ipynb" %}}

----

# Using Basemaps

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/04_using_basemaps.ipynb" >}}

{{% notebook "python_dataviz/04_using_basemaps.ipynb" %}}

----

# XArray Basics

{{< intro-media video="https://www.youtube.com/watch?v=ikR4SAQt2sY&list=PLppGmFLhQ1HLzGl8auwYkdUMu_z0Hz7G6&index=9" >}}

{{< /intro-media >}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/05_xarray_basics.ipynb" >}}

{{% notebook "python_dataviz/05_xarray_basics.ipynb" %}}

----

# Mapping Gridded Datasets

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/06_mapping_gridded_datasets.ipynb" >}}

{{% notebook "python_dataviz/06_mapping_gridded_datasets.ipynb" %}}

----

# Visualizing Rasters

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/07_visualizing_rasters.ipynb" >}}

{{% notebook "python_dataviz/07_visualizing_rasters.ipynb" %}}

----

# Assignment

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/assignment.ipynb" >}}


{{% notebook "python_dataviz/assignment.ipynb" %}}

----

# Interactive Maps with Folium

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/08_interactive_maps_folium.ipynb" >}}


{{% notebook "python_dataviz/08_interactive_maps_folium.ipynb" %}}

----

# Multi-layer Interactive Maps

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/09_multilayer_maps.ipynb" >}}

Open the notebook named ``09_multilayer_maps.ipynb``.

----

{{% notebook "python_dataviz/09_multilayer_maps.ipynb" %}}

# Leafmap Basics

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/10_leafmap_basics.ipynb" >}}

----

{{% notebook "python_dataviz/10_leafmap_basics.ipynb" %}}


# Streamlit Basics 

{{< intro-media video="https://www.youtube.com/watch?v=FF1frIR0XoI&list=PLppGmFLhQ1HLzGl8auwYkdUMu_z0Hz7G6&index=21" >}}
Streamlit is a Python library that allows you to create web-apps and dashboard by just writing Python code. It provides you with a wide range of UI widgets and layouts that can be used to build user-    interfaces. Your streamlit app is just a regular Python file with a `.py` extension.
{{< /intro-media >}}

## Installation and Setting up the Environment 

You need to install the `streamlit` package to create the app. We will be using Conda to install ``streamlit`` and related packages on your machine. Please see our [Conda Installation Guide](install-conda.html) to install Miniconda for your operating system. Once you have installed conda, follow the steps below.

1. *(Windows users)* Search for Anaconda Powershell Prompt in the Start Menu and launch it. *(Mac/Linux users)*: Open a Terminal window. Run the following commands to create a new environment named `streamlit`.

```
conda update --all
conda create --name streamlit -y
conda activate streamlit
```

2. Now your environment is ready. We will install the required packages. First install `geopandas`.

```
conda install -c conda-forge geopandas  -y
```

3. Next we will install `streamlit` and `leafmap`.

```
conda install -c conda-forge streamlit streamlit-folium leafmap -y
```

If the conda install completes successfully, move to Step 4.

Some users have reported problems where conda is not able to resolve the environment for installing these packages. Here is an alternate installation procedure if you face difficulties with above. After installing geopandas, switch to using `pip` for installing the remaining packages.

```
pip install streamlit streamlit-folium leafmap
```

4. After the installation is done, run the following command.

```
streamlit hello
```

![](images/python_dataviz/streamlit1.png)

A new browser tab will open and display the streamlit Hello app.

![](images/python_dataviz/streamlit2.png)

Your installation is now complete. You can close the terminal window to stop the streamlit server.


## Create a Simple Dashboard

Let's create a simple interactive dashboard by loading a CSV file and displaying a chart with some statistics. We will get familiar with the streamlit app development workflow and explore different widgets and layout elements.

See Live Demo: [![A Simple Dashboard](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://simpledashboard.streamlit.app/)

1. Create a folder named **simple_dashboard** on your Desktop.

![](images/python_dataviz/dashboard1.png)

2. Open your favorite text editor and create a file with the following content. By convention, we import `streamlit as st`. Then we can use the `st.title()` to display the title of our dashboard and `st.write()` to add a paragraph of text. Save the file in the **simple_dashboard** folder on your desktop as `app.py`

```python
import streamlit as st

st.title('A Simple Dashboard')
st.write('This dashboard displays a chart for the selected region.')
```

![](images/python_dataviz/dashboard2.png)

3. Once the file is saved, open *Anaconda Prompt* (Windows) or *Terminal* (Mac/Linux). Switch to the conda environment where you have installed the required packages. We then use `cd` command to change the current directory to  the once with the `app.py` file. Then run the following command to start the streamlit server and launch the app.

```python
streamlit run app.py
```

![](images/python_dataviz/dashboard3.png)

4. A new browser tab will open and display the output of the app.

![](images/python_dataviz/dashboard4.png)

5. Let's read some data and display it. We load a CSV file from a URL using Pandas and get a DataFrame object. We then use `st.dataframe()` widget to render the dataframe. Update your `app.py` with the following code. As you save the file, you will notice that streamlit will detect it and display a prompt to re-run your app. Choose *Always rerun*.

```python
import streamlit as st
import pandas as pd


st.title('A Simple Dashboard')
st.write('This dashboard displays a chart for the selected region.')


data_url = 'https://github.com/spatialthoughts/python-dataviz-web/releases/' \
      'download/osm/'
csv_file = 'highway_lengths_by_district.csv'

url = data_url + csv_file
df = pd.read_csv(url)

st.dataframe(df)
```

![](images/python_dataviz/dashboard5.png)

6. The app will now display the dataframe. The dataframe consists of 3 columns. The `DISTRICT` column contains a unique name for the admin region. The *NH* and *SH* columns contain the length of *National Highways* and *State Highways* in Kilometers for each admin region. We will now create a dashboard that displays a chart with the lengths of highways for the user-selected admin region.

![](images/python_dataviz/dashboard6.png)


7. Let's add a dropdown menu with the list of admin regions. We first get the names from the `DISTRICT` column and use `st.selectbox()` to add a dropdown selector. Streamlit apps always run the entire `app.py` whenever any selection is changed. With our current app structure, whenever the user selected a new admin region, the source file will be fetched again and a new dataframe will be created. This is not required as the source data does not change on every interaction. A good practice is to put the data fetching in a function and use the `@st.cache_data` decorator which will cache the results. Anytime the function is called with the same arguments, it will return the cached version of the data instead of fetching it.

```python
import streamlit as st
import pandas as pd


st.title('A Simple Dashboard')
st.write('This dashboard displays a chart for the selected region.')

@st.cache_data
def load_data():
    data_url = 'https://github.com/spatialthoughts/python-dataviz-web/releases/' \
      'download/osm/'
    csv_file = 'highway_lengths_by_district.csv'

    url = data_url + csv_file
    df = pd.read_csv(url)
    
    return df

df = load_data()

districts = df.DISTRICT.values
district = st.selectbox('Select a district', districts)
```

![](images/python_dataviz/dashboard7.png)

8. As the user selects an admin region from the selectbox, the selected value is saved in the `district` variable. We use it to filter the DataFrame to the selected district. Then we use Matplotlib to create a bar-chart with the filtered dataframe and display it using `st.pyplot()` widget.

```python
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


st.title('A Simple Dashboard')
st.write('This dashboard displays a chart for the selected region.')

@st.cache_data
def load_data():
    data_url = 'https://github.com/spatialthoughts/python-dataviz-web/releases/' \
        'download/osm/'
    csv_file = 'highway_lengths_by_district.csv'

    url = data_url + csv_file
    df = pd.read_csv(url)
    
    return df

df = load_data()

districts = df.DISTRICT.values
district = st.selectbox('Select a district', districts)
filtered = df[df['DISTRICT'] == district] 


fig, ax = plt.subplots(1, 1)

filtered.plot(kind='bar', ax=ax, color=['#0000FF', '#FF0000'],
    ylabel='Kilometers', xlabel='Category')
ax.set_xticklabels([])
stats = st.pyplot(fig)
```


![](images/python_dataviz/dashboard8.png)

9. Our dashboard now displays an updated chart every-time you change the selection. Streamlit provides many other user-interface widgets. Let's explore some more of them. We will use `st.color_picker()` widget to allow users to customize the color of the bar chart. We can display 2 color-pickers side-by-side using a column layout. We use `st.columns()` to create 2 columns `col1` and `col2`. We add a `color_picker()` to each column with appropriate label and a default color. If we have more than 1 widget of the same type in the app, we need to provide a unique `key` that can be used to identify the widget. We make some final tweaks to the chart and complete the dashboard.


{{< code-file "python_dataviz/streamlit/simple_dashboard/app.py" python >}}

![](images/python_dataviz/dashboard9.png)

## Exercise

Add a radio-button to the app that allows the user to select the units for length between Kilometers and Miles as shown below. As the user toggles the radio-button, you should apply the appropriate conversion from Kilometer to Miles and update the chart.

* Hint1: Change `st.columns()` to have 3 columns and save the results into 3 separate objects. `col1, col2, col3 = st.columns(3)`
* Hint2: You can convert the values from Kilometer to Miles using `filtered = filtered[['NH', 'SH']]*0.621371`


![](images/python_dataviz/dashboard_exercise.png)

## Create a Simple Geocoder App

Let's create a simple app that geocodes a user query and displays the results on a map. We will use [OpenRouteService Geocoding API](https://openrouteservice.org/dev/#/api-docs/geocode) for geocoding and Folium to display the results on a map.

See the live demo: [![A Simple Geocoder App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://simplegeocoder.streamlit.app/)


1. We start by creating a new folder **simple_app** and create the `app.py` with a basic layout with a title, a description and a text input for the address.

```python
import folium
import requests
import streamlit as st

st.title('A Simple Geocoder')
st.markdown('This app uses the [OpenRouteService API](https://openrouteservice.org/) '
    'to geocode the input address and display the results on a map.')
    
address = st.text_input('Enter an address.')
```

![](images/python_dataviz/app1.png)

2. Now we add a `geocode()` function that will take an address and geocode it using OpenRouteService API.

```python
import requests
import streamlit as st

st.title('A Simple Geocoder')
st.markdown('This app uses the [OpenRouteService API](https://openrouteservice.org/) '
  'to geocode the input address and display the results on a map.')

address = st.text_input('Enter an address.')

ORS_API_KEY = '<your api key>'

@st.cache_data
def geocode(query):
    parameters = {
        'api_key': ORS_API_KEY,
        'text' : query
    }

    response = requests.get(
         'https://api.openrouteservice.org/geocode/search',
         params=parameters)
    if response.status_code == 200:
        data = response.json()
        if data['features']:
            x, y = data['features'][0]['geometry']['coordinates']
            return (y, x)
    
if address:
    results = geocode(address)
    if results:
        st.write('Geocoded Coordinates: {}, {}'.format(results[0], results[1]))
    else:
        st.error('Request failed. No results.')
```


![](images/python_dataviz/app2.png)


3. Now that we have coordinates, we can display it on a map using the [`st_folium`](https://github.com/randyzwitch/streamlit-folium) component. 

{{< code-file "python_dataviz/streamlit/simple_app/app_nosecret.py" python >}}


![](images/python_dataviz/app3.png)

## Exercise

Add a dropdown menu to give the users an option to change the default basemap of the Folium map. 

* Hint: Add a `st.selectbox()` with basemap strings. `st.selectbox('Select a basemap', ['OpenStreetMap', 'CartoDB Positron', 'CartoDB DarkMatter'])`

Reference: [`folium.folium.Map`](https://python-visualization.github.io/folium/modules.html#module-folium.folium)

![](images/python_dataviz/app_exercise.png)


# Building Mapping Apps with Leafmap and Streamlit

We can leverag `leafmap` to create an interactive mapping dashboard that gives us the flexibility of using many different mapping backends and way to read a wide-variety of spatial data formats.

## Create a Mapping Dashboard

The code below creates an interactive mapping dashboard that displays the statistics of the selected region.

See the live demo: [![A Mapping Dashboard App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://mapping-dashboard.streamlit.app/)


1. We start by creating the app directory **mapping_dashboard** and creating `app.py` with the following content. This code creates a layout with a sidebar using `st.sidebar()` and adds some widgets to it. Note that while we need to use `st.title()` for the main section, we use `st.sidebar.title()` for the sidebar.

```python
import streamlit as st

st.set_page_config(page_title='Dashboard', layout='wide')

st.title('Highway Dashboard')

st.sidebar.title('About')
st.sidebar.info('Explore the Highway Statistics')
```

![](images/python_dataviz/mapping_dashboard1.png)


2. We now use `geopandas` to read 2 vector layers from a geopackage and `pandas` to read a CSV file containing road statistics. We put the code for data fetching inside a function and cache it using the `st.cache_data` decorator.

```python
import streamlit as st
import geopandas as gpd
import pandas as pd

st.set_page_config(page_title='Dashboard', layout='wide')

st.title('Highway Dashboard')

st.sidebar.title('About')
st.sidebar.info('Explore the Highway Statistics')


data_url = 'https://storage.googleapis.com/spatialthoughts-public-data/python-dataviz/osm/'
gpkg_file = 'karnataka.gpkg'
csv_file = 'highway_lengths_by_district.csv'

@st.cache_data
def read_gdf(url, layer):
    gdf = gpd.read_file(url, layer=layer)
    return gdf

@st.cache_data
def read_csv(url):
    df = pd.read_csv(url)
    return df
    
data_load_state = st.text('Loading data...')   
gpkg_url = data_url + gpkg_file
csv_url = data_url + csv_file
districts_gdf = read_gdf(gpkg_url, 'karnataka_districts')
roads_gdf = read_gdf(gpkg_url, 'karnataka_highways')
lengths_df = read_csv(csv_url)
data_load_state.text('Loading data... done!')
```


![](images/python_dataviz/mapping_dashboard2.png)

3. Now we use the information in the CSV file to display a chart in the sidebar.

```python
import streamlit as st
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title='Dashboard', layout='wide')

st.title('Highway Dashboard')

st.sidebar.title('About')
st.sidebar.info('Explore the Highway Statistics')


data_url = 'https://github.com/spatialthoughts/python-dataviz-web/releases/' \
        'download/osm/'
        
gpkg_file = 'karnataka.gpkg'
csv_file = 'highway_lengths_by_district.csv'

@st.cache_data
def read_gdf(url, layer):
    gdf = gpd.read_file(url, layer=layer)
    return gdf

@st.cache_data
def read_csv(url):
    df = pd.read_csv(url)
    return df

gpkg_url = data_url + gpkg_file
csv_url = data_url + csv_file
districts_gdf = read_gdf(gpkg_url, 'karnataka_districts')
roads_gdf = read_gdf(gpkg_url, 'karnataka_highways')
lengths_df = read_csv(csv_url)

# Create the chart
districts = districts_gdf.DISTRICT.values
district = st.sidebar.selectbox('Select a District', districts)

district_lengths = lengths_df[lengths_df['DISTRICT'] == district]

fig, ax = plt.subplots(1, 1)
district_lengths.plot(kind='bar', ax=ax, color=['blue', 'red'],
    ylabel='Kilometers', xlabel='Category')
ax.set_xticklabels([])
stats = st.sidebar.pyplot(fig)
```


![](images/python_dataviz/mapping_dashboard3.png)

4. Now we create a folium map using `leafmap.Map()` and render the vector layers. We also add a third layer with the boundary of the selected district to highlight the selection.

```python
import streamlit as st
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
import leafmap.foliumap as leafmap

st.set_page_config(page_title='Dashboard', layout='wide')

st.title('Highway Dashboard')

st.sidebar.title('About')
st.sidebar.info('Explore the Highway Statistics')


data_url = 'https://github.com/spatialthoughts/python-dataviz-web/releases/' \
        'download/osm/'
        
gpkg_file = 'karnataka.gpkg'
csv_file = 'highway_lengths_by_district.csv'

@st.cache_data
def read_gdf(url, layer):
    gdf = gpd.read_file(url, layer=layer)
    return gdf

@st.cache_data
def read_csv(url):
    df = pd.read_csv(url)
    return df

gpkg_url = data_url + gpkg_file
csv_url = data_url + csv_file
districts_gdf = read_gdf(gpkg_url, 'karnataka_districts')
roads_gdf = read_gdf(gpkg_url, 'karnataka_highways')
lengths_df = read_csv(csv_url)

# Create the chart
districts = districts_gdf.DISTRICT.values
district = st.sidebar.selectbox('Select a District', districts)

district_lengths = lengths_df[lengths_df['DISTRICT'] == district]

fig, ax = plt.subplots(1, 1)
district_lengths.plot(kind='bar', ax=ax, color=['blue', 'red'],
    ylabel='Kilometers', xlabel='Category')
ax.set_xticklabels([])
stats = st.sidebar.pyplot(fig)

## Create the map

m = leafmap.Map(
    layers_control=True,
    draw_control=False,
    measure_control=False,
    fullscreen_control=False,
)
m.add_basemap('CartoDB.DarkMatter')
m.add_gdf(
    gdf=districts_gdf,
    zoom_to_layer=False,
    layer_name='districts',
    info_mode='on_click',
    style={'color': '#7fcdbb', 'fillOpacity': 0.3, 'weight': 0.5},
    )


selected_gdf = districts_gdf[districts_gdf['DISTRICT'] == district]

m.add_gdf(
    gdf=selected_gdf,
    layer_name='selected',
    zoom_to_layer=True,
    info_mode=None,
    style={'color': 'yellow', 'fill': None, 'weight': 2}
 )


m_streamlit = m.to_streamlit(800, 600)
```


![](images/python_dataviz/mapping_dashboard4.png)

5. We can selectively load certain layers on the map using a user-input widget. Let's add a checkbox that allows the user to overlay the roads on the map.

{{< code-file "python_dataviz/streamlit/mapping_dashboard/app.py" python >}}

![](images/python_dataviz/mapping_dashboard5.png)

# Publishing Apps with Streamlit Cloud

Streamlit provides free hosting for your streamlit apps. In this section, we will now learn how to deploy an app to Streamlit cloud and configure it correctly.

## Upload the app to GitHub

To run your app on Streamlit Cloud, you need to upload your app to GitHub. Streamlit supports both private and public repositories. In this example, we will be deploying a *Route Finder* app which you can preview from the link below.

See Live Demo: [![A Simple Dashboard](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://route-finder.streamlit.app/)


## Add App dependencies

If your app needs a third-party Python package, you need to add it in a separate file called `requirements.txt`. The packages listed in the file will be installed on Streamlit Cloud before running the app.

For our app, we have created the `requirements.txt` file with the following content and uploaded it to GitHub in the same directory as the `app.py`


{{< code-file "python_dataviz/streamlit/route_finder/requirements.txt" python >}}

You may also specify other dependencies for your app. Learn more at [App dependencies](https://docs.streamlit.io/streamlit-cloud/get-started/deploy-an-app/app-dependencies) documentation.

## Replace Sensitive Data with Secrets

It is not a good practice to store API keys or passwords in the code as it can be seen by others and can be misused. Streamlit provides an easy way for [Secrets Management](https://docs.streamlit.io/streamlit-cloud/get-started/deploy-an-app/connect-to-data-sources/secrets-management). You can store any key=value pairs in a separate location and access it in the app using `st.secrets`. 

While doing local development, you create a folder named `.streamlit` in the app directory and store any key=value pairs in a file named `secrets.toml`. For example, if you want to store the ORS API Key, you can create a new file `secrets.toml` in the `.streamlit` directory with the following content. (Replace `<your api key>` with the actual key)

```
'ORS_API_KEY' = '<your api key>'
```

Once done, the value of the ORS_API_KEY can be retrieved in the streamlit app using `st.secrets['ORS_API_KEY']`. Your code will now look like below.

```
'ORS_API_KEY' = st.secrets['ORS_API_KEY']
```

{{< code-file "python_dataviz/streamlit/route_finder/app.py" python >}}

While deploying the app, you can configure your secrets as outlined in the next section.

## Deploy your App

Now you are ready to deploy your app to Streamlit Cloud.

1. To deploy an app, you need to upload it on GitHub. Create a repository and copy the folder containing the `app.py` and `requirements.txt` to the repository. The route finder application has been uploaded to GitHub. Visit the [GitHub repository](https://github.com/spatialthoughts/python-dataviz-web/) and click **Fork** at the top-right corner to create a copy of the repository. 

![](images/python_dataviz/cloud01.png)

2. Once done, find the app directory located at `streamlit/route_finder/` inside your repository. Copy the path to the `app.py`.

![](images/python_dataviz/cloud02.png)

3. Visit [Streamlit Cloud](https://streamlit.io/cloud) and sign-in. If you do not have an account, you can click *Sign-up* and create a new account. Once logged-in, click the *New app* button.

![](images/python_dataviz/cloud03.png)

4. When prompted whether *Do you already have an app?*, choose `Yup, I have an app.`

![](images/python_dataviz/cloud04.png)

5. Click *Paste GitHub URL* and paste the URL to your streamlit `app.py` file. Next, click *Advanced settings...*

![](images/python_dataviz/cloud05.png)

6. This dialog allows you to store your private information required by your apps, such as API keys, username/password for your database, etc. For the **Route Finder** app, you need to enter the API Key for OpenRouteService. The API is maintained by HeiGIT (Heidelberg Institute for Geoinformation Technology). Visit [HeiGIT Sign Up page](https://account.heigit.org/signup) and create an account. Once your account is activated, visit your Dashboard and copy the long string displayed under Basic Key and enter below.

. Enter your API key in the following format and replace <your key> with your  actual API key. Click *Save*.

```
'ORS_API_KEY' = '<your key>'
```

![](images/python_dataviz/cloud06.png)

7. Optionally, you can choose a custom app URL. Once done, click *Deploy!*.

![](images/python_dataviz/cloud07.png)

8. Your app will now be deployed and will be accessible via the provided URL.

![](images/python_dataviz/cloud08.png)

9. You can visit your Dashboard to manage the app once it is deployed.

![](images/python_dataviz/cloud09.png)


# Supplement

## Folium

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_folium_text.ipynb" >}}

{{% notebook "python_dataviz/supplement_folium_text.ipynb" %}}

## Contextily


{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_artistic_rendering.ipynb" >}}

{{% notebook "python_dataviz/supplement_artistic_rendering.ipynb" %}}

## Advanced Plotting

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_matplotlib_themes.ipynb" >}}

{{% notebook "python_dataviz/supplement_matplotlib_themes.ipynb" %}}


{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_stacked_barcharts.ipynb" >}}

{{% notebook "python_dataviz/supplement_stacked_barcharts.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_elevation_profile_plot.ipynb" >}}

{{% notebook "python_dataviz/supplement_elevation_profile_plot.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_eclipse_globe.ipynb" >}}

{{% notebook "python_dataviz/supplement_eclipse_globe.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_monthly_composites.ipynb" >}}

{{% notebook "python_dataviz/supplement_monthly_composites.ipynb" %}}


{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_cartographic_elements.ipynb" >}}

{{% notebook "python_dataviz/supplement_cartographic_elements.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_labeling_features.ipynb" >}}

{{% notebook "python_dataviz/supplement_labeling_features.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_ndvi_time_series.ipynb" >}}

{{% notebook "python_dataviz/supplement_ndvi_time_series.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_feature_correlation_matrix.ipynb" >}}

{{% notebook "python_dataviz/supplement_feature_correlation_matrix.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_matplotlib_anatomy.ipynb" >}}

{{% notebook "python_dataviz/supplement_matplotlib_anatomy.ipynb" %}}

## Animation

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_animating_maps.ipynb" >}}

{{% notebook "python_dataviz/supplement_animating_maps.ipynb" %}}

## Leafmap


{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_leafmap_osm.ipynb" >}}

{{% notebook "python_dataviz/supplement_leafmap_osm.ipynb" %}}

{{< notebook-links "spatialthoughts/python-dataviz-web/blob/main/supplement_lonboard_leafmap.ipynb" >}}

{{% notebook "python_dataviz/supplement_lonboard_leafmap.ipynb" %}}

## Streamlit

### Interactive Mapping Dashboard

We can utilize the bi-directional `st_folium()` component from the `streamlit-folium` package to make an interactive mapping dashboard. This component allows us to get information back when the user interacts with the map. We can use this information to update the app. The app below shows how we can modify the [Mapping Dashboard](#create-a-mapping-dashboard) created earlier to make the map interactive.


See the live demo: [![An Interactive Mapping Dashboard App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://interactive-mapping-dashboard.streamlit.app/)



{{< code-file "python_dataviz/streamlit/interactive_mapping_dashboard/app.py" python >}}

We must make sure to include a `requirements.txt` with the following content.

{{< code-file "python_dataviz/streamlit/interactive_mapping_dashboard/requirements.txt" python >}}

### Bouding Box App

This is a simple app to get the coordinates and bounding-box of any place in the world. This uses the `geopy` library for geocoding and `streamlit-folium` bi-directional component to get the real-time update of the map bounds. We use [Session State](https://docs.streamlit.io/develop/api-reference/caching-and-state/st.session_state) to store the map center and zoom level. This is used within the `folium.Map()` to initialized it the saved center and zoom level.


See the live demo: [![Bounding Box App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://boundingbox.streamlit.app/)


{{< code-file "python_dataviz/streamlit/bounding_box/app.py" python >}}

We must make sure to include a `requirements.txt` with the following content.

{{< code-file "python_dataviz/streamlit/bounding_box/requirements.txt" python >}}

# Resources

* Spatial Thoughts' [Geospatial Python Tutorials](https://www.geopythontutorials.com/) covering step-by-step tutorials for data analysis and advanced visualizations using GeoPandas, XArray and more.
- [Visualization with Matplotlib](https://jakevdp.github.io/PythonDataScienceHandbook/04.00-introduction-to-matplotlib.html): Python Data Science Handbook by Jake VanderPlas
- [Python Maps: Geospatial Visualization with Python](https://locatepress.com/book/pymaps): Book by Adam Symington
- [The Python Graph Gallery](https://python-graph-gallery.com/): Collection of hundreds of charts made with Python with detailed walk-throughs.
- [Awesome Streamlit](https://github.com/MarcSkovMadsen/awesome-streamlit): A curated list of Awesome Streamlit resources and gallery of Streamlit apps.

# Data Credits

- London Crime Statistics: ASB Incidents, Crime and Outcome - UK Home Office. Retrieved 2022-01-20. [https://data.police.uk/about/](https://data.police.uk/about/)
- California Census Data: U.S. Census Bureau, 2019 American Community Survey 5-Year Estimates and Cartographic Boundary Files - Shapefile: 2019
- Eclipse Shapefiles: NASA's Scientific Visualization Studio Downloaded from [https://svs.gsfc.nasa.gov/4518](https://svs.gsfc.nasa.gov/4518)
- NASA Shuttle Radar Topography Mission (SRTM) Elevation Dataset. Downloaded from [30m SRTM Tile Downloader](https://dwtkns.com/srtm30m/%5D).
- Temperature Anomalies: GISTEMP Team, 2022: GISS Surface Temperature Analysis (GISTEMP), version 4. NASA Goddard Institute for Space Studies. Dataset accessed 2022-01-26 at [https://data.giss.nasa.gov/gistemp/](https://data.giss.nasa.gov/gistemp/).
* OpenStreetMap (osm) data layers: Data/Maps Copyright 2019 Geofabrik GmbH and OpenStreetMap Contributors. [OSM India free extract](https://download.geofabrik.de/asia/india.html) downloaded from Geofabrik.
* Bangalore Ward Maps Provided by [Spatial Data of Municipalities (Maps) Project](http://projects.datameet.org/Municipal_Spatial_Data/) by Data{Meet}.
* Bangalore LandCover Data: [ESA WorldCover project 2020](https://esa-worldcover.org/en) / Contains modified Copernicus Sentinel data (2020) processed by ESA WorldCover consortium
* VIIRS NightTime Lights: Created from [VIIRS Nighttime Day/Night Band Composites Version 1](https://developers.google.com/earth-engine/datasets/catalog/NOAA_VIIRS_DNB_MONTHLY_V1_VCMCFG#description), Earth Observation Group, Payne Institute for Public Policy, Colorado School of Mines


# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
This course material is licensed under a [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You are free to re-use and adapt the material but are required to give appropriate credit to the original author as below:

*Mapping and Data Visualization with Python Course* by Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)


***

**This course is offered as an instructor-led online class. Visit [Spatial Thoughts](https://spatialthoughts.com/events) to know details of upcoming sessions.**

***

&copy; 2022 Spatial Thoughts [www.spatialthoughts.com](https://spatialthoughts.com)
{{< /intro-media >}}

