---
title: "Python Foundation for Spatial Analysis (Full Course)"
tocDepth: 2
description: "A gentle introduction to Python programming with a focus on spatial data."
comments: true
---

 



# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=SaNIzo8DKiM" >}}
This class covers Python from the very basics. Suitable for GIS practitioners with no programming background or python knowledge. The course will introduce participants to basic programming concepts, libraries for spatial analysis, geospatial APIs and techniques for building spatial data processing pipelines.
{{< /intro-media >}}

# Get the Data Package

The code examples in this class use a variety of datasets. All the required datasets and Jupyter notebooks are supplied to you in the ``python_foundation.zip`` file. Unzip this file to a directory - preferably to the ``<home folder>/Downloads/python_foundation/`` folder. 

Download [python_foundation.zip](https://github.com/spatialthoughts/courses/releases/download/data/python_foundation.zip).

{{< callout "info" >}}
Note: Certification and Support are only available for participants in our paid instructor-led classes. [Learn more](https://spatialthoughts.com/academy/).
{{< /callout >}}

# Get the Presentations

The presentations used in this course are available as Google Slides and PDF.

- Introduction and Course Overview: [Google Slides](https://docs.google.com/presentation/d/125LV0qR47S_OGaZZr5Zv-7lbWfdZ5pNo3iFm6IOX7uI/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Python_Foundation_for_Spatial_Analysis_Introduction_and_Course_Overview.pdf)
- Coordinate Systems: [Google Slides](https://docs.google.com/presentation/d/1fFCOHSEPnGamcymzTZGE3Sc9lMJGo4tQ063leEyZMU8/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Python_Foundation_for_Spatial_Analysis_Coordinate_Systems.pdf)
- Pandas and GeoPandas: [Google Slides](https://docs.google.com/presentation/d/1fyNe15yhbMq_435yaHRZefKzos4Vpyf54mqNfhC_flQ/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Python_Foundation_for_Spatial_Analysis_Pandas_GeoPandas.pdf)
- NumPy and XArray: [Google Slides](https://docs.google.com/presentation/d/1nBvuv9-Qa90RmNCOyLxl0kj9sBIs4QQ3O7ytZccu-Y4/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Python_Foundation_for_Spatial_Analysis_NumPy_XArray.pdf)

# Get the Course Video

The course is accompanied by a video covering the all the modules. This video is recorded from our live instructor-led class and is edited to make them easier to consume for self-study. We have 2 versions of the videos:

## YouTube

The video on YouTube is ideal for online learning and sharing. You may also turn on *Subtitles/closed-captions* and adjust the playback speed to suit your preference. [Access the YouTube Video &#8599;](https://www.youtube.com/watch?v=SaNIzo8DKiM)

## Vimeo

We have also made full-length video available on Vimeo. This video can be downloaded for offline learning. [Access the Vimeo Video &#8599;](https://vimeo.com/1250989745)


# Installation and Setting up the Environment 

## Install Conda

Follow our step-by-step [Conda Installation Guide](install-conda.html) to install Miniconda for your operating system.

## Create an Environment and Install Packages

Once conda has been installed and configured, we will create a new *environment* and install the required packages. An environment is an isolated space where you will install required packages. Many packages may contain conflicting requirements, and it is a good practice to create a new environment for each of your projects and install only the required packages there. We will now type commands in a terminal to create a new environment. 

1. *(Windows users)* Search for Anaconda Powershell Prompt in the Start Menu and launch it. *(Mac/Linux users)*: Open a Terminal window.  Enter the command below and press *Enter* to create your new environment.

```
conda create --name python_foundation -y
```

![](images/python_foundation/environment1.png)

2. Now that the environment is created, you need to activate it. Type the command below and press *Enter*. Once the environment activates, the ``(base)`` will change to ``(python_foundation)``. 

```
conda activate python_foundation
```

![](images/python_foundation/environment2.png)

3. Now we are ready to install the required packages using the `conda install` command. We can now install other required packages for this class. Run the command below to install `geopandas`, `geopy`, `rioxarray`, `matplotlib` and `jupyterlab` packages. We use the [conda-forge](https://conda-forge.org/docs/user/introduction.html) channel which has a broader range of packages available than the default channel.

```
conda install --channel conda-forge geopandas geopy rioxarray matplotlib jupyterlab -y
```

![](images/python_foundation/environment3.png)

4. Once the command finishes, you should see a screen such as below.

![](images/python_foundation/environment4.png)

5. Your Python environment is now ready. Launch the *JupyterLab* application using the command below. This will initiate and run a local server in your system and opens in your default browser. 

{{< callout "warning" >}}
Note: Do not close your anaconda prompt after *JupyterLab* opens up. You need to keep it running as long as you want to use JupyterLab.
{{< /callout >}}

```
jupyter-lab
```

![](images/python_foundation/environment5.png)

Note that JupyterLab application can browse the files only on the Drive from where it was launched from. If your data is stored on a different drive, you will need an additional step to switch to that drive before launching Jupyterlab.

*Windows*

On the command prompt, type the drive letter followed by `:` and press *Enter* to switch to the drive.
```
D:
```
```
jupyter-lab
```

![](images/python_foundation/environment5a.png)

*Mac/Linux*

Check the drives mounted on your system by entering `ls /Volumes`. After that use `cd` command to switch to the drive.
```
cd /Volumes/<NameofYourDrive>
```
```
jupyter-lab
```

6. A new browser tab will open with an instance of JupyterLab. Start a new empty notebook by clicking on the **Python 3 (ipykernel)** button under *Notebook*.

![](images/python_foundation/environment6.png)

7. Enter the following statements in the first cell and click the *Run* button. **If nothing happens - it means your installation was successful!**. Your environment is now ready for the course. If you get an *ImportError*, repeat the installation steps carefully again.

```
import geopandas
import geopy
import rioxarray
```

![](images/python_foundation/environment7.png)


## Debugging Python Installation Errors

The following section describes common installation errors with suggested fixes.

#### Package Conflicts

Sometimes if you have older version of packages in your base environment, it can cause conflicts when you try installing other packages. You can try updating your base environment and try again. The following sequence of commands will delete the python_foundation environment and update packages in your base environment.

```
conda deactivate
conda env remove -n python_foundation
conda update --all
```

Follow the installation steps again to create the environment and required packages.

#### OpenSSL Error

On many Windows systems, you may get an error such **CondaSSLError: OpenSSL appears to be unavailable on this machine. OpenSSL is required to download and install packages**. This means the OpenSSL module is missing. Please download and install the [Win32/Win64 OpenSSL packages](https://slproweb.com/products/Win32OpenSSL.html) and try again.

If the error persists, you can manually fix the issue by copying the required DLL files in the correct place as [described in this issue](https://github.com/conda/conda/issues/11982#issuecomment-1285538983).

#### RTree spatialindex Error

When importing GeoPandas, you may see an error **Could not find or load spatialindex_c-64.dll**. This error is likely caused by a corrupted installation. This error is easily fixed by deleting the conda environment and re-installing geopandas. Run the following sequence of commands to delete the environment.

```
conda deactivate
conda env remove -n python_foundation
```

Follow the installation steps again to create the environment and required packages.

# Using AI-Coding Assistance

LLM-based coding assistants are useful in writing and debugging Python code. There are many models and agents available and you may use your favorite coding assistant in this course. We recommend using Claude for this course. The exercises and assignments are tested using the free version (using Sonnet 4.6 model). You can sign-up for a free account at [Claude AI](https://claude.ai/).

# Using Jupyter Notebooks

Your class data package contain multiple Jupyter notebooks containing code and exercises for this class. 

1. Launch the *JupyterLab* application. It will open your Web Browser and load the application in a new tab. From the left-hand panel, navigate to the directory where you extracted the data package.

![](images/python_foundation/setup1.png)

2. Jupyter notebooks have a `.ipynb` extensions. Double-click on a notebook file to open it. Code in the notebook is executed cell-by-cell. You can select a cell and click the *Run* button to execute the code and see the output.

![](images/python_foundation/setup2.png)

3. At the end of each notebook, you will find an exercise. Before adding a new cell and attempting to complete the exercise, make sure you go to **Run &rarr; Run All Cells** to execute all the code in the notebook. Doing this will ensure all the required variables are available to you to use in the exercise.

![](images/python_foundation/setup3.png)


----

Open the notebook named ``01_variables.ipynb``.

----

{{% notebook "python_foundation/01_variables.ipynb" %}}


Open the notebook named ``02_data_structures.ipynb``.


----

{{% notebook "python_foundation/02_data_structures.ipynb" %}}


Open the notebook named ``03_string_operations.ipynb``.

----

{{% notebook "python_foundation/03_string_operations.ipynb" %}}

Open the notebook named ``04_loops_and_conditionals.ipynb``.

----

{{% notebook "python_foundation/04_loops_and_conditionals.ipynb" %}}


Open the notebook named ``05_functions.ipynb``.

{{< figure src="/images/python_foundation/coordinate_systems.png" alt="View Presentation" width="400" link="https://docs.google.com/presentation/d/1fFCOHSEPnGamcymzTZGE3Sc9lMJGo4tQ063leEyZMU8/edit?usp=sharing" >}}

[Google Slides &#8599;](https://docs.google.com/presentation/d/1fFCOHSEPnGamcymzTZGE3Sc9lMJGo4tQ063leEyZMU8/edit?usp=sharing) [PDF &#8599;](https://github.com/spatialthoughts/courses/releases/download/presentations/Python_Foundation_for_Spatial_Analysis_Coordinate_Systems.pdf)

----

{{% notebook "python_foundation/05_functions.ipynb" %}}


Open the notebook named ``06_standard_library.ipynb``.

----

{{% notebook "python_foundation/06_standard_library.ipynb" %}}


Open the notebook named ``07_third_party_modules.ipynb``.

----

{{% notebook "python_foundation/07_third_party_modules.ipynb" %}}


Open the notebook named ``08_using_web_apis.ipynb``.

----

{{% notebook "python_foundation/08_using_web_apis.ipynb" %}}


Open the notebook named ``assignment.ipynb``.

----

{{% notebook "python_foundation/assignment.ipynb" %}}


----


----

Open the notebook named ``common_errors.ipynb``.

----

{{% notebook "python_foundation/common_errors.ipynb" %}}

----


Open the notebook named ``09_reading_files.ipynb``.

----

{{% notebook "python_foundation/09_reading_files.ipynb" %}}


Open the notebook named ``10_reading_csv_files.ipynb``.

----

{{% notebook "python_foundation/10_reading_csv_files.ipynb" %}}


Open the notebook named ``11_working_with_pandas.ipynb``.

{{< figure src="/images/python_foundation/pandas_geopandas.png" alt="View Presentation" width="400" link="https://docs.google.com/presentation/d/1fyNe15yhbMq_435yaHRZefKzos4Vpyf54mqNfhC_flQ/edit?usp=sharing" >}}

[Google Slides &#8599;](https://docs.google.com/presentation/d/1fyNe15yhbMq_435yaHRZefKzos4Vpyf54mqNfhC_flQ/edit?usp=sharing) [PDF &#8599;](https://github.com/spatialthoughts/courses/releases/download/presentations/Python_Foundation_for_Spatial_Analysis_Pandas_GeoPandas.pdf)

----

{{% notebook "python_foundation/11_working_with_pandas.ipynb" %}}


Open the notebook named ``12_working_with_geopandas.ipynb``.

----

{{% notebook "python_foundation/12_working_with_geopandas.ipynb" %}}


Open the notebook named ``13_creating_spatial_data.ipynb``.

----

{{% notebook "python_foundation/13_creating_spatial_data.ipynb" %}}


Open the notebook named ``14_introduction_to_numpy.ipynb``.

{{< figure src="/images/python_foundation/numpy_xarray.png" alt="View Presentation" width="400" link="https://docs.google.com/presentation/d/1nBvuv9-Qa90RmNCOyLxl0kj9sBIs4QQ3O7ytZccu-Y4/edit?usp=sharing" >}}

[Google Slides &#8599;](https://docs.google.com/presentation/d/1nBvuv9-Qa90RmNCOyLxl0kj9sBIs4QQ3O7ytZccu-Y4/edit?usp=sharing) [PDF &#8599;](https://github.com/spatialthoughts/courses/releases/download/presentations/Python_Foundation_for_Spatial_Analysis_NumPy_XArray.pdf)

----

{{% notebook "python_foundation/14_introduction_to_numpy.ipynb" %}}


Open the notebook named ``15_working_with_rioxarray.ipynb``.

----

{{% notebook "python_foundation/15_working_with_rioxarray.ipynb" %}}


# Writing Standalone Python Scripts


So far we have used Jupyter Notebooks to write and execute Python code. A notebook is a great choice to interactively explore, visualize and document workflows. But they are not suited for writing scripts for automation. If you have tasks that are long running or want to execute certain tasks on a schedule, you have to write scripts in a standalone `.py` file and run it from a Terminal or Console.

## Get a Text Editor

Any kind of software development requires a good text editor. If you already have a favorite text editor or an IDE (Integrated Development Environment), you may use it for this course. We recommend Visual Studio Code (VS Code) editor for this class which can work with both text files and Jupyter Notebooks and has in-editor support for AI-Assisted coding.

Follow our step-by-step [Visual Studio Code Installation Guide](https://courses.spatialthoughts.com/install-vscode.html) to install and configure VS Code on your system. Make sure to install the extensions and complete the steps to set VS Code as your default editor.

## Configuring the Environment

Before we start writing scripts, we will configure VS Code to use the `python_foundation` environment we created earlier. We will also verify the setup by running one of the course notebooks from within VS Code.

1. Launch VS Code. From the *Welcome* screen, click *Open Folder...* and browse to the data package directory `python_foundation`. Click *Select Folder*.

![](images/python_foundation/editor1.png)

2. VS Code opens new folders in *Restricted Mode*. Since these are the files you downloaded for this course, we can remove this restriction. Click *Manage* at the top and click **Trust** in the *Workspace Trust* dialog to enable all features.

![](images/python_foundation/editor2.png)

3. You will see the contents of the data package in the *Explorer* panel. Click on `00_hello_world.ipynb` to open the notebook. Click *Run* on the first cell and you will be prompted to choose a kernel. Click on *Python Environments...*.

![](images/python_foundation/editor3.png)

4. You will see a list of Python environments available on your system. Select the `python_foundation` environment.

![](images/python_foundation/editor4.png)

5. The selected environment will now be displayed in the top-right corner. Click the *Run* button next to the code cell. If you see the output `Hello World!`, your editor is configured correctly.

![](images/python_foundation/editor5.png)


## Writing a Script

1. In Visual Studio Code editor, click the *New File...* button next to the `python_foundation` folder.

![](images/python_foundation/script1.png)

2. Enter the name of the file as `get_distance.py`. Make sure that there is no `.txt` extension at the end. 

![](images/python_foundation/script2.png)

3. Once the new file is created, it will open in the editor. Copy the following code and paste it. Enter *Ctrl+S* to save the file. The new file will be saved in the folder.

{{< code-file "python_foundation/get_distance.py" python >}}

![](images/python_foundation/script3.png)

## Executing a Script

1, *(Windows users)* Search for Anaconda Powershell Prompt in the Start Menu and launch it. *(Mac/Linux users)*: Open a Terminal window.  Enter the command below and press *Enter* to activate your environment.

```
conda activate python_foundation
```

![](images/python_foundation/execute1.png)

2. Navigate to the directory containing the script using the `cd` (*change directory*) command. You can enter the first few letters of the folder and use the *Tab* key to auto-complete the path. Once you are inside the `python_foundation` folder, run the `ls` (*list files*) command. Make sure the newly created `get_distance.py` file exists in the directory.

**Windows**
```
cd Downloads\python_foundation
```

**Mac/Linux**
```
cd Downloads/python_foundation
```

![](images/python_foundation/execute2.png)

3. Run the script using the `python` command. The script will run and print the distance.

```
python get_distance.py
```

{{< callout "info" >}}
On some Windows systems, you may get a Powershell `UnauthorizedAccess` error. Run this command and restart the terminal to fix it.
{{< /callout >}}

```
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

![](images/python_foundation/execute3.png)

4. Instead of opening a separate Terminal window to execute Python scripts, you can use the integrated Terminal in Visual Studio Code. Before running a script, make sure you have selected the correct Python interpreter. Click the bottom right corner of your editor for setting the *Python interpreter* and select the `python_foundation` conda environment.

![](images/python_foundation/execute4.png)

5. Next, open the `get_distance.py` script and click the *Run Python File* button. A new Terminal panel will open which will activate the `python_foundation` environment and execute the script.


![](images/python_foundation/execute5.png)


# What next?

To achieve mastery in programming, you need to practice writing code and solve many diverse type of problems. I strongly recommend picking up a project and implementing it in Python to improve your skills. You can also take other courses to learn aspects of Python and spatial data processing.

## Do a Project

An ideal project is something that is both critical to your work and also interesting to you. We encourage you to pick a project in your domain that helps you automate a workflow or solves a problem otherwise not possible.

You may want to check out this [Awesome Geospatial](https://github.com/sacridini/Awesome-Geospatial/blob/master/README.md#python) that has a curated list of geospatial Python packages that you can use for your project.


### Example Projects

Below are some projects that our previous participants worked on. These are good examples of what complete beginners can achieve after completing this course. Use these as inspiration to come up with your own project and start working on it!

* [Data-driven Framework for Quantifying Helicopter Demand](https://colab.research.google.com/github/SiloSolutionist/Abitibi-QC-Heli-Risk-Analysis/blob/main/Abitibi_QC_Heli_Logistics_Risk_Analysis.ipynb) by Kayla Helt
* [Karnataka Assembly Election Dashboard](https://karnatakaassemblyresultsdashboard.netlify.app/) by Srinidhi HV
* [Geocoding Addresses from a spreadsheet](https://colab.research.google.com/github/KlausAgerskov/Python_geocode_internships/blob/master/klaus_danish_geocode_final.ipynb) by Klaus Agerskov
* [Retrieving and visualizing data from OpenStreetMap](https://colab.research.google.com/github/luicarboni/My_Projects/blob/master/Starting_with_OSMnx.ipynb) by Luigi Carboni
* [Route Optimization](https://colab.research.google.com/github/amitkb3/python_spatial_analysis_final_project/blob/master/PythonSpatialAnalysisCourse_FinalProject.ipynb) by Amit Bothra
* [Unsupervised Clustering of industrial locations](https://github.com/AshishA2812/Python_Spatial_Project1/blob/master/DBscan%20clustering_AshishA.ipynb) by Ashish Andhale
* [Mapping VIIRS Active Fires in South America](https://nbviewer.jupyter.org/github/acoiman/mapping_wildfires/blob/master/mapping_wildfires.ipynb) by Abraham Coiman
* [Analyzing Music using Spotify API](https://colab.research.google.com/github/deepikajpsharma/Spotify/blob/main/Spotify%20data%20analysis.ipynb) by Deepika Sharma
* [Analyzing Primate Distribution in Protected Areas](https://github.com/ulfboge/galago-wdpa/tree/main) by Johan Karlsson
* [Finding Solar Sites from OpenStreetMap](https://colab.research.google.com/github/cosmith57/Python-Foundations-for-Spatial-Analysis/blob/main/Colby_Smith_PFSA.ipynb) by Colby Smith
* [Saline System Visualizer](https://colab.research.google.com/github/valegio/saline_map/blob/main/saline_map.ipynb) by Valentina Giovanetti


### Project Ideas

If you do not have a project of your own, here are some recommendation for projects that are a good fit for beginners, but are still challenging to help you become proficient. You can try to work on as many of the following problems as you like.

- **Geo-processing**: I have several intermediate level geoprocessing tutorials that use QGIS. You can take any of the following tutorials and implement it using libraries such as *geopandas* and *rioxarray*.
    - [Performing Table Joins](https://www.qgistutorials.com/en/docs/3/performing_table_joins.html) 
    - [Performing Spatial Joins](https://www.qgistutorials.com/en/docs/3/performing_spatial_joins.html) 
    - [Nearest Neighbor Analysis](https://www.qgistutorials.com/en/docs/3/nearest_neighbor_analysis.html)
    - [Sampling Raster Data using Points or Polygons](https://www.qgistutorials.com/en/docs/3/sampling_raster_data.html)
- **Network Analysis**: Use the [osmnx package](https://github.com/gboeing/osmnx) to do network analysis with OpenStreetMap data and Python. Start by looking at [examples](https://github.com/gboeing/osmnx-examples/tree/master/notebooks)
- **Visualization and Interactive Mapping**: Use the plotting library [geoplot](https://residentmario.github.io/geoplot/index.html) or mapping library [folium](https://python-visualization.github.io/folium/) to create an interactive map. See this [example](https://medium.com/analytics-vidhya/interactive-choropleth-map-in-python-using-folium-4e1479d9e568)
- **Text Processing using LLMs**: Use Large-Language Models to process text and build applications. See our tutorial [Natural Language Processing using OpenAI API](https://www.geopythontutorials.com/notebooks/openai_mapping_news_articles.html) for mapping news articles.
- **Image Segmentation**: [Segment Geospatial](https://samgeo.gishub.org/) is a Python package to extract features from satellite imagery. Use this to extract objects from satellite or drone imagery. See our tutorials for [Extracting Farm Boundaries](https://www.geopythontutorials.com/notebooks/samgeo_farm_boundary_extraction.html) and [Detecting Mine Perimeter](https://www.geopythontutorials.com/notebooks/samgeo_mine_perimeter_detection.html).


## Keep Learning

Here are some recommendations for courses and tutorials you could  do after you have completed this course.

* Spatial Thoughts' [Geospatial Python Tutorials](https://www.geopythontutorials.com/) covering step-by-step tutorials for GeoPandas, XArray and more.
* Spatial Thoughts' Intermediate Python course [Mapping and Data Visualization with Python](https://spatialthoughts.com/courses/python-dataviz/)
* University of Helsinki's Free [Geo-Python Course](https://geo-python-site.readthedocs.io/en/latest/)
* University of Helsinki's Free [Automating GIS Processes Course](https://autogis-site.readthedocs.io/en/latest/)
* Kaggle's Free [Python Courses](https://www.kaggle.com/learn), including [Geospatial Analysis](https://www.kaggle.com/learn/geospatial-analysis)
* Allen Downey's Free [Elements of Data Science Course](https://allendowney.github.io/ElementsOfDataScience/)
* [Doing Geospatial in Python](https://geopython.github.io/geopython-workshop/) online workshop. Covers some more geospatial libraries, with a focus on OGC services and metadata.
* Andrew Ng's [ChatGPT Prompt Engineering for Developers](https://www.deeplearning.ai/short-courses/chatgpt-prompt-engineering-for-developers/) that teaches how to use OpenAI API for building applications.



# Data Credits
* [World Cities Database](https://simplemaps.com/data/world-cities): Basic database. Copyright SimpleMaps.com 2010-2020
* [Geonames](https://www.geonames.org) places database for USA, Canada and Mexico
* Karnataka Admin Boundaries: Downloaded from [Datameet Spatial Data repository](https://github.com/datameet/maps/tree/master/States).
* OpenStreetMap (osm) data layers: Data/Maps Copyright 2019 Geofabrik GmbH and OpenStreetMap Contributors. [OSM India free extract](https://download.geofabrik.de/asia/india.html) downloaded from Geofabrik.
* Bangalore Sentinel-2 Imagery. Downloaded from [Copernicus Open Access Hub](https://scihub.copernicus.eu/). Copyright European Space Agency - ESA.
* NASA Shuttle Radar Topography Mission (SRTM) Elevation Dataset. Downloaded from [30m SRTM Tile Downloader](https://dwtkns.com/srtm30m/]).


# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
This course material is licensed under a [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You are free to re-use and adapt the material but are required to give appropriate credit to the original author as below:

*Python Foundation for Spatial Analysis Course* by Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)

&copy; 2023 Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)

***

**This course is offered as an instructor-led online class. Visit [Spatial Thoughts](https://spatialthoughts.com/events/) to know details of upcoming sessions.**
{{< /intro-media >}}

