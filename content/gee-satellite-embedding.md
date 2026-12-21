---
title: "Satellite Embedding Deep Dive (Full Workshop)"
tocDepth: 2
description: "A hands-on workshop for working with the Satellite Embedding dataset in Google Earth Engine."
comments: true
---


<!--- Install package vembedr to get YouTube videos rendered -->


# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=vDWjfW7pylM" >}}
Google [Satellite Embedding Dataset](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL) is a global dataset of pre-computed, analysis-ready geospatial embeddings for each year from 2017 onwards. This dataset was produced by Google DeepMind's AlphaEarth Foundations model and presents a big leap in making remote sensing and climate datasets useful. Along with making existing remote sensing workflows more efficient, this dataset unlocks a range of new use cases. This workshop is designed to help you get started with the dataset in GEE and use it for a variety of applications.
{{< /intro-media >}}

# Setting up the Environment

## Sign-up for Google Earth Engine

If you already have a Google Earth Engine account, you can skip this step.

Visit our [GEE Sign-Up Guide](gee-sign-up.html) for step-by-step instructions.

## Get the Workshop Materials

The workshop material and exercises are in the form of Earth Engine scripts shared via a code repository.

1. [Click this link](https://code.earthengine.google.co.in/?accept_repo=users/ujavalgandhi/GEE-Satellite-Embedding) to open Google Earth Engine code editor and add the repository to your account.
2. If successful, you will have a new repository named `users/ujavalgandhi/GEE-Satellite-Embedding` in the *Scripts* tab in the *Reader* section.

If you do not see the repository in the *Reader* section, click *Refresh repository cache* button in your *Scripts* tab and it will show up.

![](images/gee_satellite_embedding/repository.png "Workshop Repository")
{width="50%"}


# Get the Presentations

The presentation used in this workshop is available as Google Slides.

- Satellite Embedding Deep Dive: [Google Slides](https://docs.google.com/presentation/d/1X0LodVyTO9ou68LiuRMAeUhPYaortMND2x-0Rb1LkzM/edit?usp=sharing)

# Get the Workshop Video

The course is accompanied by a video covering the all the sections. This video is recorded from our live webinar class and is edited to make them easier to consume for self-study. We have 2 versions of the videos:

## YouTube

The video on YouTube is ideal for online learning and sharing. You may also turn on *Subtitles/closed-captions* and adjust the playback speed to suit your preference. [Access the YouTube Video &#8599;](https://youtu.be/vDWjfW7pylM)

## Vimeo

We have also made full-length video available on Vimeo. This video can be downloaded for offline learning. [Access the Vimeo Video &#8599;](https://vimeo.com/1115765849?share=copy)



# Hands-on With Satellite Embedding Dataset

## 01. Visualizing Embeddings


![](images/gee_satellite_embedding/cluster_visualization.jpg "Visualizing a satellite embedding image with 3 clusters")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F01b_Visualizing_Embeddings_(complete))

{{< code-file "gee_satellite_embedding/Hands_On/01b_Visualizing_Embeddings_(complete)" js >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F01c_Visualizing_Embeddings_(exercise))
```
// Exercise

// Delete the geometry
// Draw a geometry for your region of interest
// Try visualizing the embeddings with different bands (A01, A02, A03...)
// Try changing the number of clusters to see different levels of detail
```

## 02. Crop Type Mapping


![](images/gee_satellite_embedding/crop_type_map.jpg "Detected Crop Type Map using Unsupervised Classification")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F02b_Unsupervised_Classification_(complete))

{{< code-file "gee_satellite_embedding/Hands_On/02b_Unsupervised_Classification_(complete)" js >}}

### Exercise


![](images/gee_satellite_embedding/crop_mapping_exercise.png "Crop Mapping Exercise with Satellite Embedding")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F02c_Unsupervised_Classification_(exercise))

{{< code-file "gee_satellite_embedding/Hands_On/02c_Unsupervised_Classification_(exercise)" js >}}

## 03. Mapping Mangroves

![](images/gee_satellite_embedding/mangrove_classification.png "Mangrove Classification with Satellite Embedding Dataset")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F03b_Supervised_Classification_(complete))

{{< code-file file="gee_satellite_embedding/Hands_On/03b_Supervised_Classification_(complete)" lang="js" from=233 >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F03c_Supervised_Classification_(exercise))

{{< code-file "gee_satellite_embedding/Hands_On/03c_Supervised_Classification_(exercise)" js >}}


## 04. Object Detection with Similarity Search


![](images/gee_satellite_embedding/similarity_brick_kiln.png "Detecting Brick Kilns with Similarity Search")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F04b_Similarity_Search_(complete))

{{< code-file file="gee_satellite_embedding/Hands_On/04b_Similarity_Search_(complete)" lang="js" from=19 >}}

### Exercise

![](images/gee_satellite_embedding/similarity_solar_farms.png "Exercise to Map Solar Farms with Similarity Search")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3AHands_On%2F04c_Similarity_Search_(exercise))

{{< code-file file="gee_satellite_embedding/Hands_On/04c_Similarity_Search_(exercise)" lang="js" from=14 >}}

# Supplement


## Similarity Search with Area Filtering

![](images/gee_satellite_embedding/similarity_farm_ponds.png "Similarity Search to Detect Farm Ponds")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?accept_repo=users%2Fujavalgandhi%2FEnd-to-End-GEE&scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3ASupplement%2FSimilarity_Search_with_Area_Filtering)

{{< code-file file="gee_satellite_embedding/Supplement/Similarity_Search_with_Area_Filtering" lang="js" from=27 >}}

## Similarity Search with Negative Examples

