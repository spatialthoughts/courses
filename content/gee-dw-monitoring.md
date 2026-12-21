---
title: "Monitoring Landcover Changes using Dynamic World (Full Workshop)"
tocDepth: 2
description: "A hands-on workshop for analyzing and monitoring landcover changes using GEE and Dynamic World."
comments: true
---


<!--- Install package vembedr to get YouTube videos rendered -->


# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=Cgrni-DsEfo" >}}
Dynamic World is a landcover product developed by Google and World Resources Institute (WRI). It is a unique dataset that is designed to make it easy for users to do near real-time monitoring of landcover changes. The Dynamic World (DW) model gives you the the probability of the pixel belonging to each of the 9 different landcover classes and the dataset is updated continuously with detections from new Sentinel-2 scenes as soon as they are available. This makes DW ideal for change detection and monitoring applications. This workshop covers a wide range of examples for using Dynamic World dataset in Google Earth Engine (GEE) for landcover monitoring.
{{< /intro-media >}}

# Setting up the Environment

## Sign-up for Google Earth Engine

If you already have a Google Earth Engine account, you can skip this step.

Visit our [GEE Sign-Up Guide](gee-sign-up.html) for step-by-step instructions.

## Get the Workshop Materials

The workshop material and exercises are in the form of Earth Engine scripts shared via a code repository.

1. [Click this link](https://code.earthengine.google.com/?accept_repo=users/ujavalgandhi/GEE-DW-Monitoring) to open Google Earth Engine code editor and add the repository to your account.
2. If successful, you will have a new repository named `users/ujavalgandhi/GEE-DW-Monitoring` in the *Scripts* tab in the *Reader* section.
3. Verify that your code editor looks like below

![](images/gee_dw_monitoring/repository.png "Code Editor After Adding the Workshop Repository")
{width="50%"}

If you do not see the repository in the *Reader* section, click *Refresh repository cache* button in your *Scripts* tab and it will show up.


## Get the Presentations

The presentation used in this workshop is available as Google Slides.

- Monitoring Landcover Changes with Dynamic World: [Google Slides](https://docs.google.com/presentation/d/1tDiGSjGyv1Uf37dBYfK9CEQEJlpRMJuWCFbY5D1xDYY/edit?usp=sharing)

## Get the Workshop Video

The workshop is accompanied by a video with an overview of the dataset and selected applications. This video is recorded during the *Monitoring Land Use & Land Cover changes with Dynamic World* session at the Geo for Good 2024 conference.

[Access the YouTube Video &#8599;](https://www.youtube.com/watch?v=Cgrni-DsEfo)



# Module 1: Monitoring Landcover Changes

## 01. Monitoring Surface Water

![](images/gee_dw_monitoring/surface_water_monitoring.gif "Surface Water Extent Monitoring for KrishnaRajaSagara Reservoir, India")
{width="100%"}


[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3A01-Monitoring%2F01_surface_water_monitoring)

{{< code-file "gee_dw_monitoring/01-Monitoring/01_surface_water_monitoring" js >}}

## 02. Monitoring Urban Growth

![](images/gee_dw_monitoring/urban_growth_monitoring.gif "Urban Changes in São Paulo")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3A01-Monitoring%2F02_urban_growth_monitoring)

{{< code-file "gee_dw_monitoring/01-Monitoring/02_urban_growth_monitoring" js >}}

## 03. Monitoring Deforestation

![](images/gee_dw_monitoring/deforestation_monitoring.gif "Deforestation Monitoring in Brazil")
{width="100%"}


![](images/gee_dw_monitoring/trees_threshold.png "Discovering Optimal Probability Threshold")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3A01-Monitoring%2F03_deforestation_monitoring)

{{< code-file "gee_dw_monitoring/01-Monitoring/03_deforestation_monitoring" js >}}

## 04. Monitoring Restoration Trends

![](images/gee_dw_monitoring/restoration_monitoring.gif "Restoration Monitoring in Maasai Mau Forest, Kenya")
{width="100%"}

![](images/gee_dw_monitoring/trend.png "Trend of Landcover Probabilties")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3A01-Monitoring%2F04_restoration_monitoring)

{{< code-file "gee_dw_monitoring/01-Monitoring/04_restoration_monitoring" js >}}

# Module 2: Fine-Tuning Dynamic World Classification

## 01. Mangrove Classification

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3A02-Fine-Tuning%2F01_fine_tuning_mangroves)

