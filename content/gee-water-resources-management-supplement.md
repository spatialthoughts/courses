---
title: "Google Earth Engine for Water Resources Management (Supplementary Course)"
comments: true
---





# Introduction 

This page contains Supplementary Materials for the Google Earth Engine for Water Resources Management course. It is a collection useful scripts and code snippets that can be adapted for your projects. 

Please visit the [Google Earth Engine for Water Resources Management](https://courses.spatialthoughts.com/gee-water-resources-management.html) course page for the full course material.

# Drought Monitoring

## MODIS TCI

This script is adaptation of our [Vegetation Condition Index (VCI)](https://courses.spatialthoughts.com/gee-water-resources-management.html#calculate-vci) script to calculate Temperature Condition Index (TCI) using MODIS LST dataset. This is helpful in calculation of Vegetation Health Index (VHI) which is an index that is an average of VCI and TCI.

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FDrought_Monitoring%2FMODIS_TCI)

{{< code-file "gee_water_resources_management/Supplement/Drought_Monitoring/MODIS_TCI" js >}}

## MODIS 16-Day VCI

This script is an adaptation of the [Drought Monitoring](https://courses.spatialthoughts.com/gee-water-resources-management.html#drought-monitoring) script that uses 16-day composites instead of monthly composites.

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FDrought_Monitoring%2FMODIS_16day_VCI)

{{< code-file "gee_water_resources_management/Supplement/Drought_Monitoring/MODIS_16day_VCI" js >}}

## Pie Chart Group Statistics 


[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FDrought_Monitoring%2FPie_Chart_Group_Statistics)

{{< code-file "gee_water_resources_management/Supplement/Drought_Monitoring/Pie_Chart_Group_Statistics" js >}}


# Hydrology

## Chart Cumulative Rainfall

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FHydrology%2FChart_Cumulative_Rainfall)

{{< code-file "gee_water_resources_management/Supplement/Hydrology/Chart_Cumulative_Rainfall" js >}}

## Exporting Country-wide Precipitation Rasters

This script shows how to create a multi-band raster from a collection and export it. If you want to export each image separately, see our guide on [Exporting ImageCollections](https://courses.spatialthoughts.com/end-to-end-gee-supplement.html#exporting-imagecollections).

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FHydrology%2FExporting_Precipitation_Rasters)

{{< code-file "gee_water_resources_management/Supplement/Hydrology/Exporting_Precipitation_Rasters" js >}}

## Exporting Pixel Values as Shapefiles

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FHydrology%2FExporting_Pixel_Values)

{{< code-file "gee_water_resources_management/Supplement/Hydrology/Exporting_Pixel_Values" js >}}


## Extracting Precipitation Time-Series at Each Pixel

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FHydrology%2FExporting_Precipitation_Time_Series)

{{< code-file "gee_water_resources_management/Supplement/Hydrology/Exporting_Precipitation_Time_Series" js >}}


## GPM Precipitation Time Series

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FHydrology%2FGPM_Precipitation_Time_Series)

{{< code-file "gee_water_resources_management/Supplement/Hydrology/GPM_Precipitation_Time_Series" js >}}

## IMD Number of Rainy Days 

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FHydrology%2FIMD_Number_of_Rainy_Days)

{{< code-file "gee_water_resources_management/Supplement/Hydrology/IMD_Number_of_Rainy_Days" js >}}

## Calculating Standardized Precipitation Index (SPI)

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FHydrology%2FCalculating_SPI)

{{< code-file "gee_water_resources_management/Supplement/Hydrology/Calculating_SPI" js >}}

# Surface Water

## Animating Surface Water Changes

To visualize changes in surface water over time, we can create an ImageCollection of visualized images and use `Export.video.toDrive()` function to exported a video animation. We use Gennadii Donchyts's excellent [`text` package](https://github.com/gee-community/ee-packages-js) for adding text overlay on the images. The exported video can be converted to an animated GIF using [https://ezgif.com/](https://ezgif.com/).

![](images/gee_water_resources_management/surface_water_animation.gif "Video Animation")
{width="80%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FSurface_Water_Animation)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Surface_Water_Animation" js >}}


## Detecting Algal Blooms

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FDetecting_Algae_Blooms)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Detecting_Algae_Blooms" js >}}

## Detect First Year of Water

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FDetect_First_Year_of_Water)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Detect_First_Year_of_Water" js >}}

## Otsu Dynamic Thresholding

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FOtsu_Dynamic_Thresholding)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Otsu_Dynamic_Thresholding" js >}}

## Smoothing Vectors 

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FSmoothing_Vectors)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Smoothing_Vectors" js >}}

## Surface Water Explorer Split Panel App

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FSurface_Water_Explorer_Split_Panel_App)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Surface_Water_Explorer_Split_Panel_App" js >}}

## Unsupervised Clustering 

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FUnsupervised_Clustering)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Unsupervised_Clustering" js >}}

## Dynamic World Water Detection 

![](images/gee_water_resources_management/dw_water.png "Detecting Surface Water with Dynamic World")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSurface_Water%2FDynamic_World_Water_Detection)

{{< code-file "gee_water_resources_management/Supplement/Surface_Water/Dynamic_World_Water_Detection" js >}}

# SAR

## Sentinel-1 ARD Pre-Processing

This example script shows how to apply a Gamma MAP (Maximum A-posterior) Speckle Filter and Radiometric Terrain Correction to Sentinel-1 images using the Analysis Ready Data (ARD) preparation framework published by Mullissa, A. et. al.

![](images/gee_water_resources_management/gamma_map.png "Gamma MAP Speckle filtering")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSAR%2FS1_ARD_Preprocessing)

{{< code-file "gee_water_resources_management/Supplement/SAR/S1_ARD_Preprocessing" js >}}

## SAR Water Detection

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FSAR%2FSAR_Water_Detection)

{{< code-file "gee_water_resources_management/Supplement/SAR/SAR_Water_Detection" js >}}

# Time Series Analysis

## Mann Kendall Test

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Water-Resources-Management%3ASupplement%2FTime_Series_Analysis%2FMann_Kendall_Test)

{{< code-file "gee_water_resources_management/Supplement/Time_Series_Analysis/Mann_Kendall_Test" js >}}


# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
The course material (text, images, presentation, videos) is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

The code (scripts, Jupyter notebooks) is licensed under the MIT License. For a copy, see [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)

Kindly give appropriate credit to the original author as below:

Copyright &copy; 2021 Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)
{{< /intro-media >}}

# Citing and Referencing

You can cite the course materials as follows

* Gandhi, Ujaval, 2021. *Google Earth Engine for Water Resources Management* Course. Spatial Thoughts. [https://courses.spatialthoughts.com/gee-water-resources-management.html](https://courses.spatialthoughts.com/gee-water-resources-management.html)

***

**This course is offered as an instructor-led online class. Visit [Spatial Thoughts](https://spatialthoughts.com/events/) to know details of upcoming sessions.**
