---
title: "Cloud Native Remote Sensing with Python (Full Course)"
tocDepth: 2
description: "A structured introduction to XArray, DuckDB, STAC and Dask for cloud-based remote sensing applications."
comments: true
---





# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=o9jPS2Z_q3U" >}}
This is an intermediate-level course that covers tools and techniques for working with climate and earth observation datasets using modern cloud-native approach. With the growing ecosystem of cloud native data formats, open data catalogs and powerful open-source packages - remote sensing practitioners are now able to adopt open and vendor agnostic cloud-based data processing workflows. This class will cover how to implement these workflows using Python-based tooling with hands-on examples. 

We will be using Google Colab as the main cloud-based environment for executing the notebooks in this course.
[Google Colab](https://research.google.com/colaboratory/faq.html) provides a cloud-hosted Jupyter notebook environment. The notebooks in this course can be accessed by clicking on the **Open in Colab** buttons at the beginning of each section.
{{< /intro-media >}}

# Get the Course Videos

The course is accompanied by a set of videos covering the all the modules. These videos are recorded from our live instructor-led classes and are edited to make them easier to consume for self-study. We have 2 versions of the videos:

## YouTube

We have created a YouTube Playlist with separate videos for each section and exercise to enable effective online-learning. [Access the YouTube Playlist &#8599;](https://youtube.com/playlist?list=PLJ6KzdqIbJJw&si=djahKMSn-7EzxKBM)

## Vimeo

We are also making the module videos available on Vimeo. These videos can be downloaded for offline learning. [Access the Vimeo Playlist &#8599;](https://vimeo.com/showcase/12427471?share=copy&fl=sm&fe=fe)

# Get the Presentations

The presentations used in this course are available as Google Slides and PDF.

- Introduction and Course Overview: [Google Slides](https://docs.google.com/presentation/d/1YhT8OdrOm0JkkoTJ-eyQC89V2q6QiFXpA_57QW6caec/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Introduction_and_Course_Overview.pdf)
- Cloud Native Geospatial Basics: [Google Slides](https://docs.google.com/presentation/d/1FPQ4ZQVqTXW5hQ2FVZG9knwZNDnR3aUoeJvpUOoRC6Y/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Cloud_Native_Geospatial_Basics.pdf)
- Remote Sensing Fundamentals: [Google Slides](https://docs.google.com/presentation/d/1_LlMfxZ54QESEb0iKpclYWLqruzGXVW_d3w9q5epenA/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Remote_Sensing_Fundamentals.pdf)
- Computation and Data Processing: [Google Slides](https://docs.google.com/presentation/d/1rC3wh7hqZzWRmb5AP7hlteCJf3KbS5fL7csndGE7bNo/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Computation_and_Data_Processing.pdf)
- Machine Learning and AI: [Google Slides](https://docs.google.com/presentation/d/1AHlQq75wm3G5H-KRDhnaAdjtfmVW1Gbm3tBQLCBx2Uk/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Machine_Learning_and_AI.pdf)
- Project - Extracting NDVI Time-Series for Multiple Field Boundaries: [Google Slides](https://docs.google.com/presentation/d/1kdT86-8108MwHW34D5QqI-Id4Bn2pPmceDkvDjOcuTM/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Project_Extracting_NDVI_Time_Series.pdf)
- Project - Creating a STAC Catalog: [Google Slides](https://docs.google.com/presentation/d/1MAd_iGp3uaPvB28DwRLBBnSDdF2bV9PTZzF4T0ohXfo/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Project_Creating_a_STAC_Catalog.pdf)
- Project - Flood Mapping with Sentinel-1: [Google Slides](https://docs.google.com/presentation/d/1TUnM4Dr4vSktY4g12KyHTE8GEEzGKrCK_lKd9lplkpg/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Cloud_Native_Remote_Sensing_with_Python_Project_Flood_Mapping.pdf)

# Installation and Preparation

## Complete the Class Pre-Work

This class needs about 2-hours of pre-work. Please watch the following videos to get a good understanding of remote sensing and cloud native geospatial. 

* [Introduction to Remote Sensing](https://www.youtube.com/watch?v=xAyNu9HbK8s): This video introduces the remote sensing concepts, terminology and techniques. Take [Quiz-1](https://forms.gle/5WspCRrtCTL6gqL5A) after you watch the video.
* [Introduction to Cloud Native Geospatial](https://www.youtube.com/watch?v=Q488KkRVaSA): This video introduces the concepts of cloud-native geospatial and gives you an overview of the open-source ecosystem. Take [Quiz-2](https://forms.gle/bCCdugupywMQ1D1R7) after you watch the video.

## Install Conda and Set up an Environment

All the notebooks in this course are structured so they can be run in any Jupyter-based notebook environment.  To run the notebooks on your own machine, we first create a new conda environment and install the required packages

Follow our step-by-step [Conda Installation Guide](install-conda.html) to install Miniconda for your operating system. Once you have a working conda installation, follow the steps below.

1. *(Windows users)*, search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Run the following commands to create a fresh environment.

```bash
conda create --name python_remote_sensing -y
```

2. Once created, make sure to activate it before installing anything.

```bash
conda activate python_remote_sensing
```

3. Now your environment is ready. We will install the required packages from `conda-forge`. Copy/paste the platform-appropriate code from below.

*Windows Users*

```bash
conda install -c conda-forge -y `
  botocore bottleneck coiled dask dask-labextension distributed duckdb earthengine-api `
  exactextract geopandas google-cloud-storage icechunk jupyterlab jupyter-server-proxy lonboard `
  matplotlib netcdf4 numpy odc-algo odc-stac omnicloudmask openpyxl pandas `
  pcodec planetary-computer pyproj pystac-client python-graphviz rioxarray `
  scikit-learn xarray xarray-spatial xee xvec
```

*Mac/Linux Users*

```bash
conda install -c conda-forge -y \
  botocore bottleneck coiled dask dask-labextension distributed duckdb earthengine-api \
  exactextract geopandas google-cloud-storage icechunk jupyterlab jupyter-server-proxy lonboard \
  matplotlib netcdf4 numpy odc-algo odc-stac omnicloudmask openpyxl pandas \
  pcodec planetary-computer pyproj pystac-client python-graphviz rioxarray \
  scikit-learn xarray xarray-spatial xee xvec
```

4. Some packages are not available on conda-forge, so we install them from PyPI using `pip`.

*Windows/Mac/Linux Users*

```bash
conda install -c conda-forge -y pip
pip install aef-loader xrscipy
```

Your local development environment is now ready.


## Install Visual Studio Code

We recommend Visual Studio Code (VS Code) editor for this course. 

Follow our step-by-step [Visual Studio Code Installation Guide](install-vscode.html) to install and configure VS Code on your system. Make sure to complete the steps to set VS Code as your default editor.

# Development Tools

## Introduction to Google Colab

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/00_hello_colab.ipynb" >}}


{{% notebook "python_remote_sensing/00_hello_colab.ipynb" %}}

## Introduction to GeoLibre

[GeoLibre](https://geolibre.app/) is an open-source cloud-native GIS platform that supports loading and visualizing a wide-variety of cloud-native geospatial data formats. It is well suited for cloud-native data work - exploring large datasets, collecting training samples, interactively visualizing outputs and more. 

We will be using the [GeoLibre Viewer](https://viewer.geolibre.app/) in this course. Let's take a quick tour to get familiar with the interface and the capabilities.

1. Visit [https://viewer.geolibre.app/](https://viewer.geolibre.app/) to open the GeoLibre Viewer. Select the *Advanced* interface.

![](images/python_remote_sensing/geolibre1.png)

2. The viewer is a static web app that runs on your browser.

![](images/python_remote_sensing/geolibre2.png)

3. GeoLibre can load data from your local machine as well as cloud locations. Let's load a vector layer. Go to **Add Data &rarr; Vector Layer**.

![](images/python_remote_sensing/geolibre3.png)

4. In the *Add Vector Data* panel, click the *Drop file or click to browse* button. Locate the `capitals.gpkg` we downloaded in the previous section and click *Open*. A new layer `capitals` will be added to the viewer. Close the panel.

![](images/python_remote_sensing/geolibre4.png)

5. Let's add a raster layer next. Go to **Add Data &rarr; Raster Layer**. We will load a large Cloud Optimized GeoTiff (COG) of the VIIRS Nighttiem Lights dataset hosted in a cloud bucket. Paste the following URL and click *Load*.

```
https://storage.googleapis.com/spatialthoughts-public-data/ntl/viirs/viirs_ntl_2021_global.tif
```

![](images/python_remote_sensing/geolibre5.png)

6. A new layer `viirs_ntl_2021_global.tif` will be added. You can change the default colormap to any other colormap of your choice and adjust the visualization settings. You can also insepct the pixel values by first enabling the *Inspect* button and then clicking on the map. When you are done, close the panel.

![](images/python_remote_sensing/geolibre6.png)

7. GeoLibre comes with many plugins that extend its core functionality. We will add a basemap layer next. Go to **Plugins &rarr; Basemaps &rarr; Activate**.

![](images/python_remote_sensing/geolibre7.png)

8. Select the **Google Satellite** basemap and it will be added to the viewer. Adjust the *Opacity* slider to see the layer below.

![](images/python_remote_sensing/geolibre8.png)

In this course, we will also use GeoLibre for collecting samples for supervised classification. Detailed workflow for data creation is explained in Module 4.

## AI Coding Agents

### Google Gemini in Colab

We recommend using the built-in Gemini integration in Google Colab for writing, modifying and updating code in the provided notebooks.

![](images/python_remote_sensing/gemini_colab.png)

### Claude Code

[Claude Code](https://code.claude.com/docs/en/vs-code) is an AI coding agent that can write, run and debug notebooks on your own computer. This approach is recommended when creating new notebooks or working on more complex updates. We will now learn how to set it up in VS Code and use it to create a new notebook.

{{< callout "info" >}}
Note: You will need a Claude Pro subscription (or higher) to use Claude Code. See [Claude Pricing](https://claude.com/pricing) for the available plans.
{{< /callout >}}

Before you begin, make sure you have [set up your conda environment](#install-conda-and-set-up-an-environment) and [installed VS Code](#install-visual-studio-code).

1. Launch VS Code. Go to **File &rarr; Open Folder...** and select your project folder. Here we are using the `python_remote_sensing` folder, which has an `aoi.geojson` file in the `data` subfolder. Click the *Extensions* button on the left-hand panel. Search for **claude** and select the **Claude Code for VS Code** extension by *Anthropic*. Click *Install*.

![](images/python_remote_sensing/claude1.png)

2. Once installed, click the *Toggle Chat* button at the top and select the *Claude Code* tab. You will be prompted to confirm whether you trust the files in this folder. Claude Code can read, edit and run files in your project folder, so it asks for your permission first. Click *Trust Folder* to continue. You will be asked *How do you want to sign in?*. Click *Claude.ai Subscription* and complete the sign-in in your browser.

![](images/python_remote_sensing/claude2.png)

3. We have provided the [cloud-native-remote-sensing](https://github.com/spatialthoughts/spatialthoughts-ai-skills/) skill that captures the best-practices and workflows taught in this course. Enter the following prompt to install it. Approve any permissions it may need. Once finished, you will see the `SKILL.md` file in the `.claude/skills/cloud-native-remote-sensing` folder. A project skill is available only in the current project folder, so you will need to repeat this step for other projects.

```
Install the cloud-native-remote-sensing skill as a project skill from
https://github.com/spatialthoughts/spatialthoughts-ai-skills/
```

![](images/python_remote_sensing/claude3.png)

4. You can use the skill by typing `/` followed by the skill name and describing what you want to do. Let's use it to create a new notebook. Enter the following prompt. Claude Code will follow the instructions in the skill to write the notebook, and you will see the new `landsat_composite.ipynb` file in the *Explorer* panel.

```
/cloud-native-remote-sensing Create a new notebook landsat_composite.ipynb
that loads Landsat images for the year 2025 and creates a median composite
for the region in data/aoi.geojson
```

{{< callout "info" >}}
Tip: If the skill is not recognized, run the command `/reload-skills` first.
{{< /callout >}}

![](images/python_remote_sensing/claude4.png)

If you want to create a different notebook, start your prompt with the skill name and specify the dataset, the time period, the region and the output you need.


# Module 1: Introduction to Cloud Native Geospatial Tools

{{< intro-media image="/images/python_remote_sensing/cng_tools.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1FPQ4ZQVqTXW5hQ2FVZG9knwZNDnR3aUoeJvpUOoRC6Y/edit?usp=sharing" >}}

{{< /intro-media >}}

## 1.1 XArray Basics

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_01/01_xarray_basics.ipynb" >}}


{{% notebook "python_remote_sensing/module_01/01_xarray_basics.ipynb" %}}

## 1.2 STAC and Dask Basics

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_01/02_stac_dask_basics.ipynb" >}}


{{% notebook "python_remote_sensing/module_01/02_stac_dask_basics.ipynb" %}}

## 1.3 DuckDB Basics

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_01/03_duckdb_basics.ipynb" >}}


{{% notebook "python_remote_sensing/module_01/03_duckdb_basics.ipynb" %}}

## 1.4 Creating a Median Composite

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_01/04_median_composite.ipynb" >}}


{{% notebook "python_remote_sensing/module_01/04_median_composite.ipynb" %}}

## Assignment 1

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_01/assignment1.ipynb" >}}


{{% notebook "python_remote_sensing/module_01/assignment1.ipynb" %}}


# Module 2: Remote Sensing Fundamentals

{{< intro-media image="/images/python_remote_sensing/remote_sensing.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1_LlMfxZ54QESEb0iKpclYWLqruzGXVW_d3w9q5epenA/edit?usp=sharing" >}}

{{< /intro-media >}}

## 2.1 Calculating Spectral Indices

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_02/01_calculating_indices.ipynb" >}}


{{% notebook "python_remote_sensing/module_02/01_calculating_indices.ipynb" %}}

## 2.2 Masking Clouds

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_02/02_masking_clouds.ipynb" >}}


{{% notebook "python_remote_sensing/module_02/02_masking_clouds.ipynb" %}}

## 2.3 Extracting and Processing Time-Series

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_02/03_extracting_time_series.ipynb" >}}


{{% notebook "python_remote_sensing/module_02/03_extracting_time_series.ipynb" %}}

## Assignment 2

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_02/assignment2.ipynb" >}}


{{% notebook "python_remote_sensing/module_02/assignment2.ipynb" %}}


# Module 3: Computation and Data Processing

{{< intro-media image="/images/python_remote_sensing/computation.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1rC3wh7hqZzWRmb5AP7hlteCJf3KbS5fL7csndGE7bNo/edit?usp=sharing" >}}

{{< /intro-media >}}

## 3.1 Working with Landcover Data

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_03/01_working_with_landcover.ipynb" >}}


{{% notebook "python_remote_sensing/module_03/01_working_with_landcover.ipynb" %}}

## 3.2 Analyzing Landcover Change

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_03/02_analyzing_landcover_change.ipynb" >}}


{{% notebook "python_remote_sensing/module_03/02_analyzing_landcover_change.ipynb" %}}


## 3.3 Computing Zonal Statistics

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_03/03_zonal_statistics.ipynb" >}}


{{% notebook "python_remote_sensing/module_03/03_zonal_statistics.ipynb" %}}

## 3.4 Interoperability with Google Earth Engine

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_03/04_working_with_xee.ipynb" >}}


{{% notebook "python_remote_sensing/module_03/04_working_with_xee.ipynb" %}}

# Module 4: Machine Learning and AI

{{< intro-media image="/images/python_remote_sensing/machine_learning.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1AHlQq75wm3G5H-KRDhnaAdjtfmVW1Gbm3tBQLCBx2Uk/edit?usp=sharing" >}}

{{< /intro-media >}}

## 4.1 Preparing Data for Machine Learning

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_04/01_preparing_composites.ipynb" >}}


{{% notebook "python_remote_sensing/module_04/01_preparing_composites.ipynb" %}}

## 4.2 Unsupervised Classification

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_04/02_unsupervised_classification.ipynb" >}}


{{% notebook "python_remote_sensing/module_04/02_unsupervised_classification.ipynb" %}}

## 4.3 Collecting Training Samples

For training a supervised classification model, we need to collect training samples with labels. We will be using visual interpretation of the Sentinel-2 composite image created in the [previous section](#preparing-data-for-machine-learning) to mark locations and label them with appropriate landcover class.

<table style="border-collapse: collapse;">
<tr><th style="border: 1px solid black; padding: 6px;">Class</th><th style="border: 1px solid black; padding: 6px;">Description</th><th style="border: 1px solid black; padding: 6px;">Value</th><th style="border: 1px solid black; padding: 6px;">Color</th></tr>
<tr><td style="border: 1px solid black; padding: 6px;">urban</td><td style="border: 1px solid black; padding: 6px;">All built surfaces - buildings, bridges, roads etc.</td><td style="border: 1px solid black; padding: 6px;">0</td><td style="border: 1px solid black; padding: 6px;">#cc6d8f</td></tr>
<tr><td style="border: 1px solid black; padding: 6px;">bare</td><td style="border: 1px solid black; padding: 6px;">All bare surfaces - exposed soil, sand, rock etc.</td><td style="border: 1px solid black; padding: 6px;">1</td><td style="border: 1px solid black; padding: 6px;">#ffc107</td></tr>
<tr><td style="border: 1px solid black; padding: 6px;">water</td><td style="border: 1px solid black; padding: 6px;">All surface water - lake, ponds, rivers, ocean etc.</td><td style="border: 1px solid black; padding: 6px;">2</td><td style="border: 1px solid black; padding: 6px;">#1e88e5</td></tr>
<tr><td style="border: 1px solid black; padding: 6px;">vegetation</td><td style="border: 1px solid black; padding: 6px;">All types of vegetation - trees, crops, grass etc.</td><td style="border: 1px solid black; padding: 6px;">3</td><td style="border: 1px solid black; padding: 6px;">#004d40</td></tr>
</table>

<br>

We will use the [GeoLibre Web](https://web.geolibre.app/) for training data collection.

1. Open [GeoLibre Web](https://web.geolibre.app/). Go to **Add Data &rarr; Raster Layer**.

![](images/python_remote_sensing/gcp1.png)

2. Browse to the downloaded `multiband_composite.tif` created in the previous section and select *Open*.

![](images/python_remote_sensing/gcp2.png)

3. This will be the reference image for the sample collection. Next go to **Controls &rarr; Field Collection...**.

![](images/python_remote_sensing/gcp3.png)

4. Enter the *Layer name* as `gcps`. Add a field named `landcover` and select `Number` type. Check the `Required` box and click *Create layer*.

![](images/python_remote_sensing/gcp4.png)
{width="50%"}

5. Now the layer is ready. Click on the *Pick on map* button. Zoom to a location on the map and click on a point you want to add.

![](images/python_remote_sensing/gcp5.png)
{width="50%"}

6. Enter the *landcover* value for the location and click *Save point*.

![](images/python_remote_sensing/gcp6.png)
{width="50%"}

7. Collect approximately 5-10 samples for each class - ensuring good spatial distribution across your region of interest. If you need to edit or delete a point, you can use the *GeoEditor* plugin. Go to **Plugins &rarr; GeoEditor &rarr; Activate**.

![](images/python_remote_sensing/gcp7.png)

8. Toggle the editing mode by clicking on the layer menu for the `gcps` layer and selecting *Edit geometry*.

![](images/python_remote_sensing/gcp8.png)

9. Select the *Delete* button from the GeoEditor and click on the point you want to delete. Similarly, you may use the *Drag* button to move the point. Click *Save* once you are done editing.

![](images/python_remote_sensing/gcp9.png)

10. Once you are done with sample collection, select on the layer menu for the `gcps` layer and go to **Export &rarr; GeoJSON**. Save the resulting file as `gcps.geojson`. 

![](images/python_remote_sensing/gcp10.png)

Upload this file to your Google Drive in the data folder so we can use it in our next notebook.


## 4.4 Supervised Classification

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_04/03_supervised_classification.ipynb" >}}

{{% notebook "python_remote_sensing/module_04/03_supervised_classification.ipynb" %}}

## 4.5 Supervised Classification with AEF Embeddings

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_04/04_supervised_classification_embeddings.ipynb" >}}

{{% notebook "python_remote_sensing/module_04/04_supervised_classification_embeddings.ipynb" %}}

## Assignment 3

Choose a city of your choice and create a land use land cover classification using supervised classification techniques. You may use the multiband composite bands or embeddings as features. Iteratively improve your classification by adding/removing training samples, tuning the model parameters and post processing the results.


# Module 5: Computation Environments

This section demonstrates how the same processing can be done in different computing environments.

We will take a notebook and run it on different computing platforms.

- Run on your own local machine with JupyterLab
- Run on your own local machine with Visual Studio Code
- Run on a Google Cloud Runtime with Google Colab

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_05/cloudfree_s2_composite.ipynb" >}}

## 5.1 JupyterLab

[JupyterLab](https://jupyterlab.readthedocs.io/en/stable/getting_started/overview.html) is a free and open-source application for working with Jupyter notebooks. It runs on your own computer and opens in your web browser, with a file browser, notebook editor and terminal in a single interface. The notebooks work the same way as they do in Google Colab, but the code runs on your machine using the packages from your conda environment and can directly read and write files on your computer. We will now learn how to run a notebook in JupyterLab.

Please following our [Install Conda and Set up an Environment](#install-conda-and-set-up-an-environment) instructions to install and configure your system. Once you have a working conda environment, you can use it to run the notebook.

1. Open the notebook in Google Colab {{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_05/cloudfree_s2_composite.ipynb" "inline" >}}. Go to **File &rarr; Download &rarr; Download .ipynb** and download the notebook to your computer. Save the file in a folder of your choice. We recommend saving it to a folder named `python_remote_sensing` on `Desktop`. Download your `aoi.geojson` file and keep it in a subfolder called `data`.

![](images/python_remote_sensing/jupyter1.png)

2. *(Windows users)*, search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Run the following commands to activate your conda environment.

```bash
conda activate python_remote_sensing
```

![](images/python_remote_sensing/jupyter2.png)

3. Launch the *JupyterLab* application using the command below. This will initiate and run a local server in your system and opens in your default browser. 

{{< callout "warning" >}}
Note: Do not close your anaconda prompt after *JupyterLab* opens up. You need to keep it running as long as you want to use JupyterLab.
{{< /callout >}}

```bash
jupyter-lab
```

*Windows* JupyterLab application can browse the files on the **C:** drive by default. If your notebook is on a separate drive, switch to the the drive first. On the command prompt, type the drive letter followed by `:` and press *Enter* to switch to the drive.

```
D:
```
```
jupyter-lab
```

![](images/python_remote_sensing/jupyter3.png)

4. Locate the notebook in JupyterLab and open it. Ensure your `aoi.geojson` is present in a subfolder called `data/`. 

![](images/python_remote_sensing/jupyter4.png)

5. Run the notebook from **Run &rarr; Run All Cells**.

![](images/python_remote_sensing/jupyter5.png)

6. A local Dask cluster will be created on your machine and the data processing will be distributed across workers on all the cores of your CPU. The [Dask JupyterLab Extension](https://github.com/dask/dask-labextension), which we installed in our conda environment, allows you to monitor the processing without leaving JupyterLab. Scroll to the output of the cell that creates the Dask client and click *Launch dashboard in JupyterLab*. The *Task Stream* and *Progress* panels will open next to your notebook. *Task Stream* shows the tasks being run by each worker and *Progress* shows how many tasks of each type are completed.

![](images/python_remote_sensing/jupyter6.png)

7. Once the data processing finishes, the resulting cloudfree composite will be created in the `output/` folder.

{{< callout "info" >}}
You may see some warnings and errors when shutting down the Dask cluster. These are harmless and can be ignored.
{{< /callout >}}

![](images/python_remote_sensing/jupyter7.png)

8. You can now stop the Jupyter server running in the Terminal/Powershell window by pressing the **Ctrl + C**.

![](images/python_remote_sensing/jupyter8.png)


## 5.2 Visual Studio Code

Visual Studio Code (VS Code) has built-in support for Jupyter notebooks, so you can browse your files, run the notebook and monitor the processing from a single application. We will now learn how to run the same notebook in VS Code.

Please follow our [Install Conda and Set up an Environment](#install-conda-and-set-up-an-environment) instructions to install and configure your system. This is the same environment used in the previous section, so you can skip this if you have already created it. Next, follow our [Visual Studio Code Installation Guide](install-vscode.html) to install VS Code. Make sure to complete the [Install Extensions](install-vscode.html#install-extensions) section to install the *Python* and *Jupyter* extensions.

1. If you have already downloaded the notebook in the previous section, you can use the same folder. Otherwise, open the notebook in Google Colab {{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_05/cloudfree_s2_composite.ipynb" "inline" >}}. Go to **File &rarr; Download &rarr; Download .ipynb** and save the notebook in a folder named `python_remote_sensing`. Download your `aoi.geojson` file and keep it in a subfolder called `data`.

![](images/python_remote_sensing/jupyter1.png)

2. Launch VS Code. Go to **File &rarr; Open Folder...** and select the `python_remote_sensing` folder. If you are asked whether you trust the authors of the files in this folder, click *Yes, I trust the authors*.

![](images/python_remote_sensing/vscode1.png)

3. The contents of the folder will be displayed in the *Explorer* panel. Click on the `cloudfree_s2_composite.ipynb` notebook to open it. Before we can run the notebook, we need to tell VS Code which Python environment to use. Click *Select Kernel* at the top-right corner of the notebook.

![](images/python_remote_sensing/vscode2.png)

4. Select *Python Environments...* as the kernel source. In the list of environments that appears next, select the **python_remote_sensing** conda environment.

{{< callout "info" >}}
Tip: If you do not see your environment in the list, restart VS Code and try again.
{{< /callout >}}

![](images/python_remote_sensing/vscode3.png)

5. The name of the selected environment will be displayed at the top-right corner of the notebook. Verify that it shows **python_remote_sensing**. The Python version displayed next to it may be different on your machine.

![](images/python_remote_sensing/vscode4.png)

6. Click *Run All* in the notebook toolbar to run all the cells.

{{< callout "info" >}}
Note: If you have a problem running any of the notebooks, manually select the Python interpreter again. Open the [Command Palette](https://code.visualstudio.com/docs/getstarted/userinterface#_command-palette) by pressing *Ctrl+Shift+P* *(Windows users)* or *Cmd+Shift+P* *(Mac users)*. Search for and run the **Python: Select Interpreter** command, and select the **python_remote_sensing** environment. Once done, run the notebook again.
{{< /callout >}}

![](images/python_remote_sensing/vscode5.png)

7. *(Windows users)*: The notebook creates a local Dask cluster, which starts several Python processes that communicate with each other over the network. You may see a *Windows Security* dialog asking *Do you want to allow public and private networks to access this app?*. Click *Allow*.

![](images/python_remote_sensing/vscode6.png)
{width="50%"}

8. The data processing will be distributed across the workers in the local Dask cluster. You can monitor the progress using the Dask Dashboard without leaving VS Code. Go to **View &rarr; Browser** to open the [integrated browser](https://code.visualstudio.com/docs/debugtest/integrated-browser) and enter the address **http://127.0.0.1:8787/status**. This address is also displayed under *Dashboard* in the output of the cell that creates the Dask client. Once the data processing finishes, the resulting cloudfree composite will be created in the `output/` folder.

{{< callout "info" >}}
Note: The dashboard is available only while the Dask cluster is running. The last cell of the notebook shuts down the cluster, after which the dashboard will stop updating.
{{< /callout >}}

![](images/python_remote_sensing/vscode7.png)


## 5.3 Colab with Google Cloud Runtime

Google Colab offers a seamless way to setup a VM in Google Cloud with a Colab Runtime and use it for executing your Colab Notebooks. This section requires a Google Cloud account. Follow our [Google Cloud Sign-up Guide](google-cloud-sign-up.html) to setup your cloud project.

### Connect to a Cloud Runtime

1. Open the notebook in Google Colab {{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/module_05/cloudfree_s2_composite.ipynb" "inline" >}}. Click the  *Additional connection options* dropdown next to the *Connect* button and select **Connect to Google Cloud Runtime**.

![](images/python_remote_sensing/colab_cloudruntime1.png)
{width="60%"}

2. Select a project in the *Google Cloud project*. If you do not have any VMs available, click *Manage runtimes*.

![](images/python_remote_sensing/colab_cloudruntime2.png)
{width="50%"}

3. This will open the *Colab Enterprise* section in Google Cloud Console. You will be prompted to enable the APIs required for this service. Click on *Enable*.

![](images/python_remote_sensing/colab_cloudruntime3.png)
{width="50%"}

4. Once the APIs are enabled, click on *Runtime templates*.

![](images/python_remote_sensing/colab_cloudruntime4.png)

5. In the *Runtime templates* tab, click on *+ New Template*.

![](images/python_remote_sensing/colab_cloudruntime5.png)

6. Enter a name for your template. For *Region*, select the region closest to your data. Reading data from a nearby region is faster and avoids data transfer costs. For this notebook, the Earth Search Sentinel-2 COGs are hosted in AWS **us-west-2 (Oregon)**, so the closest Google Cloud region is **us-west1 (Oregon)**. You can see all available regions in the [Google Cloud Documentation](https://cloud.google.com/compute/docs/regions-zones#available). Click *Configure compute*.

![](images/python_remote_sensing/colab_cloudruntime6.png)

7. Select the type of machine you need. Higher number of CPU cores will allow more parallel computing and faster processing. You can compare the available machine types and their specifications on the [Compute Engine Pricing](https://cloud.google.com/products/compute/pricing/general-purpose#e2-machine-types) page. Colab Enterprise adds a small management fee on top of the Compute Engine price, as listed on the [Colab Enterprise Pricing](https://cloud.google.com/colab/pricing) page. For example, an **e2-standard-8** machine (8 vCPUs, 32 GB RAM) with the default disks costs approximately USD 0.36 per hour. Once selected, click *Create*.

![](images/python_remote_sensing/colab_cloudruntime7.png)

8. Once the template is created, click on the overflow menu *:* and select *Create runtime*.

![](images/python_remote_sensing/colab_cloudruntime8.png)

9. Confirm the details and click *Create*.

![](images/python_remote_sensing/colab_cloudruntime9.png)
{width="50%"}

10. It will take a few minutes for the new runtime to be created. Wait till the *Status* shows **Healthy**.

![](images/python_remote_sensing/colab_cloudruntime10.png)

11. Switch back to Google Colab. Select the same *Region* that you chose for your runtime template and click the *Refresh* button. Your newly created VM should be listed. Select it and click *Connect*.

![](images/python_remote_sensing/colab_cloudruntime11.png)
{width="50%"}

### Run Your Notebook

Run your notebook as usual. Your analysis will run on the cloud VM.

### Delete the Runtime

If you do not delete the VM after you are done with the analysis, you will incur recurring charges for the compute and storage. It is advisable to delete any Runtimes that you are not using actively.

Once you are done with the analysis, go back to the *Colab Enterprise* section and select *Runtimes*. Click the *:* menu for any Runtime that are running and select *Delete*.

![](images/python_remote_sensing/colab_deleteruntime1.png)

# Guided Projects

Below are step-by-step walk through of implementing real-world projects using cloud native remote sensing. You can continue their learning journey by implementing these projects for their region of interest after the class.

## Project: Extracting NDVI Time-Series for Multiple Field Boundaries

{{< intro-media image="/images/python_remote_sensing/project_ndvi_time_series.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1kdT86-8108MwHW34D5QqI-Id4Bn2pPmceDkvDjOcuTM/edit?usp=sharing" >}}

{{< /intro-media >}}

In this project, you will learn how to set up your notebook for a large-scale data extraction project. We will take 100 field boundaries spanning an entire district and see how we can extract the average NDVI values at each of the fields for the entire year and post-process the results into an analysis-ready output. 

This project is split across 3 notebooks.

- [01. Extract Field Boundaries](#extract-field-boundaries)
- [02. Create a Tiling Grid](#create-a-tiling-grid)
- [03. Extract NDVI Time-Series](#extract-ndvi-time-series)

These are meant to be run sequentially. Each generates an output which is used in the subsequent notebook. You can start from the first notebook below.

We have also provided an alternative workflow in the [03. Extract NDVI Time-Series (GEE)](https://colab.research.google.com/github/spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/ndvi_time_series/03_extract_ndvi_time_series_gee.ipynb) notebook. It shows how the same workflow can be run using the Google Earth Engine Python API. This finishes faster, but uses paid Earth Engine compute.

### 01. Extract Field Boundaries

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/ndvi_time_series/01_extract_field_boundaries.ipynb" >}}

{{% notebook "python_remote_sensing/projects/ndvi_time_series/01_extract_field_boundaries.ipynb" %}}

### 02. Create a Tiling Grid

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/ndvi_time_series/02_create_a_grid.ipynb" >}}

{{% notebook "python_remote_sensing/projects/ndvi_time_series/02_create_a_grid.ipynb" %}}

### 03. Extract NDVI Time-Series

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/ndvi_time_series/03_extract_ndvi_time_series.ipynb" >}}

{{% notebook "python_remote_sensing/projects/ndvi_time_series/03_extract_ndvi_time_series.ipynb" %}}

## Project: Creating a STAC Catalog

{{< intro-media image="/images/python_remote_sensing/project_stac_catalog.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1MAd_iGp3uaPvB28DwRLBBnSDdF2bV9PTZzF4T0ohXfo/edit?usp=sharing" >}}

{{< /intro-media >}}

In this project, you will learn how to publish your own data as a [SpatioTemporal Asset Catalog (STAC)](https://stacspec.org/). We will prepare Cloud-Optimized GeoTIFFs (COGs) for a district from two different sources: canopy height tiles fetched from Google Earth Engine and monthly surface water maps read directly from the JRC cloud storage. We will then describe these files with a static STAC catalog, test it by loading the data into XArray and host it on a Google Cloud Storage bucket so anyone can use it.

This project is split across 3 notebooks.

- [01. Prepare Data](#prepare-data)
- [02. Create a STAC Catalog](#create-a-stac-catalog)
- [03. Upload the STAC Catalog](#upload-the-stac-catalog)

These are meant to be run sequentially. Each generates an output which is used in the subsequent notebook. You can start from the first notebook below.

### 01. Prepare Data

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/create_stac_catalog/01_prepare_data.ipynb" >}}

{{% notebook "python_remote_sensing/projects/create_stac_catalog/01_prepare_data.ipynb" %}}

### 02. Create a STAC Catalog

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/create_stac_catalog/02_create_stac_catalog.ipynb" >}}

{{% notebook "python_remote_sensing/projects/create_stac_catalog/02_create_stac_catalog.ipynb" %}}

### 03. Upload the STAC Catalog

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/create_stac_catalog/03_upload_stac_catalog.ipynb" >}}

{{% notebook "python_remote_sensing/projects/create_stac_catalog/03_upload_stac_catalog.ipynb" %}}


## Project: Flood Mapping with Sentinel-1

{{< intro-media image="/images/python_remote_sensing/project_flood_mapping.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1TUnM4Dr4vSktY4g12KyHTE8GEEzGKrCK_lKd9lplkpg/edit?usp=sharing" >}}

{{< /intro-media >}}

In this project, you will learn how to map flooded areas using Synthetic Aperture Radar (SAR) imagery. Radar can see through clouds, which makes it ideal for mapping floods during the monsoon. We will map the flooded area in the Ernakulam district of Kerala, India during the August 2018 floods using Sentinel-1 images from Microsoft Planetary Computer.

This project is split across multiple notebooks.

- [01. Load Sentinel-1 Data](#load-sentinel-1-data)
- [02. Detect Flooded Regions](#detect-flooded-regions)
- [03. Calculate Flood Impact](#calculate-flood-impact)

These are meant to be run sequentially. Each generates an output which is used in the subsequent notebook. You can start from the first notebook below.

### 01. Load Sentinel-1 Data

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/flood_mapping/01_load_sentinel1_data.ipynb" >}}

{{% notebook "python_remote_sensing/projects/flood_mapping/01_load_sentinel1_data.ipynb" %}}

### 02. Detect Flooded Regions

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/flood_mapping/02_detect_flooded_regions.ipynb" >}}

{{% notebook "python_remote_sensing/projects/flood_mapping/02_detect_flooded_regions.ipynb" %}}

### 03. Calculate Flood Impact

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/projects/flood_mapping/03_calculate_flood_impact.ipynb" >}}

{{% notebook "python_remote_sensing/projects/flood_mapping/03_calculate_flood_impact.ipynb" %}}

# Supplement

## Using Planetary Computer Data Catalog

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/pc_extracting_time_series.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/pc_extracting_time_series.ipynb" %}}

## Creating Pixel Composites

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/creating_pixel_composites.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/creating_pixel_composites.ipynb" %}}


## Downloading Sentinel-2 Cloud Free Mosaics

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/s2_cloudfree_mosaics.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/s2_cloudfree_mosaics.ipynb" %}}

## Extracting Building Heights from GlobalBuildingAtlas

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/extracting_building_heights.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/extracting_building_heights.ipynb" %}}

## Cloud Masking with OmniCloudMask

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/cloud_masking_with_omnicloudmask.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/cloud_masking_with_omnicloudmask.ipynb" %}}

## Cloud Masking with Cloud Score+

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/cloud_masking_with_cloudscoreplus.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/cloud_masking_with_cloudscoreplus.ipynb" %}}

## Working with GLC-FCS30 LandCover Data

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/glc_fcs30d_landcover.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/glc_fcs30d_landcover.ipynb" %}}


## Calculating Zonal Stats for Landcover Area

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/zonal_histogram.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/zonal_histogram.ipynb" %}}


## Supervised Classification with TESSERA Embeddings

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/tessera_supervised_classification.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/tessera_supervised_classification.ipynb" %}}

## Unsupervised Classification with TESSERA Embeddings

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/tessera_unsupervised_classification.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/tessera_unsupervised_classification.ipynb" %}}

## Calculating Radar Vegetation Index (RVI) with Sentinel-1

{{< notebook-links "spatialthoughts/courses/blob/master/code/python_remote_sensing/supplement/s1_calculating_rvi.ipynb" >}}

{{% notebook "python_remote_sensing/supplement/s1_calculating_rvi.ipynb" %}}

## Running Batch Processing Scripts

You may often want to run longer running jobs un-attended on your machine or a remote server. Below is an example of a script that sets up a local dask cluster, queries a STAC catalog, fetches the required data and creates a median composite and shuts down the dask cluster. 

1. Create a new file named `batch_processing.py` with the following content. You can use any text editor to create this file. Ensure that the file is saved as a .`py` file without a `.txt` extension. Save the file in a folder of your choice. We recommend saving it to a folder named `python_remote_sensing` on `Desktop`. The key difference in the script compared to the notebook is that we use the Dask Distributed [Progress Bar](https://docs.dask.org/en/stable/diagnostics-distributed.html#progress-bar) to monitor progress. This makes it easy to monitor the progress in the terminal in remote machines. 

{{< code-file "python_remote_sensing/module_05/batch_processing.py" python >}}

![](images/python_remote_sensing/batch1.png)

2. *(Windows users)*, search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Run the following commands to activate your conda environment.

```bash
conda activate python_remote_sensing
```

![](images/python_remote_sensing/batch2.png)

3. Navigate to the directory containing the script using the `cd` command.

*Mac/Linux*

```bash
cd Desktop/python_remote_sensing
```

*Windows*

```bash
cd Desktop\python_remote_sensing
```


![](images/python_remote_sensing/batch3.png)

4. Run the script. It will start the process for creating the median composite. It will look for your input data `aoi.geojson` in a subfolder `data/`. If you want to use your own AOI, create this folder and add your file there before executing.

```bash
python batch_processing.py
```

![](images/python_remote_sensing/batch4.png)

5. Once the script finishes, the composite will be written to the `output/` folder and the Dask client with shutdown.

![](images/python_remote_sensing/batch5.png)

## Scaling Analysis in Cloud with Coiled

[Coiled](https://coiled.io/) is a platform that allows you to easily setup cloud infrastructure for distributed processing. It provides a Python-package and a Notebook service that makes it very easy to scale your Xarray + Dask workflows to process large volumes of data. In this section, you will learn how to setup coiled and run a notebook in a cloud-hosted machine for creating a median cloud-free annual composite from Sentinel-2 imagery.

### Installation and Setting up the Environment

You need to install the `coiled` along with other required packages in your local Python environment and configure your account. Visit the [Coiled Documentation](https://docs.coiled.io/user_guide/setup/index.html) for detailed setup instructions. 

#### Create an Account

[Sign-up](https://cloud.coiled.io/signup) for a free coiled account.

#### Login to Coiled

We will use our existing conda environment to run the coiled notebook. Activate the environment and login to coiled.

```
conda activate python_remote_sensing
coiled login
```

#### Connect your Cloud Account

Next, you will need to configure it with your own cloud account. All popular cloud services (GCP, AWS, Azure) are supported. Below is the command required to configure it with your GCP account.

```
coiled setup gcp
```

Once setup, you can visit the [Coiled Dashboard](https://cloud.coiled.io/) to verify the setup.

#### Setup Mutagen (Optional)

A great feature of the coiled notebook service is the ability to sync your local Python environment and files with the cloud machine. This requires installing the [Mutagen](https://docs.coiled.io/user_guide/notebooks.html#notebook-file-sync) utility. On MacOS and Linux, this is straightforward using Homebrew.

```
brew install mutagen-io/mutagen/mutagen
```

#### Start a Notebook on a Cloud Machine

1. Change your local directory to a folder where you have your code.

```
cd Desktop/coiled
```

2. Start a notebook on a cloud machine. The default machine you get on GCP is the `e2-standard-4` VM with 4 vCPU and 16 GB memory. This is a decent and cheap option for small to medium sized workloads. You can always get bigger machine with more memory of more vCPUs. See how to specify [VM Size and Type](https://docs.coiled.io/user_guide/clusters/size-and-type.html).

```
coiled notebook start --sync
```

![](images/python_remote_sensing/coiled_notebook_start.png)

### Run Your Notebook

1. Download the example notebook to your machine. Visit [coiled_s2_composite.ipynb](https://github.com/spatialthoughts/courses/blob/master/code/python_remote_sensing/module_05/cloudfree_s2_composite.ipynb) and click the *Download raw file* button. Copy the file to your preferred directory where you started the coiled notebook. The file will appear in the JupyterLab instance that was launched by Coiled. Double-click to open the notebook.

![](images/python_remote_sensing/coiled_notebook_view.png)

2. Run the notebook to start the data processing. The notebook is running on a cloud machine and you can see the progress on the Dask Dashboard.

![](images/python_remote_sensing/coiled_notebook_run.png)

3. Once the processing finishes, the resulting composite `rgb_composite_2024.tif` will be available in the `output` folder which will be automatically synced to your machine.

![](images/python_remote_sensing/coiled_output.png)

4. The resulting Sentinel-2 RGB composite is now available on your machine and can be viewed using QGIS.

![](images/python_remote_sensing/coiled_composite.png)

5. Once you are done with processing, remember to stop the notebook server. This will stop the cloud instance.

{{< callout "warning" >}}
If you forget to stop the server, you will continue getting charged for the running intance in the cloud. You can always visit the [Coiled Dashboard](https://cloud.coiled.io/) to verify that there are no running clusters.
{{< /callout >}}

![](images/python_remote_sensing/coiled_notebook_stop.png)
{width="50%"}

----

# Learning Resources

Here are curated learning materials to that cover additional topics and datasets.

## Courses and Workshops

* [Cloud Native Geospatial for Earth Observation Workshop](https://github.com/auspatious/cloud-native-geospatial-eo-workshop): A workshop by Alex Leith and Caitlin Adams introducing cloud native methods of working with Earth observation data products.
* [Cloud-Native Geospatial 101: A Practical Introduction to Modern Geospatial Workflows](https://github.com/thriveGEO/cng-101-workshop-2026):  An introductory workshop by Julia Wagemann and Guillaume Eynard-Bontemps on Cloud-Native Geospatial to understand how modern geospatial data formats work.

## Tutorials

* [Geospatial Python Tutorials](https://www.geopythontutorials.com/): A large collection of step-by-step tutorials by Spatial Thoughts covering XArray, STAC, Dask, XEE and more.
* [EOPF Xarray Notebooks](https://eopf-toolkit.github.io/eopf-101/06_eopf_zarr_in_action/64_flood_mapping_valencia.html): Case studies and applications of EOPF Sentinel Zarr products - including flood mapping, vegetation monitoring, fire mapping and more.
* [Copernicus Data Space Ecosystem Notebooks](https://github.com/eu-cdse/notebook-samples/tree/main): Notebooks showing how to use access the data from the [CDSE STAC Catalog](https://documentation.dataspace.copernicus.eu/APIs/STAC.html) having data from all Sentinel missions as well as landcover data.
* [Earth Data Hub Tutorials](https://github.com/bopen/edh-learning/): Jupyter notebooks showing how to access and process climate and Earth observation Zarr data (ERA5, Sentinel-1 ARD, CMIP6, Copernicus DEM) via Python and Xarray.
* [Finding Data using the NASA CMR-STAC API](https://github.com/nasa/LPDAAC-Data-Resources/blob/main/python/tutorials/finding_data_cmr-stac_api.ipynb): A tutorial by NASA LP DAAC showing how to search and access NASA Earthdata collections using the CMR-STAC API.
* [Building an EVI Timeseries with ODC STAC](https://github.com/nasa/HLS-Data-Resources/blob/main/python/tutorials/EVI_timeseries_with_odc_stac.ipynb): A tutorial showing how to access Harmonized Landsat Sentinel-2 (HLS) data from NASA CMR-STAC and earthaccess.
* [Project Pythia Cookbooks](https://cookbooks.projectpythia.org/): A community learning resource for Python-based computing in the geosciences. Includes examples of remote sensing data such as [Landsat ML Cookbook](https://projectpythia.org/landsat-ml-cookbook/).
* [Exploring HLS data](https://github.com/auspatious/hls-experiments/tree/main): Loading and processing Harmonized Landsat and Sentinel-2 data with advanced cloud-masking using morphological operations.

## Guides and References

* [Cloud-Optimized Geospatial Formats Guide](https://guide.cloudnativegeo.org/): Methods for Generating and Testing Cloud-Optimized Geospatial Formats

# Data Credits

* Sentinel-2 Level 2A Scenes: Contains modified Copernicus Sentinel data (2025-02)
* Sentinel-1 Radiometrically Terrain Corrected (RTC) Scenes: Contains modified Copernicus Sentinel data (2018, 2023)
* Landsat imagery courtesy of the U.S. Geological Survey.
* Bangalore Ward Maps Provided by Spatial Data of Municipalities (Maps) Project by Data{Meet}.
* Admin boundaries: FieldMaps, geoBoundaries, U.S. Department of State, OpenStreetMap
* Populated Places: Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com.
* Overture Maps Foundation Open Map Data. © Overture Maps Foundation. [https://overturemaps.org](https://overturemaps.org)
* TerraClimate: Monthly Climate and Climatic Water Balance for Global Terrestrial Surfaces, University of Idaho: Abatzoglou, J.T., S.Z. Dobrowski, S.A. Parks, K.C. Hegewisch, 2018, Terraclimate, a high-resolution global dataset of monthly climate and climatic water balance from 1958-2015, Scientific Data 5:170191, doi:10.1038/sdata.2017.191
* Climate Hazards Center (2025). Climate Hazards Center Infrared Precipitation with Stations (CHIRPS) Data Repository. [https://doi.org/10.15780/G2JQ0P](https://doi.org/10.15780/G2JQ0P). Accessed 2026-05-01.
* Schiavina, M., Freire, S., Carioli, A., MacManus, K. (2023). GHS-POP R2023A - GHS population grid multitemporal (1975-2030). European Commission, Joint Research Centre (JRC). doi:10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE
* Elvidge, C.D., Zhizhin, M., Ghosh, T., Hsu, F.C., Taneja, J. (2021). Annual time series of global VIIRS nighttime lights derived from monthly averages: 2012 to 2019. Remote Sensing, 13(5), 922. [https://doi.org/10.3390/rs13050922](https://doi.org/10.3390/rs13050922)
* Takaku, J., Tadono, T., Tsutsui, K. (2014). Generation of High Resolution Global DSM from ALOS PRISM. The International Archives of the Photogrammetry, Remote Sensing and Spatial Information Sciences, Vol. XL-4, pp. 243–248.
* Zhu, X. X., Chen, S., Zhang, F., Shi, Y., and Wang, Y.: GlobalBuildingAtlas: an open global and complete dataset of building polygons, heights and LoD1 3D models, Earth Syst. Sci. Data, 17, 6647–6668, [https://doi.org/10.5194/essd-17-6647-2025](https://doi.org/10.5194/essd-17-6647-2025), 2025.
* Potapov P, Hansen MC, Pickens A, Hernandez-Serna A, Tyukavina A, Turubanova S, Zalles V, Li X, Khan A, Stolle F, Harris N, Song X-P, Baggett A, Kommareddy I and Kommareddy A (2022) The Global 2000-2020 Land Cover and Land Use Change Dataset Derived From the Landsat Archive: First Results. Front. Remote Sens. 3:856903. doi: 10.3389/frsen.2022.856903
* Karra, Kontgis, et al. "Global land use/land cover with Sentinel-2 and deep learning." IGARSS 2021-2021 IEEE International Geoscience and Remote Sensing Symposium. IEEE, 2021.
* Zanaga, D., Van De Kerchove, R., De Keersmaecker, W., Souverijns, N., Brockmann, C., Quast, R., Wevers, J., Grosu, A., Paccini, A., Vergnaud, S., Cartus, O., Santoro, M., Fritz, S., Georgieva, I., Lesiv, M., Carter, S., Herold, M., Li, L., Tsendbazar, N.E., Ramoino, F., Arino, O. (2022). ESA WorldCover 10 m 2021 v200. [https://doi.org/10.5281/zenodo.7254221](https://doi.org/10.5281/zenodo.7254221)
* Zhang, X., Zhao, T., Xu, H., Liu, W., Wang, J., Chen, X., and Liu, L. (2024). GLC_FCS30D: the first global 30 m land-cover dynamics monitoring product with a fine classification system for the period from 1985 to 2022. Earth Syst. Sci. Data, 16, 1353–1381. [https://doi.org/10.5194/essd-16-1353-2024](https://doi.org/10.5194/essd-16-1353-2024)
* Brown, C. F., Kazmierski, M. R., Pasquarella, V. J., et al. (2025). AlphaEarth Foundations: An embedding field model for accurate and efficient global mapping from sparse label data. arXiv:2507.22291.
* Feng, Z., Atzberger, C., Jaffer, S., et al. (2025). TESSERA: Temporal Embeddings of Surface Spectra for Earth Representation and Analysis. arXiv:2506.20380.
* Earth Genome. Sentinel-2 Cloud Free Temporal Mosaics. [https://earthgenome.org](https://earthgenome.org)
* Lang, N., Jetz, W., Schindler, K., & Wegner, J. D. (2023). A high-resolution canopy height model of the Earth. Nature Ecology & Evolution, 7, 1778-1789. [https://doi.org/10.1038/s41559-023-02206-6](https://doi.org/10.1038/s41559-023-02206-6)
* GEM-15: This dataset is produced by Google. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* Global Surface Water: Source: EC JRC/Google. Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). High-resolution mapping of global surface water and its long-term changes. Nature, 540, 418-422. [https://doi.org/10.1038/nature20584](https://doi.org/10.1038/nature20584)

# References

* Cordeiro, M. C. R.; Martinez, J.-M.; Peña-Luque, S. Automatic Water Detection from Multidimensional Hierarchical Clustering for Sentinel-2 Images and a Comparison with Level 2A Processors. *Remote Sensing of Environment* 2021, 253, 112209.
* Chen, J., Jönsson, P., Tamura, M., Gu, Z., Matsushita, B., & Eklundh, L. (2004). A simple method for reconstructing a high-quality NDVI time-series data set based on the Savitzky–Golay filter. Remote Sensing of Environment, 91(3–4), 332–344. [https://doi.org/10.1016/j.rse.2004.03.014](https://doi.org/10.1016/j.rse.2004.03.014)
* Flood, N. (2013). Seasonal Composite Landsat TM/ETM+ Images Using the Medoid (a Multi-Dimensional Median). Remote Sensing, 5(12), 6481–6500. [https://doi.org/10.3390/rs5126481](https://doi.org/10.3390/rs5126481)
* Roberts, D., Mueller, N., & McIntyre, A. (2017). High-Dimensional Pixel Composites From Earth Observation Time Series. IEEE Transactions on Geoscience and Remote Sensing, 55(11), 6254–6264. [https://doi.org/10.1109/TGRS.2017.2723896](https://doi.org/10.1109/TGRS.2017.2723896)
* Kennedy, R. E., Yang, Z., Gorelick, N., Braaten, J., Cavalcante, L., Cohen, W. B., & Healey, S. (2018). Implementation of the LandTrendr Algorithm on Google Earth Engine. Remote Sensing, 10(5), 691. [https://doi.org/10.3390/rs10050691](https://doi.org/10.3390/rs10050691)
* Roy, S., Majumdar, S., & Swetnam, T. L. (2026). A Community Data Commons for Equitable Earth Science. Earth's Future, 14(12), e2026EF009796. [https://doi.org/10.1029/2026EF009796](https://doi.org/10.1029/2026EF009796)
* Lee, J.-S. (1980). Digital Image Enhancement and Noise Filtering by Use of Local Statistics. IEEE Transactions on Pattern Analysis and Machine Intelligence, PAMI-2(2), 165–168. [https://doi.org/10.1109/TPAMI.1980.4766994](https://doi.org/10.1109/TPAMI.1980.4766994)
* Batchu, V. V., Neumann, M., Li, T., Allen, B., Zhang, J., & Van Arsdale, C. (2026). GEM-15: Global surface and terrain elevation models (15 meters) from sub-meter optical stereo imagery. EarthArXiv preprint. [https://doi.org/10.31223/X55N75](https://doi.org/10.31223/X55N75)
* Nasirzadehdizaji, R., Balik Sanli, F., Abdikan, S., Cakir, Z., Sekertekin, A., & Ustuner, M. (2019). Sensitivity Analysis of Multi-Temporal Sentinel-1 SAR Parameters to Crop Height and Canopy Coverage. Applied Sciences, 9(4), 655. [https://doi.org/10.3390/app9040655](https://doi.org/10.3390/app9040655)

# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
This course material is licensed under a [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You are free to re-use and adapt the material but are required to give appropriate credit to the original author as below:

*Cloud Native Remote Sensing with Python* course by Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)


***

&copy; 2026 Spatial Thoughts [www.spatialthoughts.com](https://spatialthoughts.com)
{{< /intro-media >}}

