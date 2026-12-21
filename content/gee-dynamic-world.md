---
title: "Hands-on Introduction to Dynamic World (Full Workshop)"
tocDepth: 2
description: "An introductory workshop to utilize the Dynamic World dataset in Google Earth Engine."
comments: true
---


<!--- Install package vembedr to get YouTube videos rendered -->


# Introduction 

Dynamic World is a landcover product developed by Google and World Resources Institute (WRI). It is a unique dataset that is designed to make it easy for users to develop locally-relevant landcover classification easily. Contrary to other landcover products which try to classify the pixels into a single class – the Dynamic World (DW) model gives you the the probability of the pixel belonging to each of the 9 different landcover classes. The full dataset contains the DW class probabilities for every Sentinel-2 scene since 2015 having <35% cloud-cover. It is also updated continuously with detections from new Sentinel-2 scenes as soon as they are available. This makes DW ideal for change detection and monitoring applications.

![](images/gee_dynamic_world/dw_banner.png)
{width="100%"}

This workshop focuses on building skills in Google Earth engine to utilize Dynamic World. The workshop consists of the following 4 modules:

1. Change Detection
2. Supervised Classification
3. Time Series Processing
4. Earth Engine Apps

Pre-requisites:

* Familiarity with remote sensing datasets and concepts is helpful but not required.
* **No programming background or experience is required.**

## Quiz - Introduction to Dynamic World


This is a short quiz to test your understanding of the Dynamic World dataset.

[Launch Quiz &#8599;](https://forms.gle/7r6dYdR4oZxQzcm69).


# Setting up the Environment

## Sign-up for Google Earth Engine

If you already have a Google Earth Engine account, you can skip this step.

Visit our [GEE Sign-Up Guide](gee-sign-up.html) for step-by-step instructions.

## Get the Workshop Materials

The workshop material and exercises are in the form of Earth Engine scripts shared via a code repository.

1. [Click this link](https://code.earthengine.google.co.in/?accept_repo=users/ujavalgandhi/GEE-Dynamic-World) to open Google Earth Engine code editor and add the repository to your account.
2. If successful, you will have a new repository named `users/ujavalgandhi/GEE-Dynamic-World` in the *Scripts* tab in the *Reader* section.
3. Verify that your code editor looks like below

![](images/gee_dynamic_world/repository.png "Code Editor After Adding the Workshop Repository")
{width="50%"}

If you do not see the repository in the *Reader* section, click *Refresh repository cache* button in your *Scripts* tab and it will show up.


## Get the Presentations

The presentations used in this workshop are available as Google Slides.

- Introduction and Workshop Overview: [Google Slides](https://docs.google.com/presentation/d/141OgchhM12UE3mWBZH_sCdPpfIzeHOAYCg8g5zuQ2as/edit?usp=sharing)
- Introduction to Supervised Classification: [Google Slides](https://docs.google.com/presentation/d/1vVNZQn0WVYIMSIeIhBi6GlfAEVK7tsyt8i5NJ7eogKo/edit?usp=sharing)
- Map/Reduce: [Google Slides](https://docs.google.com/presentation/d/12vXc6uxZTK9vK-zvUkdbIlwzXwLU0RbQeoyoVZptNZo/edit?usp=sharing)
- Introduction to Earth Engine Apps: [Google Slides](https://docs.google.com/presentation/d/1K91rkDQtmV6pWsdqxlPTIVl7z-9nekPBdyUj6Z1xlXY/edit?usp=sharing)

# Module 1: Change Detection

## 01. Hello World

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F01b_Hello_World_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/01b_Hello_World_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F01c_Hello_World_(exercise))

{{< code-file "gee_dynamic_world/01_Change_Detection/01c_Hello_World_(exercise)" js >}}

## 02. Image Collections

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F02b_Image_Collections_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/02b_Image_Collections_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F02c_Image_Collections_(exercise))

{{< code-file "gee_dynamic_world/01_Change_Detection/02c_Image_Collections_(exercise)" js >}}

## 03. Hello Dynamic World

![](images/gee_dynamic_world/hello_dw.png)


[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F03b_Hello_Dynamic_World_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/03b_Hello_Dynamic_World_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F03c_Hello_Dynamic_World_(exercise))

```js
// Exercise

// Change the startDate and endDate variables in the script
// to load the Dynamic World Composite for Jan-Mar 2023

// Set the center to your area of interest
```

## 04. Filtering Image Collections

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F04b_Filtering_Image_Collection_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/04b_Filtering_Image_Collection_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F04c_Filtering_Image_Collection_(exercise))

{{< code-file "gee_dynamic_world/01_Change_Detection/04c_Filtering_Image_Collection_(exercise)" js >}}


## 05. Mosaics and Composites


![](images/gee_dynamic_world/dw_composite.png "Mean Composite of Built Probability")


[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F05b_Mosaics_and_Composites_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/05b_Mosaics_and_Composites_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F05c_Mosaics_and_Composites_(exercise))

```js
// Exercise

// Change the code to display the probability of 'crops'
// from the Dynamic World Composite
// Display the results in a green palette.
```

## 06. Feature Collections


[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F06b_Feature_Collections_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/06b_Feature_Collections_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F06c_Feature_Collections_(exercise))

{{< code-file "gee_dynamic_world/01_Change_Detection/06c_Feature_Collections_(exercise)" js >}}

## 07. Import

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F07b_Import_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/07b_Import_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F07c_Import_(exercise))

{{< code-file "gee_dynamic_world/01_Change_Detection/07c_Import_(exercise)" js >}}

## 08. Clipping

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F08b_Clipping_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/08b_Clipping_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F08c_Clipping_(exercise))

```js
// Change the Admin4 region to your region of choice
// Clip the dwComposite and display the 'built' probability on the Map
```

## 09. Change Detection

![](images/gee_dynamic_world/new_urban.png "Newly Urbanized Areas Detected in Langata, Nairobi")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F09b_Change_Detection_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/09b_Change_Detection_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F09c_Change_Detection_(exericse))