![](images/gee_satellite_embedding/similarity_open_plots.png "Similarity Search to Map Open Plots")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?accept_repo=users%2Fujavalgandhi%2FEnd-to-End-GEE&scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3ASupplement%2FSimilarity_Search_with_Negative_Examples)

{{< code-file file="gee_satellite_embedding/Supplement/Similarity_Search_with_Negative_Examples" lang="js" from=35 >}}

## Mapping Surface Water with Unsupervised Classification

![](images/gee_satellite_embedding/surface_water_unsupervised.png "Mapping Surface Water with Unsupervised Clustering")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3ASupplement%2FUnsupervised_Classification_Surface_Water)

{{< code-file "gee_satellite_embedding/Supplement/Unsupervised_Classification_Surface_Water" js >}}

## Mapping Urban Tree Cover with Supervised Classification

![](images/gee_satellite_embedding/urban_tree_cover.png "Mapping Different Types of Vegetation with Embeddings")

[Open in Code Editor &#8599;](https://code.earthengine.google.com/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3ASupplement%2FSupervised_Classification_Urban_Tree_Cover)

{{< code-file file="gee_satellite_embedding/Supplement/Supervised_Classification_Urban_Tree_Cover" lang="js" from=815 >}}

## Clustering Polygons with Embeddings

We can calculate mean value of satellite embeddings within each polygon of a layer and cluster them based on similarity. This approach is useful to group regions by similarity. In the example below, we use the US Census Blocks dataset and cluster the blocks within a city based on satellite embeddings.


![](images/gee_satellite_embedding/census_clusters.png "Clustered Census Blocks by Mean Satellite Embeddings")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Satellite-Embedding%3ASupplement%2FClustering_Census_Blocks)

{{< code-file "gee_satellite_embedding/Supplement/Clustering_Census_Blocks" js >}}

----

# Learning Resources

* Official Tutorials in Google Earth Engine User Guide
  * [Introduction to the Satellite Embedding Dataset](https://developers.google.com/earth-engine/tutorials/community/satellite-embedding-01-introduction)
  * [Unsupervised Classification with Satellite Embedding Dataset](https://developers.google.com/earth-engine/tutorials/community/satellite-embedding-02-unsupervised-classification)
  * [Supervised Classification with Satellite Embedding Dataset](https://developers.google.com/earth-engine/tutorials/community/satellite-embedding-03-supervised-classification)
  * [Regression with Satellite Embedding Dataset](https://developers.google.com/earth-engine/tutorials/community/satellite-embedding-04-regression)
  * [Similarity Search with Satellite Embedding Dataset](https://developers.google.com/earth-engine/tutorials/community/satellite-embedding-05-similarity-search)


# Data Credits
* **Satellite Embedding V1**: The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind.
* **Sentinel-2 Level-1C, Level-2A**: Contains Copernicus Sentinel data.
* **FAO GAUL 500m: Global Administrative Unit Layers 2015, Second-Level Administrative Units**: Source of Administrative boundaries: The Global Administrative Unit Layers (GAUL) dataset, implemented by FAO within the CountrySTAT and Agricultural Market Information System
(AMIS) projects.

# References

* Brown, C. F., Kazmierski, M. R., Pasquarella, V J., Rucklidge, W. J., Samsikova, M., Zhang, C., Shelhamer, E., Lahera, E., Wiles, O., Ilyushchenko, S., Gorelick, N., Zhang, L. L., Alj, S., Schechter, E., Askay, S., Guinan, O., Moore, R., Boukouvalas, A., & Kohli, P.(2025). AlphaEarth Foundations: An embedding field model for accurate and efficient global mapping from sparse label data. arXiv preprint arXiv.2507.22291. [https://arxiv.org/abs/2507.22291](https://arxiv.org/abs/2507.22291)
* Sherrie Wang, George Azzari, David B. Lobell, Crop type mapping without field-level labels: Random forest transfer and unsupervised clustering techniques, Remote Sensing of Environment, Volume 222, 2019, Pages 303-317, ISSN 0034-4257, [https://doi.org/10.1016/j.rse.2018.12.026](https://doi.org/10.1016/j.rse.2018.12.026).
* Houriez, L., Pilarski, S., Vahedi, B., Ahmadalipour, A., Scully, T. H., Aflitto, N., Andre, D., Jaffe, C., Wedner, M., Mazzola, R., Jeffery, J., Messinger, B., McGinley-Smith, S., & Russell, S. (2025, August). Scalable geospatial data generation using AlphaEarth foundations model (arXiv:2508.11739). arXiv. [https://arxiv.org/abs/2508.11739](https://arxiv.org/abs/2508.11739)
* Cordeiro, M. C. R.; Martinez, J.-M.; Peña-Luque, S. Automatic Water Detection from Multidimensional Hierarchical Clustering for Sentinel-2 Images and a Comparison with Level 2A Processors.Remote Sensing of Environment 2021, 253, 112209. [https://doi.org/10.1016/j.rse.2020.112209](https://doi.org/10.1016/j.rse.2020.112209).


# License

The course material (text, images, presentation, videos) is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

The code (scripts, Jupyter notebooks etc.) is licensed under the MIT License. For a copy, see [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)

Kindly give appropriate credit to the original author as below:

Copyright &copy; 2025 Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)


# Citing and Referencing

You can cite the course materials as follows

* Gandhi, Ujaval, 2025. *Satellite Embedding Deep Dive* workshop. Spatial Thoughts. [https://courses.spatialthoughts.com/gee-satellite-embedding.html](https://courses.spatialthoughts.com/gee-satellite-embedding.html)

***
