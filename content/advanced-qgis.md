---
title: "Advanced QGIS (Full Course)"
description: "Learn Techniques for Automating GIS Workflows and Advanced Visualizations."
comments: true
---





# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=ny-rH9FBpn8&list=PLppGmFLhQ1HIqNiNWxVqs5wBLiA_UrKTQ&index=1" >}}
This class focuses on techniques for the automation of GIS workflows. You will learn techniques that will help you be more productive, create beautiful visualizations and solve complex spatial analysis problems. This class is ideal for participants who already use QGIS and want to take their skills to the next level.

Below are the topics covered in this class

- Processing Framework - Algorithms, Batch processing, and Modeler 
- Animating time-series data
- Creating 3D fly-through from aerial imagery
- Advanced Expressions for enabling faster data editing, fuzzy matching, and more.

Before we do the exercises, it will help you to learn a bit more about open-source and how the QGIS project operates.
{{< /intro-media >}}

# Software

This course is compatible with all recent versions of QGIS 3 and QGIS 4.

Please review [QGIS-LTR Installation Guide](install-qgis-ltr.html) for step-by-step instructions.

# Get the Data Package

The examples in this class use a variety of datasets. All the required layers, project files etc. are supplied to you in the ``advanced_qgis.zip`` file along with your class materials. Unzip this file to the `Downloads` directory. 