![](images/gee_dw_monitoring/fine_tuning_mangroves.gif "Mangrove Classification using Dynamic World")
{width="100%"}


## 02. Urban Tree Cover Classification

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3A02-Fine-Tuning%2F02_fine_tuning_urban_tree_cover)

![](images/gee_dw_monitoring/fine_tuning_urban_tree_cover.gif "Classification of Various Types of Tree Cover in Bengaluru")
{width="100%"}

![](images/gee_dw_monitoring/landcover_probabilities.png)
{width="100%"}


# Quiz - Introduction to Dynamic World


This is a short quiz to test your understanding of the Dynamic World dataset.

[Launch Quiz &#8599;](https://forms.gle/7r6dYdR4oZxQzcm69).

----

# Supplement

## Surface Water Monitoring (Large Regions)

![](images/gee_dw_monitoring/monitoring_lake_powell.gif "Monitoring Surface Water Extent for Lake Powell, USA")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3ASupplement%2Fsurface_water_monitoring_composites)

{{< code-file "gee_dw_monitoring/Supplement/surface_water_monitoring_composites" js >}}

## Urban Growth Animation

![](images/gee_dw_monitoring/urban_growth_animation.gif "Growth of Bengaluru, India (2016-2024)")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3ASupplement%2Furban_growth_animation)

{{< code-file "gee_dw_monitoring/Supplement/urban_growth_animation" js >}}

## Urban Growth with Building Counts

![](images/gee_dw_monitoring/urban_growth_buildings.gif "Detecting New Buildings in São Paulo")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3ASupplement%2Furban_growth_with_buildings)

{{< code-file "gee_dw_monitoring/Supplement/urban_growth_with_buildings" js >}}

## Determining Contiguous Built Environment

![](images/gee_dw_monitoring/contiguous_urban_area.gif "Contiguous Urban Area vs. Bengaluru Municipal City Limit")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3ASupplement%2Fcontiguous_urban_area)

{{< code-file "gee_dw_monitoring/Supplement/contiguous_urban_area" js >}}

## Monitoring Refugee Camps

![](images/gee_dw_monitoring/refugee_camp_monitoring.gif "Monitoring of Refugee Camp Growth")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3ASupplement%2Fmonitoring_refugee_camps)

{{< code-file "gee_dw_monitoring/Supplement/monitoring_refugee_camps" js >}}

## Active Lava Classification 

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-DW-Monitoring%3ASupplement%2Ffine_tuning_lava_flow)

![](images/gee_dw_monitoring/active_lava_classification.gif "Classifying Active Lava Flow vs. Lava Beds")
{width="100%"}

----




# Learning Resources

* [Google Earth Engine User Guide](https://developers.google.com/earth-engine/)
* [Cloud-Based Remote Sensing with Google Earth Engine: Fundamentals and Applications](https://www.eefabook.org/): A free and open-access book with 55-chapters covering fundamentals and applications of GEE. Also includes YouTube videos summarizing each chapter.
* [Spatial Thoughts OpenCourseWare](https://courses.spatialthoughts.com/)
    * End-to-End Google Earth Engine
    * Google Earth Engine for Water Resources Management
    * Creating Publication Quality Charts with GEE
    * Earth Engine Advanced Concepts


# Data Credits

* **Sentinel-2 Level-1C, Level-2A**: Contains Copernicus Sentinel data.
* **Dynamic World V1**: Brown, C.F., Brumby, S.P., Guzder-Williams, B. et al. Dynamic World, Near real-time global 10 m land use land cover mapping. Sci Data 9, 251 (2022). doi:10.1038/s41597-022-01307-4
* **FAO GAUL 500m: Global Administrative Unit Layers 2015, Second-Level Administrative Units**: Source of Administrative boundaries: The Global Administrative Unit Layers (GAUL) dataset, implemented by FAO within the CountrySTAT and Agricultural Market Information System
(AMIS) projects.



# License

The course material (text, images, presentation, videos) is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

The code (scripts, Jupyter notebooks etc.) is licensed under the MIT License. For a copy, see [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)

Kindly give appropriate credit to the original author as below:

Copyright &copy; 2024 Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)


# Citing and Referencing

You can cite the course materials as follows

* Gandhi, Ujaval, 2024. *Monitoring Landcover Changes using Dynamic World* workshop. Spatial Thoughts. [https://courses.spatialthoughts.com/gee-dynamic-world.html](https://courses.spatialthoughts.com/gee-dynamic-world.html)

***
