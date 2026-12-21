---
title: "Introduction to Google Earth Engine (Full Workshop)"
tocDepth: 1
description: "A Hands-on workshop to get started with GEE."
comments: true
---




<!--- Install package vembedr to get YouTube videos rendered -->


# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=K5GTY9sGe5Y&t=28" >}}
This 5-hour hands-on workshop is designed to help participants learn the basics of the Google Earth Engine platform. This beginner-friendly class covers a range of topics to help participants get comfortable with the Code Editor environment and the Google Earth Engine API to implement remote sensing workflows. During the workshop, you will learn how to load, filter, analyze, and export datasets from the Earth Engine Data Catalog. The workshop also covers Map/Reduce programming concepts so you can scale your analysis to large regions and work with time-series data.

Pre-requisites:

* Familiarity with remote sensing datasets and concepts is helpful but not required.
* **No programming background or experience is required.**
{{< /intro-media >}}

# Setting up the Environment

## Sign-up for Google Earth Engine

If you already have a Google Earth Engine account, you can skip this step.

Visit our [GEE Sign-Up Guide](gee-sign-up.html) for step-by-step instructions.

## Get the Course Materials

The course material and exercises are in the form of Earth Engine scripts shared via a code repository.

1. [Click this link](https://code.earthengine.google.co.in/?accept_repo=users/ujavalgandhi/GEE-Introduction) to open Google Earth Engine code editor and add the repository to your account.
2. If successful, you will have a new repository named `users/ujavalgandhi/GEE-Introduction` in the *Scripts* tab in the *Reader* section.
3. Verify that your code editor looks like below

![](images/gee_introduction/repository.png "Code Editor After Adding the Workshop Repository")
{width="50%"}

If you do not see the repository in the *Reader* section, click *Refresh repository cache* button in your *Scripts* tab and it will show up.

## Get the Presentations

The presentation used in this workshop is available as Google Slides.

- Introduction to Google Earth Engine: [Google Slides](https://docs.google.com/presentation/d/1wCinjis7AnC_-yYlMBq2PH94mdHWkZvJQr2Il6MY4Sk/edit?usp=sharing)

## Get the Course Videos

The course is accompanied by a set of professionally edited videos recorded during Geo For Good 2023 conference and available via the Google Earth YouTube channel. [Access the YouTube Playlist &#8599;](https://youtube.com/playlist?list=PLLW-qoCMKQsx62nKon2-0PMtGzkxlwN7k&si=XCRHqWjqNsQkkCBu)


# Part 1: Data Discovery, Processing and Export

## 01. Hello World

{{< video "https://www.youtube.com/watch?v=9ziem4rjNB8" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F01b_Hello_World_(complete))

{{< code-file "gee_introduction/Part_01/01b_Hello_World_(complete)" js >}}


### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F01c_Hello_World_(exercise))

{{< code-file "gee_introduction/Part_01/01c_Hello_World_(exercise)" js >}}

## 02. ImageCollections


{{< video "https://www.youtube.com/watch?v=A0alcolq9tc" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F02b_Image_Collections_(complete))

{{< code-file "gee_introduction/Part_01/02b_Image_Collections_(complete)" js >}}


### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F02c_Image_Collections_(exercise))

{{< code-file "gee_introduction/Part_01/02c_Image_Collections_(exercise)" js >}}

## 03. Filtering ImageCollections

{{< video "https://www.youtube.com/watch?v=8sPY5PW31L0" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F03b_Filtering_Image_Collection_(complete))

{{< code-file "gee_introduction/Part_01/03b_Filtering_Image_Collection_(complete)" js >}}


### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F03c_Filtering_Image_Collection_(exercise))

{{< code-file "gee_introduction/Part_01/03c_Filtering_Image_Collection_(exercise)" js >}}


## 04. Mosaics and Composites

{{< video "https://www.youtube.com/watch?v=GXklbpAn8Dw" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F04b_Mosaics_and_Composites_(complete))

{{< code-file "gee_introduction/Part_01/04b_Mosaics_and_Composites_(complete)" js >}}


### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F04c_Mosaics_and_Composites_(exercise))

{{< code-file "gee_introduction/Part_01/04c_Mosaics_and_Composites_(exercise)" js >}}


## 05. FeatureCollections

{{< video "https://www.youtube.com/watch?v=5roLwHUYh1g" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F05b_Feature_Collections_(complete))

{{< code-file "gee_introduction/Part_01/05b_Feature_Collections_(complete)" js >}}


### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F05c_Feature_Collections_(exercise))

{{< code-file "gee_introduction/Part_01/05c_Feature_Collections_(exercise)" js >}}


## 06. Clipping

{{< video "https://www.youtube.com/watch?v=6BqO_wxB0ZU" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F06b_Clipping_(complete))

{{< code-file "gee_introduction/Part_01/06b_Clipping_(complete)" js >}}


### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F06c_Clipping_(exercise))

{{< code-file "gee_introduction/Part_01/06c_Clipping_(exercise)" js >}}

## 07. Export


{{< video "https://www.youtube.com/watch?v=7wYKd0_iFVw" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F07b_Export_(complete))

{{< code-file "gee_introduction/Part_01/07b_Export_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_01%2F07c_Export_(exercise))

{{< code-file "gee_introduction/Part_01/07c_Export_(exercise)" js >}}

## Quiz 1


Take the short online quiz to recap your understanding of Part-1 of the workshop.

[Launch Quiz-1 &#8599;](https://forms.gle/UBAKJ4yK3zCRHa5u5).

----


# Part 2: Computation in Earth Engine

## 01. Calculating Indices

{{< video "https://www.youtube.com/watch?v=7qj07TRbY10" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F01b_Calculating_Indices_(complete))

{{< code-file "gee_introduction/Part_02/01b_Calculating_Indices_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F01c_Calculating_Indices_(exercise))

{{< code-file "gee_introduction/Part_02/01c_Calculating_Indices_(exercise)" js >}}

## 02. Computation on ImageCollections

{{< video "https://www.youtube.com/watch?v=h_jxVUDPwSQ" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F02b_Computation_on_Image_Collections_(complete))

{{< code-file "gee_introduction/Part_02/02b_Computation_on_Image_Collections_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F02c_Computation_on_Image_Collections_(exercise))

{{< code-file "gee_introduction/Part_02/02c_Computation_on_Image_Collections_(exercise)" js >}}

## 03. Reducing ImageCollections

{{< video "https://www.youtube.com/watch?v=DJ398IQcMt0" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F03b_Reducing_Image_Collections_(complete))

{{< code-file "gee_introduction/Part_02/03b_Reducing_Image_Collections_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F03c_Reducing_Image_Collections_(exercise))

{{< code-file "gee_introduction/Part_02/03c_Reducing_Image_Collections_(exercise)" js >}}

## 04. Reducing Images

{{< video "https://www.youtube.com/watch?v=4QkZwNvI7W8" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F04b_Reducing_Images_(complete))

{{< code-file "gee_introduction/Part_02/04b_Reducing_Images_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F04c_Reducing_Images_(exericse))

{{< code-file "gee_introduction/Part_02/04c_Reducing_Images_(exericse)" js >}}

## 05. Time-Series Charts

{{< video "https://www.youtube.com/watch?v=1vF3lrMFetQ" >}}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F05b_Time_Series_Charts_(complete))

{{< code-file "gee_introduction/Part_02/05b_Time_Series_Charts_(complete)" js >}}

### Exercise

[Try in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Introduction%3APart_02%2F05c_Time_Series_Charts_(exercise))

{{< code-file "gee_introduction/Part_02/05c_Time_Series_Charts_(exercise)" js >}}


## Quiz 2


Take the short online quiz to recap your understanding of Part-2 of the workshop.

[Launch Quiz-2 &#8599;](https://forms.gle/mTCEH26kWzjGUvYb8).


# Learning Resources

{{< video "https://www.youtube.com/watch?v=Rn1zl_FckMM" >}}

* [Google Earth Engine User Guide](https://developers.google.com/earth-engine/)
* [Cloud-Based Remote Sensing with Google Earth Engine: Fundamentals and Applications](https://www.eefabook.org/): A free and open-access book with 55-chapters covering fundamentals and applications of GEE. Also includes YouTube videos summarizing each chapter.
* [Spatial Thoughts OpenCourseWare](https://courses.spatialthoughts.com/)
    * End-to-End Google Earth Engine
    * Google Earth Engine for Water Resources Management
    * Creating Publication Quality Charts with GEE
    * Earth Engine Advanced Concepts


# Data Credits

* **Sentinel-2 Level-1C, Level-2A** and **Sentinel-1 SAR GRD**: Contains Copernicus Sentinel data.
* **FAO GAUL 500m: Global Administrative Unit Layers 2015, Second-Level Administrative Units**: Source of Administrative boundaries: The Global Administrative Unit Layers (GAUL) dataset,
implemented by FAO within the CountrySTAT and Agricultural Market Information System
(AMIS) projects.



# Citing and Referencing

You can cite the course materials as follows

* Gandhi, Ujaval, 2023. *Introduction to Google Earth Engine* workshop. Spatial Thoughts. [https://courses.spatialthoughts.com/end-to-end-gee.html](https://courses.spatialthoughts.com/end-to-end-gee.html)

# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
The course material (text, images, presentation, videos) is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

The code (scripts, Jupyter notebooks) is licensed under the MIT License. For a copy, see [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)

Kindly give appropriate credit to the original author as below:

Copyright &copy; 2023 Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)
{{< /intro-media >}}

***