Download [advanced_qgis.zip](https://github.com/spatialthoughts/courses/releases/download/data/advanced_qgis.zip).

{{< callout "info" >}}
Note: Certification and Support are only available for participants in our paid instructor-led classes. [Learn more](https://spatialthoughts.com/academy/).
{{< /callout >}}

# Get the Presentations

The presentations used in this course are available as Google Slides and PDF.

- Introduction and Course Overview: [Google Slides](https://docs.google.com/presentation/d/13R-RbR5LJmBr5F-VAN0OXh7fRxRC8olFIl2yrOFgG-w/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Advanced_QGIS_Introduction_and_Course_Overview.pdf)
- Processing Framework: [Google Slides](https://docs.google.com/presentation/d/1Vej8xgY710C-dsxneVXO_6UkXNkcIrYukzgJqxI2j3k/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Advanced_QGIS_Processing_Framework.pdf)
- Spatial Indexing: [Google Slides](https://docs.google.com/presentation/d/1K1lR1JfonxGbmj8rCIVln_WkbWv6-tOYTYHAEJKAiw4/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Advanced_QGIS_Spatial_Indexing.pdf)
- Summary Aggregate Expressions: [Google Slides](https://docs.google.com/presentation/d/1F-gH729oWv4zcCecXd9BYoNdqHr7KaahgMPm_4XCgBY/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Advanced_QGIS_Summary_Aggregate_Expressions.pdf)
- QGIS and AI: [Google Slides](https://docs.google.com/presentation/d/17jpGWy48saj-CXX0mDzCf_exyK-fxgd45MFqjXhIsqo/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Advanced_QGIS_AI.pdf)
- Useful Plugins: [Google Slides](https://docs.google.com/presentation/d/1T02HeNaCHdWD7TuDdy1IrcYycVshd4kDik1WR_11-58/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Advanced_QGIS_Useful_Plugins.pdf)


# Get the Course Videos

The course is accompanied by a set of videos covering the all the modules. These videos are recorded from our live instructor-led classes and are edited to make them easier to consume for self-study. We have 2 versions of the videos:

## YouTube

We have created a YouTube Playlist with separate videos for each section and exercise to enable effective online-learning. [Access the YouTube Playlist &#8599;](https://www.youtube.com/playlist?list=PLppGmFLhQ1HIqNiNWxVqs5wBLiA_UrKTQ)

## Vimeo

We are also making combined full-length video for each module available on Vimeo. These videos can be downloaded for offline learning. [Access the Vimeo Playlist &#8599;](https://vimeo.com/showcase/11232120)


# Concept: Processing Framework

{{< intro-media image="/images/advanced_qgis/processing.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1Vej8xgY710C-dsxneVXO_6UkXNkcIrYukzgJqxI2j3k/edit?usp=sharing" >}}
Processing Framework is the recommended way to run any type of data processing and analysis within QGIS - including tasks such as selecting features, altering attributes, saving layers etc. - that can be accomplished by other means. But leveraging the processing framework allows you to be more productive, fast, and less error-prone.

The Processing Framework consists of the following distinct elements that work together.

- **Processing Toolbox**: Contains individual tools (i.e. algorithms) grouped by providers and functionality. There are hundreds of algorithms available out of the box. They are organized by *Providers*. The tools created by QGIS developers are available as a **Native** QGIS provider. Processing Framework providers an easy way to integrate tools written by other software and libraries such as GDAL, GRASS, and SAGA. QGIS Plugins can also add new functionality via processing algorithms in the toolbox.  
- **Batch Processing Interface**: Allows any processing tool to be executed on multiple layers together.
- **Model Designer**: This allows the user to define the workflow and chain multiple processing steps together using a drag-and-drop mechanism. 
- **History Manager**: Records and stores all executions of algorithms to allow users to reproduce the past analysis.
- **Results Viewer**: An interface to view non-spatial outputs from algorithms - such as tables and charts.
{{< /intro-media >}}

We will learn about each of these through hands-on exercises in the following sections.

# 1. Using Processing Toolbox

This exercise aims is to show how a multi-step spatial analysis problem can be solved using a purely processing-based workflow. This exercise also shows the richness of available algorithms in QGIS that can do sophisticated operations that previously needed plugins or were more complex.

We will work with roads extracted from OpenStreetMap for the state of Karnataka in India. The admin boundary for the state and the districts come from DataMeet.

## 1.1 Extract, Transform and Load

We will learn about some useful processing algorithms for basic data processing operations such as Extract, Transform and Load (ETL). Our goal for this section is to read a road layer and a boundary layer from a GeoPackage and calculate what is the total length of the national highways in a state. We will also see how to append the resulting layer to same GeoPackage.

1. Browse to the data directory and expand ``karnataka.gpkg``. Drag and drop the ``karnataka_major_roads`` layer to the canvas.

![](images/advanced_qgis/etl1.png)

2. The layer ``karnataka_major_roads`` contain all major roads, including national highways, state highways, major arterial roads etc. Select the layer and use the keyboard shortcut **F6** to open the attribute table.

![](images/advanced_qgis/etl2.png)

3. You will notice that the ``ref`` column has information about road designation. As we are interested in only national highways, we can use the information in this column to extract relevant road segments.

![](images/advanced_qgis/etl3.png)

4. You can use tools such as *Select by expression*, export the selected features as a new layer and continue to work. But the processing toolbox providers a much seamless workflow. Search for the algorithm **Extract by expression**.

![](images/advanced_qgis/etl4.png)

5. Enter the following expression to extract the features where the value of the ``ref`` field starts with the letters ``NH``.

{{< callout "info" >}}
We are using *Regular Expression (or RegEx)* to match the field value to a specific pattern. Regular expressions are quite powerful and can be used for many complex data filtering operations. [Here's a good tutorial](https://medium.com/factory-mind/regex-tutorial-a-simple-cheatsheet-by-examples-649dc1c3f285) that explains the basics of regular expressions.
{{< /callout >}}

```
regexp_match("ref", '^NH')
```

![](images/advanced_qgis/etl5.png)

6. You will get a new layer ``Matching Features`` in the Layers Panel. Next, we want to calculate the length of each segment. Search for the keyword *length* in the Processing Toolbox and launch the **Add geometry attributes** algorithm.

![](images/advanced_qgis/etl6.png)

7. The source layer is in the Geographic CRS EPSG:4326. But for the analysis, we want the lengths to be measured in meters/kilometers. The algorithm provides us with a handy option to calculate the distances in elliposidal math - which is ideal for layers in the geographic CRS. Select ``Matching features`` as the *Input layer* and *Calculate using* **Ellipsoidal Calculations**. Click *Run*.

{{< callout "info" >}}
To use Elliposal Calculations, you must have a valid ellipsoid set in in Project &rarr; Properties &rarr; General.
{{< /callout >}}

![](images/advanced_qgis/etl7.png)
{width="60%"}

8. A new layer named ``Added geometry info`` with an additional field called ``length`` will be added to the Layers panel. The distances in this field are in meters. Let's convert them to kilometers. You may reach out to the trusty QGIS field calculator to add a new field. That's a perfectly valid way - but as mentioned earlier, there is a *processing* way to do things which is the preferred way. Search and open the **Vector table &rarr; Field Calculator** processing algorithm instead.

![](images/advanced_qgis/etl8.png)

9. Select ``Added geometry info`` layer as *Input layer* and **length_km** as the *Field name*. Enter the following expression and click *Run*.

```
"length"/1000
```

![](images/advanced_qgis/etl9.png)

10. A new layer ``Calculated`` with the field ``length_km`` will be added to the Layers panel. Now we are ready to find out the answer. We just need to sum up the values in the ``length_km`` field. Use the **Vector analysis &rarr; Basic Statistics for Fields** algorithm.

![](images/advanced_qgis/etl10.png)

11. In the *Basic Statistics for Fields* dialog, select ``Calculated`` as the *Input layer* and ``length_km`` as the *Field to calculate statistics on*. Click *Run*. 

![](images/advanced_qgis/etl11.png)

12. It will generate a new temporary layer ``Statistics``. You can view the *Attribute Table* of the layer to view the statistics in a table format. The result will also be displayed in the *Results Viewer*. The panel will contain the link to an HTML file containing the statistics. The **Sum** contains the total length of national highways in the state. 

![](images/advanced_qgis/etl12.png)

13. The final layer is called ``Calculated`` and is a temporary memory layer. Let's save it to the disk so we can use it later. The layer contains many fields which are not relevant to us, so let's delete some columns before saving them. The *classic* way to do this is to toggle editing and use the *Delete Column* button from the Attribute Table. If you wanted to rename/reorder certain fields, that needed a plugin. But now, we have a really easy processing algorithm for just that. Search and launch the **Vector table &rarr; Refactor Fields** algorithm. 

![](images/advanced_qgis/etl13.png)

14. Select ``Calculated`` as the *Input layer*. In the *Field mapping* widget, select rows for the fields you want to delete and click the *Delete sected field* button to delete them. Next, click the *...* button next to *Refactored* and select *Save to GeoPackage...*. 

![](images/advanced_qgis/etl14.png)

15. Browse to the data package and select the ``karnataka.gpgkg`` as the source. Enter ``national_highways`` as the *Layer name*. Click *Run*.

{{< callout "info" >}}
On MacOS, when you select an existing geopackage, there is an incorrect prompt that warns that the geopackage will be overwritten. You can ignore it. See more details in [this bug report](https://github.com/qgis/QGIS/issues/49351).
{{< /callout >}}

![](images/advanced_qgis/etl15.png)

16. The layer ``national_highways`` will created with the clean attribute table and will get saved as a new layer in the the existing geopackage ``karnataka.gpkg``.

![](images/advanced_qgis/etl16.png)


We have now finished the first part of this exercise. Your output should match the contents of the `Processing_Tools_Checkpoint1.qgz` file in the `solutions` folder.


### 1.1.1 Challenge

There are many features in the ``national_highways`` layer where the `"name"` attribute is **NULL**. Find an appropriate algorithm from the Processing Toolbox to create a new layer with the features having NULL values removed.

![](images/advanced_qgis/challenge_1_1_1.png)

**Bonus Challenge**

Can you extract roads with names like *1st Main Road*, *23rd Main Road*, *2nd Main Road* etc. from the ``karnataka_major_roads`` layer? Use the `regexp_match()` function and come up with a regular expression that matches desired names of the pattern while avoiding matches such as *Banneghatta Main Road* (no number before Main Road).

* You can extract the features by matching the pattern in the `"name"` attribute. Prompt your favorite LLM to help you build a regular expression.
* Regular expressions can have the `\` character - which is a reserved character in QGIS expression engine. You can escape it be prefixing it by another `\`. i.e. `\d+` should be written as `\\d+`.

{{< callout "warning" >}}
Make sure to run the query on the ``karnataka_major_roads`` layer
{{< /callout >}}

![](images/advanced_qgis/challenge_1_1_1_bonus.png)

## 1.2 Spatial Overlay and Summary Statistics

We achieved the goal of the exercise, but we can explore the results a bit better if we can break down the results into a smaller administrative unit. Let's try to calculate the length of national highways for each district in the state. This will require us to perform a spatial overlay.


1. Add the ``karnataka_districts`` layer from the ``karnataka.gpkg`` file. This layer contains the geometry of each district along with its name in the **DISTRICT** field.


![](images/advanced_qgis/overlay1.png)

2. We want to calculate the length of national highways in each polygon of the ``karnataka_districts`` layer. This can be done using the **Vector analysis &rarr; Sum line lengths** algorithm. This algorithm calculates the ellipsoidal length of all segments within each polygon. Search and locate it in the Processing Toolbox. Double-click to Open it. 

{{< callout "info" >}}
If you wish to calculate lengths in a specific projection, reproject both the layers to the desired CRS. Then use the *Intersection* algorithm to overlay the polygon layer on the roads, calculate new lengths using *Add Geometry Attributes*, followed by *Statistics by Categories* to sum lengths by the district column.
{{< /callout >}}

![](images/advanced_qgis/overlay2.png)

3. For *Polygons*, select the ``karnatka_districts`` layer. For *Lines*, select the ``national_highways`` layer. Keep other options to their default value and click *Run*.

![](images/advanced_qgis/overlay3.png)

4. The new layer ``Line length`` now has lengths in the **LENGTH** field. As the length was calculated were done using ellipsoidal calculations, the units are in meters. We can convert it to kilometers. Search and open the *Field Calculator* processing algorithm. 

![](images/advanced_qgis/overlay4.png)

5. Select ``Line length`` as the *Input layer* and enter `length_km`as the *Field name*. Enter the following expression.

```
"LENGTH"/1000
```

![](images/advanced_qgis/overlay5.png)

6. Next, click the *...* button next to *Calculated* and select *Save to GeoPackage...*. Save the layer to the ``karnataka.gpkg`` as a layer named ``national_highways_by_districts``. Click *Run*. 

![](images/advanced_qgis/overlay6.png)


7. The output layer ``national_highways_by_districts`` now has the the ``length_km`` column for each district. The layer is also saved as a new layer in the the existing geopackage ``karnataka.gpkg``.

![](images/advanced_qgis/overlay7.png)

Note that we did data processing, spatial analysis and statistical analysis - all using just processing algorithms in a fast, reproducible and intuitive workflow. We have now finish the first part of this exercise. Your output should match the contents of the `Processing_Tools_Checkpoint2.qgz` file in the `solutions` folder.

### 1.2.1 Challenge

Apply the following formatting changes on the ``national_highways_by_districts`` layer and save it to ``karnataka.gpkg`` as a new layer ``national_highways_by_districts_formatted``.

* Rename the **DISTRICT** field to **district**.
* Rename the **length_km** field to **total_length**.
* Round the lengths in the **total_length** field to nearest integer using the `round()` function.
* Delete all remaining fields.

![](images/advanced_qgis/challenge_1_2_1.png)

Hint: You can apply an expression on a field in the *Refactor Fields* algorithm by entering it in the *Source Expression* column.

# 2. Batch Processing

So far we have run the algorithm on 1 layer at a time. But each processing algorithm can also be run in a **Batch** mode on multiple inputs. This provides an easy way to process large amounts of data and automate repetitive tasks.

The batch processing interface can be invoked by right-clicking any processing algorithm and choosing **Execute as Batch Process**.

## 2.1 Clip Multiple Layers

We will take multiple country-level data layers and use the batch processing operation to clip them to a state polygon in a single operation.

1. Open the **batch_processing** project.

![](images/advanced_qgis/batch01.png)

2. Next, right-click on the ``state boundary`` layer, and click **Zoom to Layer**.

![](images/advanced_qgis/batch02.png)

3. Now that we have centered on our area of interest,select the ``places`` layer. Go to the the **Processing** menu and select **toolbox**. Now in *Processing Toolbox*, search for **clip**, and locate the **Vector overlay &rarr; Clip** algorithm.  

![](images/advanced_qgis/batch03.png)

4. Right-click and select **Execute as Batch Process..**.

![](images/advanced_qgis/batch04.png)

5. In the *Batch processing - Clip* dialog box, click the *Autofill...* under the *Input layer* column and choose *Select from Open Layers..*. 

![](images/advanced_qgis/batch05.png)

6. Select all data layers except ``state_boundary`` and ``places`` then click **OK**. The ``places`` layer is on the top and it gets selected by default. We won't select it manually to avoid repetition. 

![](images/advanced_qgis/batch06.png)

7. Under *Overlay Layer* select the **state_boundary** layer.

![](images/advanced_qgis/batch07.png)

8. Then click the drop-down button near *Autofill...*  and choose to **Fill Down**. This will auto-populate all the *Overlay Layer* with the ``state_boundary`` layer. 

![](images/advanced_qgis/batch07.png)

9. Under *Clipped*, click *...* button and select *Select File/Folder* to add the output filenames. 

![](images/advanced_qgis/batch07.png)

10. In the *Save File* dialog box, enter the *File name* as ``clipped_``. This is just the prefix of the name that you will auto-complete in the next step. Select **GPKG files (.gpkg)** in  *Save as type*. Click **Save**.

![](images/advanced_qgis/batch10.png)

11. Next, you will be prompted to choose the *Autofill settings*. Select to **Fill with parameter values** as the *Autofill mode*, and **Input layer** as the *Parameter to use*. Click **OK**. 

![](images/advanced_qgis/batch11.png)

12. Each *Clipped* column will now have the output filenames filled in. The output file name is the result of the chosen prefix and the autofill settings. Make sure the *Load layers on completion* box is checked and click *Run*.

{{< callout "warning" >}}
Ensure that you do not have any duplicate inputs in the batch processing dialog at this stage.
{{< /callout >}}

![](images/advanced_qgis/batch12.png)

13. The resulting clipped layers will be added to the *Layers panel*. Turn off all previous layers in the Layers panel to see the results clearly. We can now combine all the clipped layers into a single *geopackage* file for ease of sharing. Now in the *Processing Toolbox*, search and select the **Database &rarr; Package Layers**.

![](images/advanced_qgis/batch13.png)

14. In the *Package Layers*  dialog box, in *Input layers* choose all the clipped layers and in *Destination GeoPackage* click *...* and select **Save to File...**. Then save the file as ``clipped.gpkg``. Click **Run**.

![](images/advanced_qgis/batch14.png)

15. Now a new ``clipped.gpkg`` geopackage layer will be created with all the clipped layers in it. 

![](images/advanced_qgis/batch15.png)

Your output should match the contents of the `Batch_Processing_Checkpoint1.qgz` file in the `solutions` folder.

### 2.1.1 Challenge

Reprojected all the clipped layers to a UTM projection. You can reproject all the layers to the CRS **WGS84 / UTM zone 43N EPSG:32643**. Save the reprojected layers to the same GeoPackage ``clipped.gpkg`` 

![](images/advanced_qgis/challenge_2_1_1.png)

# 3. Model Designer

GIS Workflows typically involve many steps - with each step generating intermediate output that is used by the next step. If you change the input data or want to tweak a parameter, you will need to run through the entire process again manually. Fortunately, Processing Framework provides a model designer that can help you define your workflow and run it with a single invocation. You can also run these workflows as a batch over a large number of inputs.

## 3.1 Workflow Automation

National Geospatial-Intelligence Agency’s Maritime Safety Information portal provides a shapefile of all incidents of maritime piracy in the form of Anti-shipping Activity Messages. We can create a density map by aggregating the incident points over a global hexagonal grid.

The steps needed to create a hex-bin layer suitable for visualization is as follows:

- Reproject the input to an equal-area projection
- Create a global hexagonal grid layer
- Select all grids that intersect with at least 1 point
- Count points within each grid
 
We will now learn how to build a model that runs the above processing steps in a single workflow.

1. Open the **maritime_piracy** project.

![](images/advanced_qgis/modeler1.png)

2. Launch the modeler from **Processing &rarr; Model Designer** 

![](images/advanced_qgis/modeler2.png)

3. In the Processing Modeler dialog, locate the *Model Properties* panel. Enter ``piracy_hexbin`` as the Name of the model. Note that there is a History panel in the bottom left, which keeps track of all the work done in Model Builder. Click the Save button.

![](images/advanced_qgis/modeler3.png)

4. Save the model as ```piracy_hexbin```. Also, check the folder in which it is being saved. *Processing &rarr; models*, from this location QGIS will read the model by default. 

![](images/advanced_qgis/modeler4.png)

5. Now, we can start building a graphical model of our processing pipeline. The Processing modeler dialog contains a left-hand panel and the main canvas. On the left-hand panel, locate the Inputs panel listing various types of input data types. Scroll down and select the **+ Vector Layer** input. Double-click it add it to the model. Enter **Input Points** as the *Description* and **Point** as the *Geometry type*. This input represents the piracy incidents point layer.

![](images/advanced_qgis/modeler5.png)


6. Next, add another **+ Vector Layer** input to the model. Enter **Base Layer** as the *Description* and **Polygon** as the *Geometry type*. This input represents the natural earth global land layer in which we will use as the extent of the grid layer.

![](images/advanced_qgis/modeler6.png)

7. As we are generating a global hexagonal grid, we can ask the user to supply us with the grid size as an input instead of hard-coding it as part of our model. This way, the user can quickly experiment with different grid sizes without changing the model at all. Select a **+ Number** input and add it to the model. Enter **Grid Size** as the Parameter name, **Integer** as the Number Type, **200000** as Default Value, and click OK.

![](images/advanced_qgis/modeler7.png)

8. Now that we have our user inputs defined, we are ready to add processing steps. All of the processing algorithms are available to you under the *Toolbox* tab. The first step in our pipeline will be to reproject the base layer to the Project CRS. Search for the **Reproject layer** algorithm and double-click to add it to the model.

![](images/advanced_qgis/modeler8.png)

9. Select the *Reproject layer* box to open the configuration panel.

![](images/advanced_qgis/modeler9.png)


10. In the configuration dialog, change the input type to  **Model Input** for the *Input layer* and select **Base Layer**. 

![](images/advanced_qgis/modeler10.png)

11. Check the Use **project CRS** as the *Target CRS*. In the Processing Modeler canvas, you will notice a connection appear between the ```Base Layer``` input and the ```Reproject layer``` algorithm. This connection indicates the flow of our processing pipeline. 

![](images/advanced_qgis/modeler11.png)

12. The next step is to create a hexagonal grid. Search for the **Create grid** algorithm and drag it to the canvas. In the *Create grid* dialog, choose **Hexagon (polygon)** as the *Grid type*. Click the button under *Grid extent* and select **Algorithm Output**. Choose **'Reprojected' from algorithm 'Reproject layer'** as the grid extent.

![](images/advanced_qgis/modeler12.png)

13. Select **Model input** by clicking the button under *Horizontal Spacing* and *Vertical Spacing* choose **Grid Size**. Make sure the **Use project CRS** button is checked under *Grid CRS*.

![](images/advanced_qgis/modeler13.png)

14. At this point, we have a global hexagonal grid. The grid spans the full extent of the base layer, including land areas and places where there are no points. Let us filter out those grid polygons where there are no input points. Search for the **Extract by location** algorithm under the *Toolbox* tab and add it to the model.

![](images/advanced_qgis/modeler14.png)

15. Select **Algorithm Output** from the icon below *Extract features from*. Now choose **'Grid' from the algorithm 'Create Grid'**. For *Where the features(geometric predicate)*, leave the default value of **Intersect**. Finally, for *By comparing to the features from*, select **Model input** and choose **Input Points**.

![](images/advanced_qgis/modeler15.png)

16. Now, we have only those grid polygons that contain some input points. To aggregate these points, we will use the **Count points in polygon** algorithm. Search for it under the *Toolbox* tab and add it to the model. For *Polygons*, select **Algorithm Output** by clicking the button under *Polygons* and choose **'Extracted (location)' from algorithm 'Extract by location'**. For *Points*, Select **Model Input** by clicking the button under *Points* and choose **Input Points**. As this will be our output layer, enter the name of *Count* as **Aggregated**.

![](images/advanced_qgis/modeler16.png)

17. The model is now complete. Click the *Save* button. You can click the **-** button for any boxes to hide their inputs or outputs. 

![](images/advanced_qgis/modeler17.png)

18. We can run the model to execute our workflow. Click the *Run model* button.

![](images/advanced_qgis/modeler18.png)

19. Our *Base Layer* is the ``ne_10m_land`` and the *Input Points* layer is ``ASAM_events``. The Grid Size needs to be specified in the units of the selected CRS. Enter ``100000`` as the Grid Size. Grid size is in the unit of the current CRS, which is meters. Click Run to start the processing pipeline.

![](images/advanced_qgis/modeler19.png)

20. Once the process finishes, you will see the model connections will get updated with the number of features passed through each step. click Close.

![](images/advanced_qgis/modeler20.png)

21. Switch to the main QGIS window. You will see a new layer ``Aggregated`` loaded as the result of the model. As you explore, you will notice the layer contains an attribute called *NUMPOINTS* containing the number of piracy incidents points contained within that grid feature. 

![](images/advanced_qgis/modeler21.png)

22. To ensure that you are always able to reproduce your results, it is recommended to bundle the model in your project. The modeler interface has a button **Save model in project**. Click on it to embed the model in your QGIS project file.

![](images/advanced_qgis/modeler22.png)

23. Once the model is embedded, Whenever you open the project, the model will be available to the user under the **Project models** in the Processing Toolbox.

![](images/advanced_qgis/modeler23.png)

Your output should match the contents of the `Modeler_Checkpoint1.qgz` file in the `solutions` folder. You can right-click the ``piracy_hexbin`` model and select *Edit Model...* to open model in the Model Designer.


### 3.1.1 Challenge

Add a step to extract the grid with the highest piracy incidents. 

Hint: The expression ``maximum("NUMPOINTS")`` will give you the highest value contained in the ``"NUMPOINTS"`` field. Use it to build your complete expression.

![](images/advanced_qgis/challenge_3_1_1.png)

## Concept: Spatial Indexing

{{< intro-media image="/images/advanced_qgis/spatial_indexing.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1K1lR1JfonxGbmj8rCIVln_WkbWv6-tOYTYHAEJKAiw4/edit?usp=sharing" >}}
When you ran your model, you may have noticed a warning message **No spatial index exists for the input layer, performance will be severely degraded**. This is because certain spatial queries make use of a spatial index and QGIS warns you when having a spatial index can speed up your operations. PostGIS documentation has a good [overview of spatial indexes](https://postgis.net/workshops/postgis-intro/indexing.html) and why they are important.

You can compare a *spatial index* to a book *index*. When you want to search for a particular term, rather than scanning each page sequentially, you can speed up your search by looking up the index and directly going to the pages where the word appears. Spatial indexes work in similarly. You spent the effort once to create the index and all subsequent operations can make use of it. When you create a spatial index, each feature's bounding box is used to establish its relationship with other features. This is stored alongside the dataset and can be used by algorithms. When trying to determine spatial relationships, the algorithms speed-up the look-up using the following *two-pass* method:

* Step 1: Use the spatial index to determine which target features' bounding boxes intersect with the source feature's bounding box. Since the spatial index already has computed this - this is very fast. The result is a list of candidate features.
* Step 2: Now that there is a small subset of candidate features, iterate over them and use their full geometry to evaluate exact intersections. 

For large datasets, this approach helps reduce the processing time significantly.
{{< /intro-media >}}

## 3.2 Using Spatial Index


1. QGIS has built-in tools to create and use spatial indexes. Let's see how we can create a spatial index for a layer and use it in our model. Right-click the model in the Processing Toolbox and select *Edit Model...*.

![](images/advanced_qgis/spatialindex01.png)

2. Search for **Create spatial index** under the *Toolbox* tab and add it to the model.

![](images/advanced_qgis/spatialindex02.png)

3. Choose **Algorithm output** from the button below *Input Layer*, and select **“Grid” from algorithm “Create Grid”.** Click OK.

![](images/advanced_qgis/spatialindex03.png)

4. You will see that the newly added ```Create spatial index``` algorithm is connected to the ```Create grid``` algorithm. But the workflow should be, **Create grid &rarr; Create spatial index &rarr; Extract by location**. Select the ```Extract by location``` algorithm on the model canvas. In the *Configuration* panel on the right, expand *Extract features from* and select **"Indexed Layer” from algorithm “Create spatial index”**. 

![](images/advanced_qgis/spatialindex04.png)

5. Now you will see the model diagram updated with the ```Create spatial index``` algorithm connected between ```Create grid``` and ```Extract by location```. Click *Save model*. 

![](images/advanced_qgis/spatialindex05.png)

6. Let's rerun the model now. Select **ne_10m_land** as *Base Layer*, **200000** as *Grid size* and **ASAM_events** as *Inputs Points*. Click Run. 


![](images/advanced_qgis/spatialindex06.png)

7. In this instance we got the execution finished under a second (The exact time will vary depending on your computer configuration) and the warning about the spatial index is no longer present.

![](images/advanced_qgis/spatialindex07.png)

Your output should match the contents of the `Modeler_Checkpoint2.qgz` file in the `solutions` folder.

### 3.2.1 Challenge

Can you change the model so that instead of entering the grid size in meters, the user can enter the size in kilometers? 

![](images/advanced_qgis/challenge_3_2_1.png)
{width="50%"}

Hint: The **Create Grid** algorithm expects the size in meters, so you will have to convert the input to meters. Instead of using *Model Input*, use *Pre-calculated Value* to enter an expression.

## 3.3 Enabling Reproducible Workflows

GeoPackage is an open and flexible data format that makes data management simple. We saw how you can package multiple layers in a GeoPackage. We will now learn how to embed QGIS projects inside of a goepackage.

QGIS projects contain information of layer configuration, symbology, label positions and even models. We can make the reproducing your workflow even easier by embedding the QGIS Project in the same geopackage containing the source layers.

1. Now, lets save this project in ``martime_piracy.gpkg`` geopackage. Click **Project &rarr; Save To &rarr; GeoPackage...**. 

![](images/advanced_qgis/package01.png)

2. In the *Save project to GeoPackage* dialog box, click ... to browse to the ``martime_piracy.gpkg`` file and select it. Enter project name as ``martime_piracy`` and click **OK**.

![](images/advanced_qgis/package02.png)

3. The current QGIS project is now saved inside the geopackage ``martime_piracy.gpkg``. You now have just 1 GeoPackage file that contains all your input layers, styles, project and models. Sharing this 1 file will enable anyone to reproduce your output using the embedded model and layers.

![](images/advanced_qgis/package03.png)

## 3.4 Learn more

See the resources and tutorials below to learn more about advanced use cases and workflows using the Model Designer.

* [Workflow Automation with QGIS: Case Studies and Tips](https://www.youtube.com/watch?v=82RmkotU1gU): FOSS4G 2025 talk The talk featuring real-world case studies that showcase how the QGIS Model Designer was used to automate complex workflows across a variety of use cases.
* Step-by-step Tutorials
  * [Creating QGIS Models with Optional Inputs and Conditional Processing](https://spatialthoughts.com/2024/11/29/qgis-coditional-input-model/)
  * [Rendering Print Layouts from QGIS Models](https://spatialthoughts.com/2024/04/08/rendering-print-layouts/)
  * [Running QGIS Processing Tools on the Command Line with qgis_process](https://spatialthoughts.com/2022/07/30/qgis_process_command_line/)

# Assignment

The following assignment is designed to help you practice the skills learnt so far in the course and explore automation using the model designer.

Your task is to create a model called **Calculate Highway Statistics** that will automate the workflow outlined in the previous section [1. Using Processing Toolbox](#using-processing-toolbox).

Your model is expected to take following 3 inputs

* *Roads Layer*: A vector layer of the road network. i.e. `karnataka_major_roads`.
* *Admin Boundaries Layer*: A vector layer containing admin boundaries. i.e. `karnataka_districts`
* *Highway Type*: An enum input with 2 options: *National Highway* and *State Highway*.

![](images/advanced_qgis/assignment1.png "Model Inputs")
{width="50%"}

The model should take the input and calculate the total length of highways in each admin polygon. The result should be a formatted table containing 2 columns: `district` and `total_length`. Test the model on the layers provided in the `karnataka.gpkg` file in the data package.

![](images/advanced_qgis/assignment2.png "Expected Model Output")
{width="50%"}

**Tips and Best Practices**:

* Test your model at each step. After adding an algorithm, enter a name for the output, save the model and run it. The output will be loaded in QGIS. Ensure the generated output is as expected. If you get an error, fix it before adding another step.
* You need to extract the correct type of highways from the roads layer based on the model input for the parameter *Highway Type*. If the selected type is **National Highway**, you must extract the features with `ref` column values  starting with **NH**.  If the selected type is **State Highway**, you must extract the features with `ref` column values  starting with **SH**. You may use either `if` or the `CASE` conditionals to build your expression.
* The *Enum* input type is used to define a set of pre-selected values that the user can pick from. The values are displayed as strings, but in the algorithm they are stored as integers. If the user selected the first option - its value will be 0. The second option will have the value 1 and so on.
* The *Refactor Fields* algorithm will need to be configured manually in the modeler. The input to that algorithm is an intermediate layer which has not been generated yet, so the model cannot pre-fill the values. Configure that algorithm from the main QGIS window and copy the parameter values from there.
* Use *Modeler Tools &rarr; Raise message* algorithm to display the value of any variable during the model execution.

**Starter Model**: The hardest part of the assignment is to take the Enum input and write an expression to extract the appropriate highway type. We encourage you to try to figure this out yourself. If you struggle with this, you can download the [`assignment_hint.model3`](https://drive.google.com/uc?export=download&id=1GMF_YfsvpHmex22WdNC6b0Fx5PsFPttQ) file which has the first step configured. You will need to add the remaining steps to complete the model. You can open this downloaded file from the *Processing Toolbox Menu &rarr; Models &rarr; Open Existing Model*.


# 4. 2D Animations

{{< intro-media image="/images/advanced_qgis/maritime_piracy_animation.png" >}}
Time is an important component of many spatial datasets. Along with location information, time providers another dimension for analysis and visualization of data. If you are working with a dataset that contains timestamps or have observations recorded at multiple time-steps, you can easily visualize it using the **Temporal Controller** in QGIS 3.14 or above.

We will continue to work with the maritime piracy dataset. First, we will create a heatmap visualization and then animate the heatmap to show how the piracy hot-spots have changed over the past 2 decades.

[View Animated GIF &#8599;](images/advanced_qgis/maritime_piracy_animation.gif)
{{< /intro-media >}}

## 4.1 Animated Temporal Navigation


1. Open the **maritime_piracy** project from the data package. There are thousands of incidents and it is difficult to determine with more piracy. Rather than individual points, a better way to visualize this data is through a heatmap. Select the ``ASAM_events`` layers and click the **Open the layer Styling Panel** button in the Layers panel. Click the **Single symbol** drop-down. 

![](images/advanced_qgis/2d01.png)

2. In the renderer selection drop-down, select **Heatmap** renderer. Next, select the **Viridis** color ramp from the Color ramp selector. Adjust the Radius value to **5.0.** At the bottom, expand the *Layer Rendering* section and adjust the opacity to **75.0%**. This gives a nice visual effect of the hotspots with the land layer below.

![](images/advanced_qgis/2d02.png)

3. Now let’s animate this data to show the yearly map of piracy incidents. Right click on ``ASAM_event`` layer, and choose *Properties.*

![](images/advanced_qgis/2d03.png)

4. In the layer properties dialog box,  select the *Temporal Settings* tab and enable it by clicking the checkbox.

![](images/advanced_qgis/2d04.png)

5. The source data contains an attribute ``dateofocc`` - representing the date on which the incident took place. This is the field that will be used to determine the points that are rendered for each time period. Select **Single Field with Data/Time** in *Configuration* Drop down menu, **dateofocc** as Field. Click *OK*.

![](images/advanced_qgis/2d05.png)

6. Now a *Clock symbol* will appear next to the layer name. Click on the **Temporal Control Panel** (Clock icon) from Map Navigation Toolbar. 

![](images/advanced_qgis/2d06.png)

7. Click on the *Animated Temporal Navigation* (play icon).

![](images/advanced_qgis/2d07.png)

8. By default,  the date range is set to the current date. Click *Set to Full Range* button to set the date range from the dataset.

![](images/advanced_qgis/2d08.png)

9. Adjust the start and end dates to be **2000-01-01** to **2017-12-31** respectively. Set the *Step* to **1** **years**. Click *play* button to start rendering.

![](images/advanced_qgis/2d09.png)

10. It will be useful to add a label to the animation showing the date of the animation frame being displayed. We can use the *Title Decoration* to place that label. Go to **View &rarr; Decorations &rarr; Title Label Decorations.** Click the checkbox to enable it and then the **Insert an Expression** button.

![](images/advanced_qgis/2d10.png)

11. Enter the following expression to display the year and click *OK*.

```
format_date(@map_start_time, 'yyyy')
```

![](images/advanced_qgis/2d11.png)

12. Select font size as **25**, set background color as **white.** In placement choose **Top Center.** Now click *OK*.

![](images/advanced_qgis/2d12.png)

13. Now when you play the animation, the label text will display the corresponding year as the label.

![](images/advanced_qgis/2d13.png)

Your output should match the contents of the `2DAnimation_Checkpoint1.qgz` file in the `solutions` folder.

### Challenge 4.1.1

Update the heatmap to use a weight field. We want to give more importance to more serious attacks. We can use the Hostility Description contained in the **hostility_D** field of the `ASAM_events` layer and assign weights to different types of events. Once created, style the new layer using the *Heatmap* renderer with the *weight* value.

Hint: Use the *Field Calculator* algorithm to create a new layer with a field called `weight`. You can use the expression below to assign different weights to each category.

```
CASE 
WHEN  "hostilit_D" = 'Suspicious Approach' THEN 1
WHEN  "hostilit_D" = 'Kidnapping' THEN 2
WHEN  "hostilit_D" = 'Pirate Assault' THEN 5 
WHEN  "hostilit_D" = 'Naval Engagement' THEN 10 
ELSE 1
END
```

## 4.2 Exporting Animation


1. To export these as images and convert them as GIF select the **Export Animation** (save icon) in the Temporal controller window.

![](images/advanced_qgis/export01.png)

2. Choose the directory to save the images and click *Save*.

![](images/advanced_qgis/export02.png)

3. Once the export finishes, you will see PNG images for each year in the output directory. 

![](images/advanced_qgis/export03.png)

## 4.3 Creating a GIF

Now let’s create an animated GIF from these images. There are many options for creating animations from individual image frames.  We like [ezgif.com](https://ezgif.com/maker)] for casual users and [ImageMagick](https://imagemagick.org/) for power users.


### 4.3.1 Create a GIF with EzGIF

1. Visit [https://ezgif.com/maker](https://ezgif.com/maker) and click *Choose Files* and select all the .png files. Once selected, click *Upload* buton.

![](images/advanced_qgis/ezgif1.png)

2. Once uploaded, adjust the **Delay time** to be **100** milliseconds and click the *Make a GIF!* button.

![](images/advanced_qgis/ezgif2.png)

3. The GIF will be created and shown on the page. Click the *Save* button to download it.

![](images/advanced_qgis/ezgif3.png)

### 4.3.2 Create a GIF with ImageMagick

For exporting large animations, it is preferable to compose the individual frames to a GIF on your own machine. [ImageMagick](https://imagemagick.org/) is a free and open-source command-line tool that is widely used for bulk image processing. You can [Download and Install](https://imagemagick.org/script/download.php) it on your system. Once installed, it can be run from Windows Command Prompt or a Mac/Linux Terminal. Navigate to the directory containing exported image frames using the `cd` command and run the following command to create the GIF.

```
magick -delay 50 -loop 0 *.png animation.gif
```

![](images/advanced_qgis/imagemagick.png)

### Challenge 4.2.1

Export your animation and create an animated GIF showing the changes in piracy hotspots over time.

## 4.3 Animating GPS Tracks

GPS tracks have become ubiquitous in modern life. With GPS built-into most phones, many of us capture the tracks while running or biking outdoors. Cab companies use GPS tracks collected during the trip to determine fares. Delivery and logistics companies store and analyze millions of GPS tracks from their assets to derive location intelligence. 

We will now learn how to collect a GPS track and create an animation from it. We will produce an animation that looks like shown below.

{{< figure src="/images/advanced_qgis/gps_animation.png" caption="[View Animated GIF &#8599;](images/advanced_qgis/gps_animation.gif)" >}}


### 4.3.1 Collecting a GPS Track

We encourage you to collect your own GPS track for this exercise. You can collect a GPS track from a smartphone and download it to your computer. The default format for storing GPS tracks is [GPS Exchange Format (GPX)](https://en.wikipedia.org/wiki/GPS_Exchange_Format). It is a XML-based text format that allows storing points, tracks and routes in a single file. You can use any of the options below to capture your track.

- Android: There are many GPS logger apps. We recommend the open-source [GPS Logger app](https://www.basicairdata.eu/projects/android/android-gps-logger/).
- iOS: A good free and open-source app is the [Open GPX Tracker](https://apps.apple.com/app/open-gpx-tracker/id984503772) for your iPhone.
- Strava: You can also record your activity using the popular fitness tracking app [Strava](https://www.strava.com/). Once the activity is uploaded, you can use the [GPX Export](https://support.strava.com/hc/en-us/articles/216918437-Exporting-your-Data-and-Bulk-Export#h_01GDP2JB35R4ECM0E6YAH316B9) option to download a GPX file.

If you do not have your own data, you can use the ``sample_gps_track.gpx`` file from your data package.

### 4.3.2 Loading a Basemap

We will use a dark-themed [Carto Basemap](https://carto.com/basemaps/) for our animation. Using the Carto basemaps require a free API key. The following steps show the process of obtaining an API key and adding the Dark Matter basemap in QGIS.

1. Visit [https://carto.com/basemaps/apikey/](https://carto.com/basemaps/apikey/) and sign-up for a free API key. You can choose the following details when signing up. Fill the form and click the *Request an API key* button. An API key will be sent to you on your email address within a few minutes. Once you have the API key, proceed to the next step.

  |                                                         |                                                        |
  |---------------------------------------------------------|--------------------------------------------------------|
  | *Which domain(s) will use the basemaps?*                | **localhost**                                          |
  | *Is this a commercial project?*                         | **No - personal, hobby, academic, or a non-profit**    |
  | *Roughly how many map loads a month do you expect?*     | **Under 10,000**                                       |
  | *Which basemap tiles do you use?*                       | **Raster (PNG tiles)**                                 |
  | *What are you building?*                                | **Using the basemaps in QGIS**                         |

<br>

![](images/advanced_qgis/basemap1.png)
{width="50%"}

2. In QGIS, locate the *XYZ Tiles* section in the *Browser* panel. Right-click and select *New Connection*.

![](images/advanced_qgis/basemap2.png)

3. In the *XYZ Connection* dialog, enter **Carto Dark Matter** as the *Name*. For the *URL*, enter the given URL below - replacing the placeholder *API_KEY* with your own API key. The Carto basemaps support Zoom levels upto 20, so enter **20** as the *Max. Zoom Level*. Click *OK*.

```
https://basemaps.cartocdn.com/rastertiles/dark_nolabels/{z}/{x}/{y}.png?key=API_KEY
```

![](images/advanced_qgis/basemap3.png)

4. The new connection is now ready to use. Expand the *XYZ Tiles* section and double-click the newly added **Carto Dark Matter** connection. A new layer with the basemap tiles will be added to QGIS.

{{< callout "info" >}}
Carto offers many other [basemap styles](https://github.com/cartodb/basemap-styles). Replace the `dark_nolabels` in the URL with other style names to use them.
{{< /callout >}}

![](images/advanced_qgis/basemap4.png)

### 4.3.3 Visualizing and Creating Animation

1. Locate your GPS file in the *Browser* panel. If you are using the track from the data package, locate the ``sample_gps_track.gpx`` file. 

![](images/advanced_qgis/gps_visualize1.png)

2. Drag and drop it to the canvas. As the file contains multiple data types, a pop-up will ask us to select the layers to add. Hold the *Shift* key and select both ``track_points`` and ``tracks`` layers. Make sure the *Add layers to a group* box is checked. Click *Add Layers*.

![](images/advanced_qgis/gps_visualize2.png)

3. Two new layers will be added to the *Layers* panel. Move the **Carto Dark Matter** at the bottom of the newly added layers. Right-click the ``sample_gps_track`` layer group and select *Zoom to Group*.

![](images/advanced_qgis/gps_visualize3.png)

4. Turn off the visibility of the ``track_points`` layer by un-checking the box next to it. Select the ``tracks`` layer and click *Open the Layer Styling Panel*. You can change the line *Color* to **Blue** and *Width* to **0.2**.

![](images/advanced_qgis/gps_visualize4.png)

5. Turn on the visibility of the ``track_points`` layer and drag it above the ``tracks`` layer. This changes the rendering order and the points will be drawn on top of the line layer. In the *Layer Styling Panel*, select *Simple marker* symbol. Change the point *Size* to ``1`` . Choose a lighter shade of Blue as the *Fill color* and a ``Transparent Stroke`` as *Stroke color*.

![](images/advanced_qgis/gps_visualize5.png)

6. Depending on how fast you were moving and how often the data was collected, you may have a lot of points. You may want to filter out some points so we can create a meaningful animation. We can apply an expression to display only a subset of points from the layer using *Geometry Generators*. Change the *Symbol layer type* from **Simple Marker** to **Geometry generator**.

![](images/advanced_qgis/gps_visualize6.png)

7. Enter the following expression. The following expression displays every 10th point from the original track. Adjust that number for your dataset.

```
if(@id % 10 = 0, @geometry, NULL)
```

![](images/advanced_qgis/gps_visualize7.png)

8. We want to give a glow effect to the points as it is animating. To achieve this effect, we will apply a different symbology. Right-click the ``track_points`` layer and choose *Duplicate Layer*. 

![](images/advanced_qgis/gps_visualize8.png)

9. A new layer ``track_points copy`` will be added to the *Layers* panel. Drag it on top of the stack in the *Layers* panel. In the *Layer Styling Panel* for the duplicated ``track_points copy`` layer, choose bright neon as the *Color* from the color picker and increase the size to **3**. 

![](images/advanced_qgis/gps_visualize9.png)

10. Expand the *Layer Rendering* section and check the *Draw Effects* option and click the *Effects* button next to it. 

![](images/advanced_qgis/gps_visualize10.png)

11. In the *Effects Properties* panel, check *Outer Glow*. Select ``2.0`` for both *Spread* and *Blur radius*. Click *Go Back*.

![](images/advanced_qgis/gps_visualize11.png)

12. Now we are ready to animate the points. Right-click the ``track points copy`` layer and select *Properties*.

![](images/advanced_qgis/gps_visualize12.png)

13. Switch to the *Temportal* tab. Check the *Dynamic Temporal Control* button. Select `Single Field with Date/Time` as the *Configuration*. Set **time** as the *Field*. Click *OK*.

![](images/advanced_qgis/gps_visualize13.png)

14. You will notice that a clock icon now appears to the layer indicating that this layer can now be controlled by the *Temporal Controller*. Next, right-click the ``track_points`` layer and select *Properties*.

![](images/advanced_qgis/gps_visualize14.png)

15. Repeat the same configuration as before. But this time, check the *Accumulate features over time*. This setting will keep the points from the past timestamps visible as the layer is animated.

![](images/advanced_qgis/gps_visualize15.png)

16. Locate the *Temporal Controller Panel* button from the *Map Navigation Toolbar*. The *Temporal Controller* panel will appear at the top of the map canvas. Click the *Animated temportal navigation* button.

![](images/advanced_qgis/gps_visualize16.png)

17. Next, click the *Set to Full Range* button to load the start and end times automatically. Set the *Step* to **5**  and from the drop-down select **seconds**. You can adjust the step size later depending on your dataset. Click the *Temporal Settings* button on the top-right corner.

{{< callout "warning" >}}
Due to a [bug in QGIS 4](https://github.com/qgis/QGIS/issues/67496), the temporal range is set incorrectly. To ensure the animation works, you can manually set it to `2023-06-20 05:32:05` to `2023-06-20 06:31:18`.
{{< /callout >}}

![](images/advanced_qgis/gps_visualize17.png)

18. Set the *Frame rate* to **10**. Click *Go back*.

![](images/advanced_qgis/gps_visualize18.png)

19. Check the *Loop* button and hit the *Play* button. You will see the map canvas animate to show the trip progress.

![](images/advanced_qgis/gps_visualize19.png)

Your output should match the contents of the `GPS_Animation_Checkpoint1.qgz` file in the `solutions` folder.

### 4.3.4 Placing Labels on Animation

In the previous exercise, we used the *Title Label Decorations* to display the time of the animation. There is another approach that offers more flexibility in label placement and styling. Let's add a label to display the timestamp.

1. We will create a new point layer and add a point feature at the place where we want the label. Go to *Layer &rarr; Create layer &rarr;  New Geopackage Layer*.

![](images/advanced_qgis/gps_label1.png)

2. In the *New GeoPackage Layer* dialog, click the *...* button and browse to a directory on your computer. Enter the name **label.gpkg**. Select **Point** as the *Geometry type* and click *OK*.

![](images/advanced_qgis/gps_label2.png)
{width="50%"}

3. Click *Toggle Editing* button from the *Digitizing Toolbar*. Once enabled, click the *Add Point Feature* button. Click at the location where you want to place the timestamp label. 

![](images/advanced_qgis/gps_label3.png)

4. In the *Feature Attribute* pop-up, click *OK*.

![](images/advanced_qgis/gps_label4.png)

5. A point will be added on the canvas. Select the `label` layer and click *Open the Layer Styling Panel* button. Switch to the *Labels* tab and enter the following expression. GPS timestamps are in UTC, so we uses the `to_interval()` function to adjust the timestamp to the local timezone. Note the use of the **|** character which will allow us to split the label in multiple lines later on.

```
format_date( @map_start_time + to_interval('5 hours 30 mins'), 'dd MMM, yyyy| hh:mm:ss')
```

![](images/advanced_qgis/gps_label5.png)

6. Next, change the *Font*, *Size* and *Style* as per your liking. Once done, switch to the *Formatting* tab.

![](images/advanced_qgis/gps_label6.png)

7. Scroll down and under the *Multiple lines* section, enter **|** as the *Wrap on character* value. Change the *Alignment* to be **Right**.

![](images/advanced_qgis/gps_label7.png)

8. Once you are satisfied with the label, switch to the *Symbology* tab and select **No Symbols**.

{{< callout "info" >}}
In older versions of QGIS, you need to set the *Size* to **0** instead.
{{< /callout >}}

![](images/advanced_qgis/gps_label8.png)

9. It will be useful to add a title label to the animation as well. Go to **View &rarr; Decorations &rarr; Title Label Decorations.** Click the checkbox to enable it and then enter a title for your animation. Adjust the *Font* as per your liking. Select **Bottom Center** as the *Placement*. You can also add *Margin from edge* by entering **5** as the *Vertical* distance. Click *OK*.

![](images/advanced_qgis/gps_label9.png)

10. We will save the point created in the `label` layer. Click the *Save Layer Edits* button, followed by *Toggle Editing*.

![](images/advanced_qgis/gps_label10.png)

11. If you preview your animation, you will notice that the label does not update. Let's fix it. Right-click the `label` layer and click *Properties*.
Switch to the *Temporal* tab. Check the *Dynamic Temporal Control* button and select **Redraw Layer Only**. This option merely refreshes the layer on every frame of the animation.

![](images/advanced_qgis/gps_label11.png)

12. Back in the main QGIS canvas, open the *Temporal Controller* and preview your animation. The timestamp should now update with the animation. 

![](images/advanced_qgis/gps_label12.png)

Your output should match the contents of the `GPS_Animation_Checkpoint2.qgz` file in the `solutions` folder.

## 4.4 Learn more

See the resources below to learn more about creating animations in QGIS.

* Steven Bernard creates and posts publication quality animations created using QGIS on on [Twitter/X](https://x.com/sdbernard). Some of our favorites are listed below:
  * [Suez Canal blocked after huge container ship runs aground](https://x.com/sdbernard/status/1374780461889773569)
  * [Creating an animated smoke map](https://medium.com/@steve.bernard/etcdf-optionscreating-animated-smoke-map-4cd8f3480da4)
* Kurt Menke's Animation Tutorials:
  * [Creating a COVID-19 Temporal animation with QGIS](https://www.birdseyeviewgis.com/blog/2020/8/14/creating-a-covid-19-temporal-animation-with-qgis)
  * [Displaying and Animating Mesh Weather Data in QGIS](https://www.youtube.com/watch?v=bzyB6sTNVfI)
* Topi Tjukanov's technique on creating animations that *follow* an object:
  * [Geospatial animations with QGIS Atlas](https://medium.com/@tjukanov/geospatial-animations-with-qgis-atlas-995d7ddb2d67)

See the resources below to learn more about Geometry Generators in QGIS.

  * [Creating an Animated Cartogram](https://www.qgistutorials.com/en/docs/3/cartogram_animation.html): Our detailed tutorial combining Temporal Controller with Geometry Generators
* Alasdair Rae has many tutorials on using Geometry Generators. Some useful tutorials are listed below:
    * [Move Alaska and Hawaii for US maps in QGIS](https://www.youtube.com/watch?v=Lt_Ku24-GD0)
    * [Geometry generator style hacks in QGIS](https://www.youtube.com/watch?v=T8_nMLfyVkc)
    
# 5. 3D Animations

{{< intro-media image="/images/advanced_qgis/fly03.png" >}}
Recent versions of QGIS include native support for 3D data. Using this feature, you can easily view, explore and animate 3D elevation data. Note that your computer must have a supported graphics card for this feature to work.

We will work with a 5m Digital Elevation Model (DEM) of Denali peak in Alaska and create a 3D visualization of the dataset.

[View Animated GIF &#8599;](images/advanced_qgis/3d.gif)
{{< /intro-media >}}

## 5.1 Create a 3D Visualization

1. Open the **denali** project from the data package. The data contains the raw DEM layer and a hillshade layer created from the DEM.

![](images/advanced_qgis/3d01.png)

2. Let's create a colorized hillshade. It is possible to drape an image or colorized DEM to a hillshade layer using QGIS's **Layer Blending Modes**. Click on the **Open the Layer Styling Panel** icon. In the *Layer styling* panel, choose ``denali_hillshade`` and under *Layer Rendering* choose **Multiply** as *Blending mode*. The selected layer will be blended with the bottom layer. This is a great way to visualize your elevation dataset.

![](images/advanced_qgis/3d02.png)

3. Let's view this data in 3D. Go to **View &rarr; 3D Map Views &rarr; New 3D Map View**.

![](images/advanced_qgis/3d03.png)

4. A new map window will open containing the rendered map layers from the main canvas. Click the **Configure** button.

![](images/advanced_qgis/3d04.png)

5. In the *Terrain* section, select **DEM (Raster Layer)** as the *Type*. Select ``denali_dem`` layer as the *Elevation*. Set the *Tile resolution* to **64px**. Increasing the tile resolution makes the output sharper with less artifacts - but consumes more of graphics memory. Click OK.

![](images/advanced_qgis/3d05.png)
{width="50%"}

6. In the 3D view, you can hold the *Shift* key and drag your mouse to tilt the top-down view. You will see the map in 3D. You can also use the controls on the right-hand panel to tilt, zoom and pan the view.

![](images/advanced_qgis/3d06.png)

Your output should match the contents of the `3DAnimation_Checkpoint1.qgz` file in the `solutions` folder.

## 5.2 Create a 3D Fly-through

1. Now we will create an animation. Click the *Animations* button in the toolbar. 

![](images/advanced_qgis/fly01.png)

2. To animate the view, we must define certain *keyframes*. Once you define a specific view for keyframes at different times, the system will try to smoothly animate the views between them. Start by setting the *Keyframe* to **0s** and setting the initial view.

![](images/advanced_qgis/fly02.png)

3. Next, set the *Keyframe* to **5s** and use the controls to set a different view.

![](images/advanced_qgis/fly03.png)

4. Click the *Play* button to see the animation in action. You will see a smooth animation between the 2 keyframes.

![](images/advanced_qgis/fly04.png)

5. Let's add another keyframe. Click the *+* button and enter the *Keyframe time [seconds]* as **10**.

![](images/advanced_qgis/fly05.png)

6. Once the keyframe is added, adjust the end view for your animation.

![](images/advanced_qgis/fly06.png)

7. Your 10 second animation is now complete. Click the *Export Animation Frames* button. 

![](images/advanced_qgis/fly07.png)

8. Choose an output directory on your computer and click *OK*. 

![](images/advanced_qgis/fly08.png)

9. Individual frames will be rendered and saved as separate files.

![](images/advanced_qgis/fly09.png)

### 5.2.1 Challenge

As we did in the previous section, you can use a service such as *[ezgif.com](https://ezgif.com/maker)* to create a GIF/Video from these frames. 

# 6. Summary Aggregate Expressions

QGIS expression engine has a powerful function called 'summary aggregates' that allows evaluating a feature's geometry and attributes with those of another layer. Expressions can be used for static calculations as well as on-the-fly computations, such as labels, virtual fields, symbology etc. This enables some powerful use cases.

The summary aggregate function operates on all the values from a different layer, returning a single summary value. The syntax of the aggregate function is as follows

```
aggregate(
  layer:='layer name or id',
  aggregate:='aggegate type',
  expression:='expression to aggregate',
  filter:='optional filter expression,
  concatenator:='optional string to use to join values',
  order_by:='optional expression to order the features'
  )
```  

{{< figure src="/images/advanced_qgis/expressions.png" alt="View Presentation" width="400" link="https://docs.google.com/presentation/d/1F-gH729oWv4zcCecXd9BYoNdqHr7KaahgMPm_4XCgBY/edit?usp=sharing" >}}

[Google Slides &#8599;](https://docs.google.com/presentation/d/1F-gH729oWv4zcCecXd9BYoNdqHr7KaahgMPm_4XCgBY/edit?usp=sharing) [PDF &#8599;](https://github.com/spatialthoughts/courses/releases/download/presentations/Advanced_QGIS_Summary_Aggregate_Expressions.pdf)

## 6.1 Auto-populate Field Values

We will work with a land parcels data layer provided by the City of San Francisco. The goal of this exercise is to demonstrate the use of aggregate expression for on-the-fly computation when digitizing new features.

1. Open the **parcels** project from the data package. 

![](images/advanced_qgis/aggregate1.png)

2. Select the ``polygons`` layer and right-click it. Select **Properties**.

![](images/advanced_qgis/aggregate2.png)

3. Switch to the *Attributes Form* tab. Select the field ``count`` and choose **Text Edit** as the *Widget Type*. Next, locate the *Default Value* field at the bottom and click the *Expression* button.

![](images/advanced_qgis/aggregate3.png)

4. Enter the following expression. Here the ``@geometry`` refers to the geometry of the ``parcels`` layer and ``geometry(@parent)`` refers to the geometry of feature from the ``polygons`` layer. Click OK.

```
aggregate(
 layer:= 'parcels',
 aggregate:='count',
 expression:="fid",
 filter:=intersects(@geometry, geometry(@parent))
 )
```

![](images/advanced_qgis/aggregate4.png)

5. Back in QGIS, click the **Toggle Editing** button and draw a polygon using the **Add Polygon Feature** button. Right-click to finish the drawing. As soon as you finish, the count of intersecting features will be calculated by the aggregate expression and displayed in the ``count`` field.

![](images/advanced_qgis/aggregate5.png)

6. There are many different types of aggregates available. We can use an aggregate called **concatenate** to compute a comma-separated text of all feature ids. Go to the **Attribute Form** properties again and select the ``parcels`` field. Enter the following expression as the **Default Value**.

```
aggregate(
 layer:= 'parcels',
 aggregate:='concatenate',
 concatenator:=',',
 expression:=to_string("fid"),
 filter:=intersects(@geometry, geometry(@parent))
 )
```

![](images/advanced_qgis/aggregate6.png)

7. Now when to add a new feature, all the intersecting feature ids will be displayed along with the count.

![](images/advanced_qgis/aggregate7.png)

Your output should match the contents of the `Expressions_Checkpoint1.qgz` file in the `solutions` folder.

### 6.1.1 Challenge

Add a new field in the ``parcels`` layer called **neighbors** with the count of neighboring polygons. Use that field to find the parcel having the highest number of neighbors.

Hint: You can use the `aggregate()` function on the same layer to compare each feature against all other features in the layer. The `@layer` variable contains the name of the current layer, so you can use the below expression

```
aggregate(
	layer:=@layer,
	aggregate:='count',
	expression:="fid",
	filter:=touches(@geometry, geometry(@parent)))
```

## 6.2 Learn more

See the resources and tutorials below to learn more about advanced expressions and their applications.

* [QGIS Expressions: Hidden Gems and Unexpected Possibilities](https://www.youtube.com/watch?v=3WMWTfqzo-Y): My talk at the QGIS User Conference 2024 exploring fun and practical use cases of QGIS expressions. See *[Ad-free version on our channel](https://www.youtube.com/watch?v=4Rtwqv_z-F4)*.
* Blog posts with step-by-step guides on applications of of Aggregate Expressions
  * [Advanced Aggregate Expressions to Automate QA in QGIS](https://spatialthoughts.com/2019/04/19/advanced-aggregate-expressions/)
  * [Find Neighbor Polygons using Summary Aggregate Function in QGIS](https://spatialthoughts.com/2019/05/23/neighbor-polygons-aggregate-qgis/)
  * [Fuzzy Table Joins in QGIS](https://spatialthoughts.com/2019/09/26/fuzzy-table-joins-in-qgis/)
  * [Calculating Shared Border Lengths Between Polygons](https://spatialthoughts.com/2020/04/08/calculating-shared-border-lengths/)
  * [Spatial Homogeneity Testing of Raingauge Data with Advanced QGIS Expressions](https://spatialthoughts.com/2020/11/26/spatial-homogeneity-testing-qgis/)
  
# 7. QGIS and AI

{{< intro-media image="/images/advanced_qgis/agentic_ai.png" alt="View Presentation" link="https://docs.google.com/presentation/d/17jpGWy48saj-CXX0mDzCf_exyK-fxgd45MFqjXhIsqo/edit?usp=sharing" >}}
There are several ways to use GeoAI and Generative AI methods in QGIS.

- **Using Deep Learning and GeoAI**: Run pre-trained models on images to detect objects
   - [Mapflow for QGIS](https://mapflow.ai/qgis)
   - [AI Segmentation by TerraLab](https://terra-lab.ai/ai-segmentation)
   - [QGIS Plugin for GeoAI](https://opengeoai.org/qgis_plugin/)
- **AI-Assistance for Manual Tasks**: Automate manual/tedious tasks
   - [AI Vectorizer](https://buntinglabs.com/solutions/ai-vectorizer)
   - [AI Georeferencer](https://buntinglabs.com/tools/ai-georeferencer)
- **AI Agents**: Connect AI agents to QGIS for general purpose automation
   - [Kue](https://buntinglabs.com/solutions/kue-ai)
   - [TerraLab AI Agent](https://terra-lab.ai/ai-agent)
   - [QGIS MCP Server](https://github.com/nkarasiak/qgis-mcp)

In this module, we will focus on the **QGIS MCP Server** and learn how to use it to automate spatial analysis in QGIS.
{{< /intro-media >}}

## 7.1 Agent Setup for QGIS

You can use the QGIS MCP Server and connect QGIS to an AI Agent. This allows the AI agent to access and control QGIS programmatically. In this section, you will learn how to set up the QGIS MCP server and use it to carry out advanced analysis.

### 7.1.1 Install Pre-requisites

#### Install Claude Code

For this course, we have tested the setup and provided instructions for Claude Code - but it is possible to use any supported Coding Agent. If you already have a subscription to other Agent harnesses (OpenAI Codex, Gemini CLI, OpenCode, ...) you may use that instead.

Follow our step-by-step [Claude Code Installation Guide](https://courses.spatialthoughts.com/install-claude-code.html) to sign-up for a Claude subscription and setup the agent on your system.


#### Install Conda and Setup an Environment

We will use conda to install the required Python packages and manage local development environments. 

Follow our step-by-step [Conda Installation Guide](install-conda.html) to install Miniconda for your operating system. Once you have a working conda installation, follow the steps below.

 *(Windows users)*, search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Create a new environment and install the required packages.

```bash
conda create --name qgis_mcp -y
conda activate qgis_mcp
conda install -c conda-forge uv geopandas matplotlib
```

#### Install Visual Studio Code

We recommend Visual Studio Code (VS Code) editor. Follow our step-by-step [Visual Studio Code Installation Guide](install-vscode.html) to install and configure VS Code on your system. Make sure to complete the steps to set VS Code as your default editor.

### 7.1.2 Setup QGIS MCP Server

The QGIS MCP server allows you to connect Claude Code to QGIS and provides tools to add layers, edit features, call processing algorithms and more. Configuring the MCP server is a two-step process:

* Install the [QGIS MCP](https://plugins.qgis.org/plugins/qgis_mcp_plugin/) plugin in QGIS. 
* Configure your Agent to use the QGIS MCP server.

We will go through each step and learn how to setup the server and use it from Claude Code.

1. Open QGIS. From the *Plugins* menu, choose *Manage and Install Plugins...*.

![](images/advanced_qgis/qgismcp1.png)

2. In the *Plugin Manager*, select the *All* tab, search and locate the **QGIS MCP** plugin. Click on the *Install Plugin* button to install it.

![](images/advanced_qgis/qgismcp2.png)

3. Once installed, you may get a configuration pop-up. No need to change any settings here. Click *Close*.

![](images/advanced_qgis/qgismcp3.png)
{width="50%"}

4. Once installed, start the MCP server from *Plugins &rarr; QGIS MCP &rarr; Run MCP*.

![](images/advanced_qgis/qgismcp4.png)

5. You can also start the server from the *Plugin Toolbar* menu. Once started, the plugin button will turn green to indicate that the server is running.

![](images/advanced_qgis/qgismcp5.png)

6. Next *(Windows users)*, search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Activate the workshop environment.

```bash
conda activate qgis_mcp
```

![](images/advanced_qgis/qgismcp6.png)

7. Run the following command to add the QGIS MCP server to your client. The command is specific to Claude Code. If you are using other client, you can find appropriate command from the [qgis-mcp GitHub Repository](https://github.com/nkarasiak/qgis-mcp).

```bash
claude mcp add -s user qgis -- uvx --from https://github.com/nkarasiak/qgis-mcp/archive/refs/heads/main.zip qgis-mcp-server
```

![](images/advanced_qgis/qgismcp7.png)

8. Change your directory to the `advanced_qgis` folder and start Claude Code. The first time you start Claude Code inside a directory, there will be a security notification. You can choose **Yes, I trust this folder**. 


*Windows*

```bash
cd Downloads\advanced_qgis
claude
```

*Mac/Linux*

```bash
cd Downloads/advanced_qgis
claude
```

![](images/advanced_qgis/qgismcp8.png)

9. Run the following command for managing MCP servers.

```bash
/mcp
```

![](images/advanced_qgis/qgismcp9.png)

10. Verify that `qgis` is connected. Press *Esc* to exit.

![](images/advanced_qgis/qgismcp10.png)

11. Enter the following prompt to test the connection to the QGIS MCP server. If the connection is working fine, you will get a success return message.

```
ping qgis
```

![](images/advanced_qgis/qgismcp11.png)

### 7.1.3 Setup Project Instructions

A good practice is to always setup a [CLAUDE.md](https://code.claude.com/docs/en/memory) file for your project. This file contains instructions and rules to be followed when working inside the project directory. For this project, we add our preferences and rules for QGIS best practices we have learnt in this course.


1. Invoke the `/memory` command to setup the project `CLAUDE.md`

![](images/advanced_qgis/claude1.png)

2. Select **Project instructions** and press *Enter*.

![](images/advanced_qgis/claude2.png)

3. Your default editor (Visual Studio Code) will now open with a new `CLAUDE.md` file.  Paste the following content and save the file. Close the file once saved.

{{< callout "info" >}}
If you using any other agent, create a file named AGENTS.md instead.
{{< /callout >}}

```
## QGIS Rules and Preferences

### Inputs and Outputs

- Never modify my input data sources and layers. Always create a new layer with your edits. 
- Create temporary memory layers for all intermediate outputs. 
- Always use GeoPackage as the format for saving the outputs, unless specified otherwise. 
  QGIS Projects can also be saved inside of a GeoPackage.
  
### Processing Algorithms

- Search the available algorithms and check if they can carry out the required tasks. 
  - If there are multiple algorithms, prefer the native QGIS algorithms.
- Always prefer built-in processing algorithms rather than writing your own.
  
### Spatial Index

- If you are running a processing algorithm that uses a spatial query or an overlay, check if the spatial index exists on the input layers, and if not, create one using the processing algorithm. `Create Spatial index`.
  - Check if the spatial index already exists first.
  - QGIS creates a spatial index for point layers automatically, so do this only for line and polygon layers. 
- When creating models, add the spatial index step to create a spatial index on intermediate layers where it is required.

## Other Preferences

- Always install python packages in a conda environment. Never install anything in the base environment. Ask the user for confirmation on their preferred conda environment before installing anything.
```

![](images/advanced_qgis/claude3.png)

4. You will now have a new `CLAUDE.md` file in your `advanced_qgis/` folder.

![](images/advanced_qgis/claude4.png)

## 7.2 Batch Processing with Agents

We are now ready to start using Claude Code and QGIS MCP server to automate data processing. We will replicate the workflow from the [Batch Processing](#batch-processing) section of the course.

1. Enter the following prompt in Claude Code. Claude Code will find the project in the data package and use the MCP server to open it in QGIS.

```
Load the batch_processing project.
```

![](images/advanced_qgis/mcp_batch1.png)

2. Next we will clip, reproject and package the layers in a new GeoPackage. Enter the following prompt. Claude Code will determine the projection automatically and carry out the task using the built-in processing algorithms.

```
Clip all the layers with the state_boundary layer and reproject the clipped layers to a suitable UTM projection. 

Save the reprojected and clipped layers to a new GeoPackage to agent_output/clipped.gpkg. 

Keep only the final layers and remove all other layers from QGIS.
```
  
![](images/advanced_qgis/mcp_batch2.png)

3. We can ask the project to be saved inside the GeoPackage as we learnt in the [Enabling Reproducible Workflows](#enabling-reproducible-workflows) section.

```
Save the project as Clipped_Layers inside agent_output/clipped.gpkg
```

![](images/advanced_qgis/mcp_batch3.png)

## 7.3 Building Models with Agents

We will replicate the workflow from the [Model Designer](#model-designer) section of the course with help of Claude Code and QGIS MCP Server.

1. Enter the following prompt in Claude Code. Claude Code will find the project in the data package and use the MCP server to open it in QGIS.

```
Load the maritime_piracy project.
```

![](images/advanced_qgis/mcp_model1.png)

2. Next, we create a hexagonal grid. We can describe our request in natural language and the agent will figure out details like unit conversion (from KM to meters) and reprojecting the layers to obtain the correct extent.

```
Create a hexagonal grid of 200KM size in the project CRS covering the 
full extent of the ne_10m_land layer.
```

![](images/advanced_qgis/mcp_model2.png)

3. We now extract the intersecting grids. You will notice that the agent follows our rules from the CLAUDE.md file and remembers to check for a spatial index before executing the algorithm.

```
Extract only the grid that intersect with the ASAM_events locations.
```

![](images/advanced_qgis/mcp_model3.png)

4. We can get the final output of a piracy map by counting the number of incidents in each grid. The agent can also apply styling using the PyQGIS API. The styling capabilities are limited and you get better results by using the interactive tools in QGIS - but this serves as a quick visualization to examine and validate the results.

```
Create a piracy density map and style it using the viridis color ramp. 

Save the output as agent_output/aggregated.gpkg. 

Remove the hex grid layers from the project.
```

![](images/advanced_qgis/mcp_model4.png)

5. Once you verify the result is correct, we can ask the agent to build a model for this workflow.

```
I want to build a processing model for this workflow. 

The model should take 3 inputs: 
 - a base polygon layer for the extent
 - a point layer of piracy incidents 
 - a numeric input for grid size 

It should generate the aggregated layer of piracy counts per grid. 

Create the model "Piracy Hexbin" and save it as a project model in the current project.
```

![](images/advanced_qgis/mcp_model5.png)

6. Right-click the model and select *Edit Model*. Examine the created model in the Model Designer.

![](images/advanced_qgis/mcp_model6.png)

7. Run the model and verify that the results are as expected.

![](images/advanced_qgis/mcp_model7.png)

8. The model works but is quite cluttered and not easy to visualize. We can ask the agent to organize the model and improve the readability. The agent can render the model layout as an image and interpret it to iteratively improve the results. Enter the following prompt.

{{< callout "info" >}}
Pro tip: If you are building lots of models with agents, you can add this instruction in your CLAUDE.md file.
{{< /callout >}}

```
Align the model to improve the layout. Organize it so that the inputs are
to the left in a vertical column, processing steps in the middle column and
output on the right column.
```

![](images/advanced_qgis/mcp_model8.png)

9. Close the model and re-open it. You should see an improved layout.

![](images/advanced_qgis/mcp_model9.png)

## 7.4 Complex Spatial Analysis using Agents

Using AI agents for automating your QGIS workflow can help you save time - allowing you to **focus on more complex problems and edge cases** that are typically overlooked. You can use AI agents to improve your domain understanding and be more ambitious in solving such problems. We will now carry out a sensitivity analysis of our hotspot detection method and test for the scale and zoning effects due to [Modifiable Areal Unit Problem (MAUP)](https://en.wikipedia.org/wiki/Modifiable_areal_unit_problem). This helps ensure that the resulting hotspots are robust and not affected by the size and shape of the grid.

{{< callout "info" >}}
Note: Agentic systems are non-deterministic and your own outputs may be different than what is shown here. Use these prompts as a guide for your own inquiry rather than a fixed set of instructions.
{{< /callout >}}

1. Enter the following prompt to start the sensitivity analysis. The agent will run the model with different grid configurations and identify stable hotspots.

```
I want to do sensitivity analysis to test for the effects of Modifiable Areal Unit Problem (MAUP).

Use the QGIS model to run different variables of the analysis to reliably detect piracy hotspots.
```

![](images/advanced_qgis/mcp_maup1.png)

2. The agent would generate output layers with the result of the test.

![](images/advanced_qgis/mcp_maup2.png)

3. In this instance, the output contains a layer of hotspot persistence that show regions that consistently show up as hotspot under different grid sizes.

![](images/advanced_qgis/mcp_maup3.png)

4. We can pursue this line of inquiry further with the help of the agent with a prompt such as shown below.  

```
Give me suggestions on how to further improve this analysis
```

![](images/advanced_qgis/mcp_maup4.png)
{width="60%"}

In the agentic era - your job moves from implementing each of these suggestions to **guiding the agent** in pursuing the correct method that aligns with your goal. Your focus should be on improving your domain understanding and validating the results. 

If you use the AI tools correctly - it not only helps you solve problems deeply and completely than ever before, but also improves your understanding and opens up new opportunities.

## 7.5 Learn more

* [Agentic Coding for Geospatial Course](https://courses.spatialthoughts.com/agentic-coding-geospatial.html) by Spatial Thoughts: Covers agentic coding from the very basics. Solve complex geospatial problems, including hotspot analysis, route optimization, object detection and more.
* [Reflections on AI as an Educator](https://spatialthoughts.com/2026/05/12/reflections-on-ai/): An ongoing post with Ujaval's thoughts on how AI is changing how we learn and how to keep your skills relevant.




# Useful Plugins

{{< intro-media image="/images/advanced_qgis/plugins.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1T02HeNaCHdWD7TuDdy1IrcYycVshd4kDik1WR_11-58/edit?usp=sharing" >}}

{{< /intro-media >}}

# Supplement

## Using Conditions in Modeler

A key feature introduced in QGIS 3.14 was the ability for models to have a conditional branch. This allows models to check for a condition and execute a different part of the model based on the output of the condition. This is equivalent to *If/Else statements* in a programming language.

Let us develop a *Conditional branch* in the `piracy_hexbin` model covered in the previous section. We will add a new check-box input *Use Spatial Index* - that allows the user to specify whether to use a spatial index in the model. We will add a conditional branch that takes the following actions:

- If the *Use Spatial Index* option is selected, the model will create a spatial index for the grid layer and use it in the subsequent steps.
- If the option is not selected, the model will proceed without generating a spatial index.

{{< callout "info" >}}
You can download the [`piracy_hexbin_conditional_branch.model3`](https://drive.google.com/uc?export=download&id=1nEFAEG-3McP1m_cVwsFn6UAA5oFg-JGm) file which has the complete model with the conditional branch developed as per instructions below. You can open this downloaded file from the *Processing Toolbox Menu &rarr; Models &rarr; Open Existing Model*.
{{< /callout >}}

1. Right-click the ```piracy_hexbin``` model and select **Edit Model…**.

![](images/advanced_qgis/conditionalBranch01.png)

2.  Search for **+Boolean** in *Inputs* tab and drag to canvas. 

![](images/advanced_qgis/conditionalBranch02.png)

3.  Give *Description* as **Use Spatial Index**, leave **Checked** unticked. Click **OK**. 

![](images/advanced_qgis/conditionalBranch03.png)
{width="50%"}

4.  Now, search for **Conditional branch** in *Algorithms* tabs and drag to canvas. 

![](images/advanced_qgis/conditionalBranch04.png)

5. Click the Add button and select the Expression Dialog button. 

![](images/advanced_qgis/conditionalBranch05.png)

6. All the model output and intermediate layers will be displayed in Bold characters, double click on **use_spatial_index**. It will add the variable `@use_spatial_index` as the expression. Click *OK*. 

![](images/advanced_qgis/conditionalBranch06.png)

7. Now, in *Branch Name* type **Use Spatial Index**. We will add another branch now. Click the *Add* button and enter the *Branch Name* as **Don't Use Spatial Index**. Since this is the opposite condition, we can use the expression `NOT @use_spatial_index` Click *OK*.

{{< callout "warning" >}}
Make sure to hit the *Enter* key after typing the *Branch Name*. The input may not be saved if you forget to do so.
{{< /callout >}}

![](images/advanced_qgis/conditionalBranch07.png)

8. We have 2 branches in the model. Let's connect them to appropriate algorithms. Double click on ``Create spatial index`` algorithm in model canvas and click *…* next to *Dependencies.* 

![](images/advanced_qgis/conditionalBranch08.png)

9. Choose **Condition “Use Spatial Index” from algorithm “Conditional branch”** and click **OK**. The *Use Spatial Index* branch is now ready. Let's build the other branch.

![](images/advanced_qgis/conditionalBranch09.png)

10.  Search for **Extract by location** in  *Algorithms* tab and drag to canvas.

![](images/advanced_qgis/conditionalBranch10.png)

11. In the *Description* type **Extract by location (No Spatial Index)**. Choose *Algorithm Output* in *Extract features from* and select **"Grid" from algorithm "Create grid"**. Click *…* next to *Dependencies*.

![](images/advanced_qgis/conditionalBranch11.png)

12. Choose **Condition “Don't use Spatial Index” from algorithm “Conditional branch”**. Click **OK**.

![](images/advanced_qgis/conditionalBranch12.png)

13. Similarly in *Extract by location* using *Spatial Index* change the description to **Extract by location (Spatial Index)**. Both the branches will be executed according to the user selection whether to use the spatial index or not. The next step is to update the the *Count points in polygon* algorithm to use the appropriate output. Double-click on the algorithm box.

![](images/advanced_qgis/conditionalBranch13.png)

14. Under *Polygons* change *Algorithm output* to *Pre-calculated Value*, then press the *Expression* button. 

![](images/advanced_qgis/conditionalBranch14.png)

15. In the *Expression Dialog*, we need to select output from any one of the *Extract by location* algorithms based on the user condition of ``@use_spatial_index``. We can use the ``if`` condition to return a layer based on user input. Use the expression below. Remember to pick the variables from the list and double-click them to enter them in your expression. If you had named the algorithms or input differently, the variable names will be different for you. Click **OK**. 

```
if( @use_spatial_index ,  
    @Extract_by_location__Spatial_Index__OUTPUT ,
    @Extract_by_location__No_Spatial_Index__OUTPUT) 
```

![](images/advanced_qgis/conditionalBranch15.png)

16. Now click ... in *Dependencies*. 

![](images/advanced_qgis/conditionalBranch16.png)

17.  Check ``Extract by location (Spatial Index)`` and ``Extract by location (No Spatial Index)`` and click **OK**. 

![](images/advanced_qgis/conditionalBranch17.png)

18. Now that the model is completed, click **Zoom full** button to view the model. Let us save the model click **Save model** button. 

![](images/advanced_qgis/conditionalBranch18.png)

19. Now in the *Processing toolbox*, under that  **Models &rarr; projects &rarr; piracy_hexbin** model will be available. Double click to execute it. 

![](images/advanced_qgis/conditionalBranch19.png)

20.  In the *Base Layer* select **ne_10m_land**, *Grid size* as **100000**, and *Input points* as **ASAM_events**, check *Use Spatial Index* and click **Run**.

![](images/advanced_qgis/conditionalBranch20.png)

21. Switch to *Log*, we can notice the *Create spatial index* algorithm is activated, and the total time of execution is 7.41 seconds. 

![](images/advanced_qgis/conditionalBranch21.png)

22. Now switch to *Parameters*, un-check the *Use Spatial Index* and click **Run**.  tab. 

![](images/advanced_qgis/conditionalBranch22.png)

23.  Switch to the *Log*, we can notice the *No spatial index exists for input layer, performance will be severely degraded* warning get displayed, and the execution took  78.897 seconds. 

![](images/advanced_qgis/conditionalBranch23.png)

 
## Running Processing Algorithms from the Locator Bar

To take your processing experience to the next-level, you can use the built-in **Locator Bar**. At the bottom-left of QGIS main window, there is a universal search bar that can do keyword-search across layers, settings, processing algorithms and more. You can open the locator bar using the keyboard shortcut **Ctrl+K**. 

![](images/advanced_qgis/locator1.png)

I find that rather than clicking-around the processing toolbox, you can just use the locator bar to search and open the algorithms. Type **Ctrl+K**, followed by **a** (to restrict search to algorithms), followed by a **space** and **a few characters**. Use the arrow keys to select and press **Enter** to open the algorithm. 

{{< figure src="/images/advanced_qgis/locator.png" caption="[View Animated GIF &#8599;](images/advanced_qgis/locator.gif)" >}}

## In-place Editing

Processing algorithms are designed to take inputs and produce outputs. The default behavior is to create a new layer after each operation. This is useful for many workflows, especially in an enterprise setting, where you may not have the ability to edit the source data. If your algorithms are altering the source data, that also means that the workflows cannot be reproduced easily. So you would want a setup where the algorithms read from source data and create modified outputs.

An exception to this workflow is when you are doing data editing. When your workflow involves creating new features or editing them - creating a new layer for every edit is undesirable. A recent [QGIS crowd-funding campaign](https://north-road.com/edit-features-in-place-using-qgis-spatial-operations-campaign/) added the ability for processing algorithms to modify the features in-place and this functionality is available out-of-the-box in QGIS now.

1. Load the **basic_network_analysis** project from the data package. This project contains a street network for Washington DC from DCGISopendata where the arrows display the digitizing direction of the line segments. You can click the **Edit Features In-Place** button in the processing toolbox to use algorithms that support this functionality. Once this mode is activated, processing algorithms will modify the selected features in the chosen layer instead of creating a new layer.

![](images/advanced_qgis/inplace1.png)

2. Select a line segment and run the **Reverse line direction** algorithm. The algorithm will enable editing on the layer, perform the operation and overwrite the existing feature with a segment in the reverse direction. You will see that the arrow rendering is now in the opposite direction.

{{< figure src="/images/advanced_qgis/inplace2.png" caption="[View Animated GIF &#8599;](images/advanced_qgis/inplace2.gif)" >}}

## Animating GPS Tracks with Distance and Speed Labels

We can build on the animation created in the previous section [Animating GPS Tracks](#animating-gps-tracks) by displaying additional information, such as total distance covered and the current speed. Since this information does not exist in the GPS track, we will use QGIS expressions to calculate them and update the label to display during the animation. We will produce an animation that looks like shown below.

{{< figure src="/images/advanced_qgis/gps_animation_distance_speed.png" caption="[View Animated GIF &#8599;](images/advanced_qgis/gps_animation_distance_speed.gif)" >}}


1. We start from the `GPS_Animation_Checkpoint2.qgz` file in the `solutions` folder. 
The `track_points` layer has the timestamp and positions. We need to find the cumulative distance at each of the points. This can be achieved by measuring the distance along the line in `tracks` layer from the first point to the current point. 

![](images/advanced_qgis/distance1.png)

2. Select the `track_points` layer and open the *Field Calculator* from the Processing Toolbox.

![](images/advanced_qgis/distance2.png)

3. Select `track_points` as the *Input layer*. Enter `distance_from_start` as the *Field Name*. Enter the following expression. Since we are calculating distance, we need to convert the geometries into a projected CRS. Here we are using **EPSG:3857** (Web Mercator) which is a decent choice for most places, but you may replace this with your preferred projected CRS for your region. The expression uses `line_locate_point()` function that find the distance on a given line geometry from the start point to the specified point. Click *Run*.

```
line_locate_point(
  transform(geometry(get_feature_by_id('tracks', 0)), 'EPSG:4326', 'EPSG:3857'),
  transform(@geometry, 'EPSG:4326', 'EPSG:3857')
)
```

![](images/advanced_qgis/distance3.png)

4. Once the new layer loads, you will see that a new field has been added with the cumulative distance at each point. Let's add another field with the speed. Open the *Field Calculator* from the Processing Toolbox.

![](images/advanced_qgis/distance4.png)

5. Select `Calculated` as the *Input layer*. Enter `speed` as the *Field Name*. Enter the following expression. This expression calculates speed by getting the consecutive pairs of points and using the distance and time fields. The `track_seg_point_id` field in our layer contains sequential ids that are used to get the *previous* feature. As the chosen CRS has the units of meters, we divide the distance by 1000 and convert the time to hours to get the speed in the units of kilometers per hour. Click *Run*.

```
round(
("distance_from_start" - attribute(
  get_feature(@layer,  'track_seg_point_id',  "track_seg_point_id" - 1),
    'distance_from_start')
    ) / 1000
/
hour("time" - attribute
  (get_feature(@layer,  'track_seg_point_id',  "track_seg_point_id" - 1),
    'time')
  )
)
```

![](images/advanced_qgis/distance5.png)

6. A new field named *speed* will be added to the resulting layer. Due to noise in the GPS positions, we have some errenous speed values. Let's fix them. Open the *Field Calculator* from the Processing Toolbox. 

![](images/advanced_qgis/distance6.png)

7. Select `Calculated` as the *Input layer*. Enter `speed_fixed` as the *Field Name*. Enter the following expression. This expression replaces negative, null and small speed values with 0. It also sets abnormally high values to 0. This track is from a bike ride, so we have used `40` as the maximum speed. You will have to adjust this depending on your mode of travel.

```
CASE
WHEN "speed" is NULL THEN 0
WHEN "speed" < 2 THEN 0
WHEN "speed" > 40 THEN 0
ELSE "speed"
END
```

![](images/advanced_qgis/distance7.png)

8. A new field named *speed_fixed* will be added to the resulting layer. This is the final layer that we want, so let's remove unwanted fields and save it. Open the *Refactor fields* algorithm from the Processing Toolbox.

![](images/advanced_qgis/distance8.png)

9. Select the `Calculated` layer as the *Input layer*. In the *Field mapping* section, delete unwanted fields. We want to rename the `speed_fixed` field to `speed`. Once done, click *...* next to *Refactored* and select **Save to File...**. Then save the file as ``track_points_distance_speed.gpkg``. Click **Run**.

![](images/advanced_qgis/distance9.png)

10. Once the processing finishes, a new layer `track_points_distance_speed` will be added. We do not need this layer to be shown on the map, so turn off the visibility. Remove all the temporary layers from the *Layers* panel. We will now update the label to extract the display the distance and speed from this layer. Select the `label` layer and click the *Open the Layer Styling Panel* button. Switch to the *Labels* tab and click the *Exression* button.

![](images/advanced_qgis/distance10.png)

11. Enter the following expression. This expression uses the `aggregate()` function to extract the distance and speed from the `track_points_distance_speed` layer for the points in the current temporal range. We also apply some string formatting using the `lpad()` function to ensure the distance and speed labels are of a fixed length. Click *OK*.

```
format_date( @map_start_time + to_interval('5 hours 30 mins'),
  'dd MMM, yyyy| hh:mm:ss')

||

' | Distance: ' ||
lpad(round(aggregate(
layer:='track_points_distance_speed',
aggregate:='min',
expression:="distance_from_start",
filter:="time" >= @map_start_time and "time" <= @map_end_time)), 4, 0) || 'm'

||

' | Speed: ' ||
lpad(round(aggregate(
layer:='track_points_distance_speed',
aggregate:='min',
expression:="speed",
filter:="time" >= @map_start_time and "time" <= @map_end_time)), 2,0) || ' km/h'
```

![](images/advanced_qgis/distance11.png)

12. The updated label will now display cumulative distance covered along with the current speed.

![](images/advanced_qgis/distance12.png)

Your output should match the contents of the `GPS_Animation_Checkpoint3.qgz` file in the `solutions` folder.

*Note: Due to a [current bug](https://github.com/qgis/QGIS/issues/65679), exporting the animation with complex labels via Temporal Controller is not possible. You can use a screen recording program on your comptuter to capture the video while the animation is playing and convert it to a GIF file. We recommend the open-source program [`ffmpeg`](https://www.ffmpeg.org/) for converting screen recording video to a GIF.*

# Data Credits

* OpenStreetMap (osm) data layers: Data/Maps Copyright 2019 Geofabrik GmbH and OpenStreetMap Contributors. [OSM India free extract](https://download.geofabrik.de/asia/india.html) downloaded from Geofabrik.
* India State boundary: Downloaded from [Datameet Spatial Data repository](https://github.com/datameet/maps/tree/master/States).
* Anti-shipping Activity Messages: [Maritime Safety Information portal](https://msi.nga.mil/NGAPortal/MSI.porta) , National Geospatial-Intelligence Agency. Data downloaded from [ASAM Geospatial Files](https://msi.nga.mil/Piracy).
* Land boundaries: Made with Natural Earth. Free vector and raster map data @ naturalearthdata.com.
* Road Network: District of Columbia [Open Data Catalog](https://opendata.dc.gov/). 
* [Alaska IFSAR DTM](https://www.usgs.gov/centers/eros/science/usgs-eros-archive-digital-elevation-interferometric-synthetic-aperture-radar) distributed by USGS Earth Resources Observation and Science (EROS), Downloaded from USGS Earth Explorer
* Parcels and Neighborhood boundaries downloaded from [DataSF Open Data Portal](https://datasf.org/opendata/)

# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
This course material is licensed under a [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You are free to re-use and adapt the material but are required to give appropriate credit to the original author as below:

*Advanced QGIS Course* by Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)


***

**This course is offered as an instructor-led online class. Visit [Spatial Thoughts](https://spatialthoughts.com/events/) to know details of upcoming sessions.**

***

&copy; 2021 Spatial Thoughts [www.spatialthoughts.com](https://spatialthoughts.com)
{{< /intro-media >}}