```js
// Exercise
// Change the script to find urban growth in your selected
// admin4 region
```

## 10. Convert to Vector

![](images/gee_dynamic_world/urban_polygons.png "Vectorized Polygons for Newly Urbanized Areas")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F10b_Convert_to_Vector_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/10b_Convert_to_Vector_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F10c_Convert_to_Vector_(exercise))

```js
// Exercise
// Change the script to see change polygons your selected
// admin4 region
```

## 11. Export

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F11b_Export_(complete))

{{< code-file "gee_dynamic_world/01_Change_Detection/11b_Export_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A01_Change_Detection%2F11c_Export_(exercise))

```js
// Exercise
// Change the filter to your chosen region
// Export the results
```

## Quiz - Module 1


This is a short quiz to test your understanding of the Module 1 concepts.

[Launch Quiz &#8599;](https://forms.gle/ygkmHMyJbmDJoB6P6).


# Module 2: Supervised Classification

{{< intro-media image="/images/gee_dynamic_world/module2.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1vVNZQn0WVYIMSIeIhBi6GlfAEVK7tsyt8i5NJ7eogKo/edit?usp=sharing" >}}

{{< /intro-media >}}

## 01. Basic Supervised Classification

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F01b_Basic_Supervised_Classification_(complete))

{{< code-file "gee_dynamic_world/02_Supervised_Classification/01d_Basic_Supervised_Classification_(noimport))" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F01c_Basic_Supervised_Classification_(exercise))

```js
// Perform supervised classification for your chosen region

// Delete the 'geometry' from imports
// Draw a polygon anywhere along the coastline to
// create a new geometry
// Make sure the chosen region has mangroves and water
```


## 02. Supervised Classification with Dynamic World Bands

![](images/gee_dynamic_world/s2_vs_dw.png "Comparison of classification results using S2 vs DW bands")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F02b_Supervised_Classification_with_DW_(complete))

{{< code-file "gee_dynamic_world/02_Supervised_Classification/02d_Supervised_Classification_with_DW_(noimport)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F01c_Basic_Supervised_Classification_(exercise))

```js
// Perform supervised classification for your chosen region

// Delete the 'geometry' from imports
// Draw a polygon anywhere along the coastline to
// create a new geometry
// Make sure the chosen region has mangroves and water
```

## 03. Accuracy Assessment

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F03b_Accuracy_Assessment_(complete))

{{< code-file "gee_dynamic_world/02_Supervised_Classification/03b_Accuracy_Assessment_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F03c_Accuracy_Assessment_(exercise))

```js
// Calculate and print the following assessment metrics
// 1. Producer's accuracy
// 2. Consumer's accuracy
// 3. F1-score

// Hint: Look at the ee.ConfusionMatrix module for appropriate methods
```

## 04. Improving the Classification

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F04b_Improving_the_Classification_(complete))

{{< code-file "gee_dynamic_world/02_Supervised_Classification/04b_Improving_the_Classification_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F04c_Improving_the_Classification_(exercise))

```js
// Classify S2 + DW Composite

// Create a new image by stacking S2 and DW Bands
var stacked = composite.addBands(probabilityImage);

// Run the classifyImage() function on the stacked image
// and display the results
```

## 05. Exporting Classification Results

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F05b_Exporting_Classification_Results_(complete))

{{< code-file "gee_dynamic_world/02_Supervised_Classification/05b_Exporting_Classification_Results_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F05c_Exporting_Classification_Results_(exercise))

```js
// Exercise
// Export both classified images as assets
// Run the script and start the export tasks
```

## 06. Calculating Area

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F06b_Calculating_Area_(complete))

{{< code-file "gee_dynamic_world/02_Supervised_Classification/06b_Calculating_Area_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A02_Supervised_Classification%2F06c_Calculating_Area_(exercise))

{{< code-file "gee_dynamic_world/02_Supervised_Classification/06c_Calculating_Area_(exercise)" js >}}

## Quiz - Module 2

This is a short quiz to test your understanding of the Module 2 concepts.

[Launch Quiz &#8599;](https://forms.gle/8Kx6HqZvuGQnozt78).


# Module 3: Time Series Processing

{{< intro-media image="/images/gee_dynamic_world/mapreduce.png" alt="View Presentation" link="https://docs.google.com/presentation/d/12vXc6uxZTK9vK-zvUkdbIlwzXwLU0RbQeoyoVZptNZo/edit?usp=sharing" >}}

{{< /intro-media >}}

## 01. Mapping a Function

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F01b_Mapping_a_Function_(complete))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/01b_Mapping_a_Function_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F01c_Mapping_a_Function_(exercise))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/01c_Mapping_a_Function_(exercise)" js >}}

## 02. Reducers

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F02b_Reducers_(complete))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/02b_Reducers_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F02c_Reducers_(exercise))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/02c_Reducers_(exercise)" js >}}

## 03. Computation on ImageCollections

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F03b_Computation_on_Image_Collections_(complete))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/03b_Computation_on_Image_Collections_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F03c_Computation_on_Image_Collections_(exercise))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/03c_Computation_on_Image_Collections_(exercise)" js >}}

## 04. Time-Series Charts

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F04b_Time_Series_Charts_(complete))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/04b_Time_Series_Charts_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F04c_Time_Series_Charts_(exercise))

```js
// Delete the farm boundary and add another farm at a location of your choice
// Print the chart.
```

## 05. Dynamic World Time-Series charts

![](images/gee_dynamic_world/dw_chart.png "Dynamic World Time-Series")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F05b_Dynamic_World_Time_Series_Chart_(complete))

{{< code-file "gee_dynamic_world/03_Time_Series_Processing/05b_Dynamic_World_Time_Series_Chart_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A03_Time_Series_Processing%2F05c_Dynamic_World_Time_Series_Chart_(exercise))

```js
// Delete the farm boundary and add another farm at a location of your choice
// Select the probability bands to those relevant to the location
// Update the series colors
// Print the chart.
```

## Quiz - Module 3

This is a short quiz to test your understanding of the Module 3 concepts.

[Launch Quiz &#8599;](https://forms.gle/8Kx6HqZvuGQnozt78).


# Module 4: Earth Engine Apps

{{< intro-media image="/images/gee_dynamic_world/apps.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1K91rkDQtmV6pWsdqxlPTIVl7z-9nekPBdyUj6Z1xlXY/edit?usp=sharing" >}}

{{< /intro-media >}}

## 01. Client vs. Server

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F01b_Client_vs_Server_(complete))

{{< code-file "gee_dynamic_world/04_Earth_Engine_Apps/01b_Client_vs_Server_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F01c_Client_vs_Server_(exercise))

{{< code-file "gee_dynamic_world/04_Earth_Engine_Apps/01c_Client_vs_Server_(exercise)" js >}}

## 02. Using UI Elements

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F02b_Using_UI_Elements_(complete))

{{< code-file "gee_dynamic_world/04_Earth_Engine_Apps/02b_Using_UI_Elements_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F02c_Using_UI_Elements_(exercise))

{{< code-file "gee_dynamic_world/04_Earth_Engine_Apps/02c_Using_UI_Elements_(exercise)" js >}}

## 03. Building a Change Detection App

![](images/gee_dynamic_world/change-detection-app.png)

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F03b_Change_Detection_App_(complete))

{{< code-file "gee_dynamic_world/04_Earth_Engine_Apps/03b_Change_Detection_App_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F03c_Change_Detection_App_(exercise))

```js
// Add a button called 'Reset'
// Clicking the button should remove all loaded layers

// Hint: Use Map.clear() for removing the layers
```

## 04. Publishing the App

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F04b_Publishing_the_App_(complete))

{{< code-file "gee_dynamic_world/04_Earth_Engine_Apps/04b_Publishing_the_App_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F04c_Publishing_the_App_(exercise))

```js
// Set the map center to your area of interst
// Replace the author label with your name
// Publish the app.
```

## 05. Split-Panel App

![](images/gee_dynamic_world/split_panel_app.png)

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F05b_Split_Panel_App_(complete))

{{< code-file "gee_dynamic_world/04_Earth_Engine_Apps/05b_Split_Panel_App_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3A04_Earth_Engine_Apps%2F04c_Publishing_the_App_(exercise))

```js
// Add the following labels to the appropriate map
var label1 = ui.Label({value: 'Sentinel-2 Composite',
  style: {'fontSize': '20px', backgroundColor: '#f7f7f7', position:'top-left'}});
var label2 = ui.Label({value: 'Dynamic World Classification',
  style: {'fontSize': '20px', backgroundColor: '#f7f7f7', position:'top-right'}});
```

# Supplement

## Automated GCP Collection for Mangrove Classification

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Dynamic-World%3ASupplement%2FMangrove_GCP_Prep)

{{< code-file "gee_dynamic_world/Supplement/Mangrove_GCP_Prep" js >}}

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

* **Sentinel-2 Level-1C, Level-2A** and **Sentinel-1 SAR GRD**: Contains Copernicus Sentinel data.
* **Dynamic World V1**: Brown, C.F., Brumby, S.P., Guzder-Williams, B. et al. Dynamic World, Near real-time global 10 m land use land cover mapping. Sci Data 9, 251 (2022). doi:10.1038/s41597-022-01307-4
* **Kenya Admin Level 4 boundaries**: Central Bureau of Statistics (CBS), OCHA Regional Office for Southern and Eastern Africa (ROSEA). Downloaded from [https://data.humdata.org/dataset/kenya-admin-level-4-boundaries](https://data.humdata.org/dataset/kenya-admin-level-4-boundaries) 
* **LSIB 2017: Large Scale International Boundary Polygons, Simplified**: United States Department of State, Office of the Geographer
* **FAO GAUL 500m: Global Administrative Unit Layers 2015, Second-Level Administrative Units**: Source of Administrative boundaries: The Global Administrative Unit Layers (GAUL) dataset,
implemented by FAO within the CountrySTAT and Agricultural Market Information System
(AMIS) projects.



# License

The course material (text, images, presentation, videos) is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

The code (scripts, Jupyter notebooks) is licensed under the MIT License. For a copy, see [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)

Kindly give appropriate credit to the original author as below:

Copyright &copy; 2023 Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)


# Citing and Referencing

You can cite the course materials as follows

* Gandhi, Ujaval, 2023. *Hands-on Introduction to Dynamic World* workshop. Spatial Thoughts. [https://courses.spatialthoughts.com/gee-dynamic-world.html](https://courses.spatialthoughts.com/gee-dynamic-world.html)

***
