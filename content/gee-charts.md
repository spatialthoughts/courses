---
title: "Creating Publication Quality Charts with GEE (Full Course)"
tocDepth: 2
description: "A comprehesive guide on creating high-quality data visualizations with Google Earth Engine and Google Charts."
comments: true
---





# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=quHX1HOCIKU&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao" >}}
This is an intermediate-level class that is suited for participants who are familiar with the Google Earth Engine API and want to learn advanced data visualization methods. This class also introduces novel earth observation and climate datasets along with techniques to work with them.
{{< /intro-media >}}

# Setting up the Environment

## Sign-up for Google Earth Engine

If you already have a Google Earth Engine account, you can skip this step.

Visit our [GEE Sign-Up Guide](gee-sign-up.html) for step-by-step instructions.

## Get the Course Materials

The course material and exercises are in the form of Earth Engine scripts shared via a code repository.

1. [Click this link](https://code.earthengine.google.co.in/?accept_repo=users/ujavalgandhi/GEE-Charts) to open Google Earth Engine code editor and add the repository to your account.
2. If successful, you will have a new repository named `users/ujavalgandhi/GEE-Charts` in the *Scripts* tab in the *Reader* section.
3. Verify that your code editor looks like below

![](images/gee_charts/repository.png "Code Editor with Course Repository")
{width="50%"}

If you do not see the repository in the *Reader* section, click *Refresh repository cache* button in your *Scripts* tab and it will show up.

![](images/common/repository_cache.png "Refresh repository cache")
{width="50%"}

## Get the Presentations

The presentation used in this course is available as Google Slides.

- Introduction and Workshop Overview: [Google Slides](https://docs.google.com/presentation/d/1_mqS5eqJghkBBpspnvnyVuz6utfgfe_TVjLiTC-JtsM/edit?usp=sharing)

## Get the Course Videos

The course is accompanied by a set of videos covering the all the modules. These videos are recorded from our live instructor-led classes and are edited to make them easier to consume for self-study. We have 2 versions of the videos

### YouTube

We have created a YouTube Playlist with separate videos for each script and exercise to enable effective online-learning. [Access the YouTube Playlist &#8599;](https://www.youtube.com/watch?v=quHX1HOCIKU&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao)

### Vimeo

We are also making combined full-length video for each module available on Vimeo. These videos can be downloaded for offline learning. [Access the Vimeo Playlist &#8599;](https://vimeo.com/showcase/11003930)

# Module 1. Time-Series Charts

{{< intro-media video="https://www.youtube.com/watch?v=lD2Sj-A2sjc&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=3" >}}
In this section, we will explore various built-in functions to create time-series charts from ImageCollections. We will also explore the customization options provided by Google Charts to make high-quality functional graphics.

[Start Module 1 Videos &#8599;](https://www.youtube.com/watch?v=lD2Sj-A2sjc&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=3)
{{< /intro-media >}}

## 1.1 Simple Time-Series

We start by using the time-series charting function `ui.Chart.image.series()` that allows you to create a time-series plot from an ImageCollection at a single location. You get one time-series per band of the input dataset. We take the TerraClimate dataset and select the bands for monthly maximum and minimum temperatures. The resulting chart is a [Line Chart](https://developers.google.com/chart/interactive/docs/gallery/linechart) that can be further customized using the `.setOptions()` method.

Here are the customization applied to the default time-series chart:

- `lineWidth`: Sets the thickness of the line
- `pointSize`: Sets the size of the data point
- `title`: Sets the chart title
- `vAxis`: Sets the options for Y-Axis. Axis label is specified using the `title` option.
- `hAxis`: Sets the options for X-Axis. Grid lines are specified using the `gridlines` option. Date format for tick labels is specified with `format` option.
- `series`: Sets the options for each individual time-series. Series count starts from 0.

![](images/gee_charts/time_series.png "Time-Series Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F01b_Time_Series_(complete))

{{< code-file "gee_charts/01-Time_Series_Charts/01b_Time_Series_(complete)" js >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F01c_Time_Series_(exercise))

```
// Exercise

// a) Delete the 'geometry' and add a new point at your chosen location
// b) Modify the chart options display the series with dashed lines
// c) Print the chart.

// See reference:
// https://developers.google.com/chart/interactive/docs/lines#dashed 
```

## 1.2 Time-Series with Trendlines

Google Charts can dynamically compute and display [Trendlines](https://developers.google.com/chart/interactive/docs/gallery/trendlines) on the chart. You can choose from linear, polynomial or exponential trendlines. The linear trendline fit a least-square regression model on the dataset. Here we take a time-series of precipitation data, aggregate it to yearly precipitation and then display a linear trendline to indicate whether we see an increasing or decreasing rainfall in the region.

Here are the styling options applied to the time-series chart:

- `vAxis.ticks`: Sets the tick positions for Y-Axis. We manually specify the exact tick marks we want.
- `gridlines.color`: Sets the color of the grid lines.
- `legend`: Sets the position of the legend. The `in` options makes the legend appear inside the chart.
- `series.visibleInLegend`: Sets whether a particular series label is visible in the legend.
- `trendlines`: Sets the option for trendlines. We override the default label using `labelInLegend` option.


![](images/gee_charts/time_series_trend.png "Time-Series Chart with Trendline")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F02b_Time_Series_With_Trend_(complete))

{{< code-file "gee_charts/01-Time_Series_Charts/02b_Time_Series_With_Trend_(complete)" js >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F02c_Time_Series_With_Trend_(exercise))

```
// Exercise

// a) Delete the 'geometry' and add a new point at your chosen location
// b) Modify the chart options to remove the legend from the chart.
// c) Print the chart.

// Hint: Use legend 'position' option
// See reference:
// https://developers.google.com/chart/interactive/docs/gallery/linechart
```


## 1.3 Time-Series at Multiple Locations

So far, we have learnt how to display time-series of one or more variables at a single location using the `ui.Chart.image.series()` function. If you wanted to plot time-series of multiple locations in a single chart, you can use the `ui.Chart.image.series.byRegion()` function. This function takes a FeatureCollection with one or more locations and extract the time-series at each geometry.

Here we take the Global Forecast System (GFS) dataset and create a chart of 16-day temperature-forecasts at 2 cities.


![](images/gee_charts/time_series_by_region.png "Time-Series Chart at Multiple Locations")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F03b_Time_Series_By_Region_(complete))

{{< code-file "gee_charts/01-Time_Series_Charts/03b_Time_Series_By_Region_(complete)" js >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F03c_Time_Series_By_Region_(exercise))

```
// Exercise

// a) Replace the 'geometry1' and 'geometry2' points with your chosen locations.
// b) Modify the chart options to limit the Y-Axis range to the 
//    actual range of temperatures at your chosen locations (i.e. between 20-45 degrees)
// c) Print the chart.
```


## 1.4 Multi-Year Time-Series

Another useful function to plot time-series is ``ui.Chart.image.doySeriesByYear()` that extracts and plots values from an image band at different Day-Of-Year (DOY) over many years. This type of chart is helpful visualize both inter-annual and inter-annual variations in a single chart.

Here we take the MODIS 16-day Vegetation Indices (VI) dataset and create a chart of NDVI Time-Series over 4 years.

Here are the styling options applied to the time-series chart:

- `interpolateNulls`: Sets whether to fill missing (i.e masked) time-series values
- `curveType`: Apply smoothing on the time-series by [fitting a function](https://developers.google.com/chart/interactive/docs/gallery/linechart#curving-the-lines).

![](images/gee_charts/time_series_by_year.png "DOY Time-Series Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F04b_Time_Series_By_Year_(complete))

{{< code-file "gee_charts/01-Time_Series_Charts/04b_Time_Series_By_Year_(complete)" js >}}

### Exercise

![](images/gee_charts/time_series_by_year_exercise.png "Exercise 04c")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A01-Time_Series_Charts%2F04c_Time_Series_By_Year_(exercise))

```
// Exercise

// a) Replace the 'geometry' with your chosen location.
// b) Modify the chart to specify custom colors for each year.
//    Use color codes from https://colorbrewer2.org/
// c) Modify the chart to plot only the time-series
//    with lines without any points.
// c) Print the chart.
```


# Module 2. Image Charts

{{< intro-media video="https://www.youtube.com/watch?v=6LYOBYujE8U&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=11" >}}
This section covers charting functions and techniques to plot values from an image. We will also learn how to deal with limitations of the charting API and create plots by extracting data from large regions.

[Start Module 2 Videos &#8599;](https://www.youtube.com/watch?v=6LYOBYujE8U&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=11)
{{< /intro-media >}}

## 2.1 Image Histogram

A histogram plot is a bar chart showing count of pixel values. Typically the pixel values are grouped into range of values called *buckets* on the X-Axis and the total count of pixels is shown on the Y-Axis.

Here we take the Harmonized Night Time Lights dataset that contains images from both DMSP and VIIRS sensors. 

Below is the list of styling options applied to the histogram:

- `hAxis.ticks`: Sets the tick labels on the X-Axis.
- `bar.gap`: Sets the gap between each histogram bar


![](images/gee_charts/image_histogram.png "Image Histogram")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A02-Image_Charts%2F01b_Image_Histogram_(complete))

{{< code-file "gee_charts/02-Image_Charts/01b_Image_Histogram_(complete)" js >}}

### Exercise

![](images/gee_charts/image_histogram_exercise.png "Exercise 01c")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A02-Image_Charts%2F01c_Image_Histogram_(exercise))

```
// Exercise

// The code now has a function createChart that creates a chart
// for the given year

// a) Change the name of the country to your chosen country
// b) Call the function to create histograms for the year 2010 and 2020
// c) Print the charts. 

// Tip: Adjust the hAxis.viewWindow parameter to appropriate values
//      for your chosen country
```

## 2.2 Image Scatter Chart

A scatter plot is useful to explore the relationship between 2 variables. In Earth Engine, you can extract the pixel values from an image using any of the sampling functions such as `sample()` or `stratifiedSample()` to get a FeatureCollection with pixel values for a random subset of the pixels. We can then plot the results using the built-in charting functions for FeatureCollections.

Here we use the Sentinel-2 Surface Reflectance dataset along with Global Surface Water Yearly Water History dataset to get reflectance values of water and non-water pixels within the chosen region. We then use the `ui.Chart.feature.groups()` function to plot the results. Note that you can explicitly set the desired chart type using the `setChartType()` function.

Below is the list of new styling options applied to the scatter plot:

- `titleTextStyle`: Sets the style of the title text.
- `dataOpacity`: Sets the transparency for the data points. Useful when you have overlapping data points.
- `pointShape`: Sets the shape of the marker from the [available marker shapes](https://developers.google.com/chart/interactive/docs/points).

![](images/gee_charts/image_scatterchart.png "Scatter Plot")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A02-Image_Charts%2F02b_Image_Scatter_Chart_(complete))

{{< code-file "gee_charts/02-Image_Charts/02b_Image_Scatter_Chart_(complete)" js >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A02-Image_Charts%2F02c_Image_Scatter_Chart_(exercise))

```
// Exercise
// The code now contains a function createChart() that creates a scatter plot
// between the chosen bands

// a) Delete the 'geometry' and add a new polygon at your chosen location
// b) Create a chart for B3 and B11
// c) Print the chart.
```


## 2.3 Image Class Areas (Table)

Many analysts would want to create a chart or a table showing areas of different landcover classes in an image. The EE API has a dedicated function `ui.Chart.Image.byClass()` that can tabulate image pixel values by class. 

Here we use the ESA Landcover 2021 dataset and create a **Table** chart of areas within the buffer zone of a location. Note that we are using `setChartType()` function with the option **Table** to create a table. Such tables are useful when you are creating apps and want to display a formatted table. The [Global Population Explorer](https://google.earthengine.app/view/population-explorer) is a good example where you can switch between a *Bar Chart* and a *Table* to display the results.


![](images/gee_charts/image_by_class_table.png "Table Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A02-Image_Charts%2F03b_Area_By_Class_Table_(complete))

{{< code-file "gee_charts/02-Image_Charts/03b_Area_By_Class_Table_(complete)" js >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A02-Image_Charts%2F03c_Area_By_Class_Table_(exercise))

```
// Exercise

// a) Delete the 'geometry' and add a new point at your chosen location
// b) Change the buffer distance to 10km and Area units to Square Kilometers
// c) Print the chart.
```

# Module 3. FeatureCollection Charts

{{< intro-media video="https://www.youtube.com/watch?v=oT7ajtbqNy8&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=17" >}}
[Start Module 3 Videos &#8599;](https://www.youtube.com/watch?v=oT7ajtbqNy8&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=17)
{{< /intro-media >}}

## 3.1 Image Class Areas (Pie Chart)

One of the biggest limitations of the GEE Charting API is that it cannot create charts from more than 10000000 pixels. While this may seem like a big number, you can easily run into this limit when working with images that cover large areas. If you try creating charts for large regions, you may run into an error such as below:

> *Image.reduceRegion: Too many pixels in the region. Found 159578190, but maxPixels allows only 10000000. Ensure that you are not aggregating at a higher resolution than you intended; that is a frequent cause of this error. If not, then you may set the 'maxPixels' argument to a limit suitable for your computation; set 'bestEffort' to true to aggregate at whatever scale results in 'maxPixels' total pixels; or both.*
{.quote}

![](images/gee_charts/chart_error.png "Chart Error")

Fortunately, there is a way around it. Earth Engine allows you to aggregate values from very large regions using reducers that have an option to specify a `maxPixels` parameter. You will need to use the appropriate reducer and create a FeatureCollection with the results. The resulting value can then be plotted easily using the charting functions.

Here we take the same dataset as the previous section, but try to summarize the area by class over a much larger region. We use a Grouped Reducer to compute the class areas and post-process the result into a FeatureCollection. If you find the code hard to understand, please review our article on [Calculating Area in Google Earth Engine](https://spatialthoughts.com/2020/06/19/calculating-area-gee/) for explanation.

We set the chart type to `PieChart` and plot the percentage of area of each class in the region.


Below is the list of new styling options applied to the pie chart:

- `pieSliceBorderColor`: Sets the edge color of each pie slice.
- `pieSliceTextStyle`: Sets the text style of pie slice labels.
- `pieSliceText`: Sets the format of the text.
- `sliceVisibilityThreshold`: Sets the threshold below which to group small slices into *others* category.


![](images/gee_charts/area_by_class_piechart.png "Pie Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A03-FeatureCollection_Charts%2F01b_Area_By_Class_Pie_Chart_(complete))

{{< code-file "gee_charts/03-FeatureCollection_Charts/01b_Area_By_Class_Pie_Chart_(complete)" js >}}

### Exercise

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A03-FeatureCollection_Charts%2F01c_Area_By_Class_Pie_Chart_(exercise))

```
/ Exercise

// a) Delete the 'geometry' and add a new point at your chosen location
// b) Modify the chart options to show one of the slices separated from the pie.
// c) Print the chart.

// Hint: Use the 'offset' property 
// https://developers.google.com/chart/interactive/docs/gallery/piechart#exploding-a-slice
```

![](images/gee_charts/area_by_class_piechart_exercise.png "Exercise 04c")

## 3.2 FeatureCollection Column Chart

In the previous example, we used the `ui.Chart.feature.byFeature()` function to create a plot from the properties of each feature. There are fewer built-in functions to create different plots from FeatureCollections, but we can always use the GEE API to process our data and create a FeatureCollection to meet our requirements. 

Here we take the WRI Global Power Plant Database and create a plot showing total installed capacity by fuel type for the chosen country. The FeatureCollection has one feature for each power plant, so we first need to process the collection to create one feature for each fuel type having a property with the total capacity. We use the a [Grouped Reducer](https://developers.google.com/earth-engine/guides/reducers_grouping) with the `reduceColumns()` function to calculate group statistics on a FeatureCollection.

We then use the `ui.Chart.feature.byFeature()` function to create a Bar Chart. 

{{< callout "info" >}}
Google Charts uses the term *Column Chart* for a vertical bar chart, while the term *Bar Chart* is used for a horizonal bar chart.
{{< /callout >}}


Below is the list of new styling options applied to the column chart:

- `backgroundColor`: Sets the background color for the whole chart.

![](images/gee_charts/group_stats_column_chart.png "Column Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A03-FeatureCollection_Charts%2F02b_Group_Statistics_Column_Chart_(complete))

{{< code-file "gee_charts/03-FeatureCollection_Charts/02b_Group_Statistics_Column_Chart_(complete)" js >}}

### Exercise


[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A03-FeatureCollection_Charts%2F02c_Group_Statistics_Column_Chart_(exercise))

```
// a) Change the country name to your chosen country
// b) Sort the groupFc by 'capacity_mw' property so the bars are plotted
//    from largest to smallest values
// c) Print the chart

// Hint: Use the .sort() function
```

![](images/gee_charts/group_stats_column_chart_exercise.png "Exercise 02c")


# 4. Advanced Charts

{{< intro-media video="https://www.youtube.com/watch?v=tm1guEctfOc&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=21" >}}
[Start Module 4 Videos &#8599;](https://www.youtube.com/watch?v=tm1guEctfOc&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=21)
{{< /intro-media >}}

## 4.1 DataTable Charts

The charting helper functions provided by the GEE Javascript API offer a simpler way to create many types of commonly used charts. But in doing so, it offers a subset of the functionality provided by Google Charts API. Whenever you find yourself limited by the built-in charting functions and want additional customization, you can use the `ui.Chart()` function which allows you to specify a Google Charts [DataTable](https://developers.google.com/chart/interactive/docs/reference#DataTable) for creating your chart. There are many options to create a DataTable object but I would recommend using the [Javascript Literal Initializer](https://developers.google.com/chart/interactive/docs/datatables_dataviews#javascriptliteral) which is more explicit and readable compared to other methods. You create a table object with a `cols` key containing column specifications and a `rows` key with the data values.

Here we take a sample dataset from the survey of [Users of open Big Earth data – An analysis of the current state](https://doi.org/10.1016/j.cageo.2021.104916) by Wagemann, J. et. al and reproduce a chart showing *Use of Programming Languages* for using the GEE Charts API. 

Below is the list of new styling options applied to the pie chart:

- `annotations.alwaysOutside`: Renders the annotations outside of the bars.
- `annotations.textStyle`: Sets the text style of the annotations.
- `annotations.boxStyle`: Sets the style of the box around annotation text.

![](images/gee_charts/datatable_columnchart.png "DataTable Column Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A04-Advanced_Charts%2F01b_DataTable_Chart_(complete))

{{< code-file "gee_charts/04-Advanced_Charts/01b_DataTable_Chart_(complete)" js >}}

### Exercise


[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A04-Advanced_Charts%2F01c_DataTable_Chart_(exercise))

```
// Exercise

// The DataTable now has an additional value with the 'f' key showing the formatted value

// a) Change the chart to show horizonal bars. Hint: Use the type 'BarChart'
// b) Fix the X and Y-axis labels
```

![](images/gee_charts/datatable_columnchart_exercise.png "Exercise 01c")


## 4.2 Box Plots

Many scientific analysis require showing the spread of values at each data point using a *Box Plot* or a *Whisker Plot*. Google Charts supports this using [Intervals](https://developers.google.com/chart/interactive/docs/gallery/intervals). To display the intervals, we must define a DataTable where certain columns are assigned the `role` of an `interval`. 

We start with a Sentinel-2 NDVI Time-Series at a farm polygon showing the median values within the polygon at each observation. We process the results using [Combined Reducers](https://developers.google.com/earth-engine/guides/reducers_intro#combining-reducers) and calculate the minimum, first quartile, second quartile, third quartile and maximum values. Since these values will be used in a DataTable, we apply additional formatting to create a dictionary for each row as per the Javascript literal format.

Below is the list of new styling options applied to the interval chart:

- `intervals`: Sets style of the interval values.
- `interval`: Override the style of selected intervals.

![](images/gee_charts/box_plot.png "Box Plot")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A04-Advanced_Charts%2F02b_Box_Plots_(complete))

{{< code-file "gee_charts/04-Advanced_Charts/02b_Box_Plots_(complete)" js >}}

### Exercise


[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3A04-Advanced_Charts%2F02b_Box_Plots_(exercise))

```
// Exercise

// a) Delete the 'geometry' and add a polygon at your chosen location.
// b) Modify the chart options hide the line connecting the bars.
// c) Print the chart.

// Hint: Set the lideWidth to 0.
```

![](images/gee_charts/box_plot_exercise.png "Exercise 02c")

# Exporting Charts

The charts produced by Google Earth Engine can be exported in SVG (Scalable Vector Graphics) format. This is a vector format that preserves the full-fidelity of the chart and can be converted to an image format at any resolution. Here are the steps to create a high-resolution graphic from your chart.

1 Once the chart is rendered in the Code Editor, click the arrow next to the chart to view it in a new tab.

![](images/gee_charts/export1.png)

2. Click the *Download SVG* button.

![](images/gee_charts/export2.png)

3. You can open the resulting SVG in a graphics software and export it at a chosen resolution from there. You can also use free web-based tools. Visit [https://www.svgviewer.dev/](https://www.svgviewer.dev/) and upload your SVG file.


![](images/gee_charts/export3.png)

4. Switch to the *.png* tab. Choose the scale factor. The higher the number the higher the resolution of the output file. Click *Download .png* button.


![](images/gee_charts/export4.png)

You now have a hi-resolution PNG image of your chart.

# Supplement

{{< intro-media video="https://www.youtube.com/watch?v=wWIDiettodw&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=26" >}}
[Start Supplement Videos &#8599;](https://www.youtube.com/watch?v=wWIDiettodw&list=PLppGmFLhQ1HKyrR75waIq6TfqL0ESlQao&index=26)
{{< /intro-media >}}

## Dual Y-Axis Chart

When you are plotting 2 series on a chart that have very different ranges - it makes sense to have 2 separate y-Axes. You can assign the left axis to one series and right axis to another using the `series.targetAxisIndex` option. Here's an example of plotting a monthly NDVI vs Rainfall time-series on the same chart.

![](images/gee_charts/dual_y_axis.png "Dual Y-Axis Chart")
{width="100%"}

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FDual_YAxis_Plots)

{{< code-file "gee_charts/Supplement/Dual_YAxis_Plots" js >}}

## Night Time Lights (NTL) Trends

The section on [Time-Series with Trendlines](#time-series-with-trendlines) covered how to add trendlines to the chart. We can apply this technique on a dataset of annual nighttime lights to see the effect of COVID19. We plot two series on a plot and display the trendline for the pre-covid series. This helps show the effect of COVID19 on the trend of nighttime lights.


![](images/gee_charts/ntl_trend.png "Annual NTL Trend")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FNight_Time_Lights_Trends)

{{< code-file "gee_charts/Supplement/Night_Time_Lights_Trends" js >}}

## Population Time Series

Earth Engine makes it very easy to plot variables over time and compare trends of different regions. Here we take the LandScan population dataset and compare the population of two countries over time.

![](images/gee_charts/population_time_series.png "Population Time-Series")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FPopulation_TimeSeries_Chart)

{{< code-file "gee_charts/Supplement/Population_TimeSeries_Chart" js >}}

## Daily Time Series Chart

This example shows how to work with Sentinel-5p dataset to aggregate and plot a daily time-series of atmospheric concentrations. Many times when plotting a daily time-series, you would see an shift between the grid labels and the data points. This is because all the GEE datasets have the timestamps in UTC - while the charts are created using your browser's timezone. The offset you see if due to the difference between your timezone and UTC. To avoid this - you can specify a timezone when working with dates in GEE as shown here.

Below is the list of new styling options applied to the time-series chart:

- `slantedText` and `slantedTextAngle`: Apply a rotation the axis labels
- `gridlines.units`: Specify a date format for the tick labels

![](images/gee_charts/no2_time_series.png "NO2 Daily Time-Series")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FDaily_Time_Series_Chart)

{{< code-file "gee_charts/Supplement/Daily_Time_Series_Chart" js >}}

## Surface Water Area Time Series

The [Global Surface Water](https://global-surface-water.appspot.com/) dataset is one of the best Landsat-derived ready-to-use dataset for studying surface water. Using the [JRC Yearly Water Classification History](https://developers.google.com/earth-engine/datasets/catalog/JRC_GSW1_4_YearlyHistory?hl=en), we can calculate the yearly surface water area anywhere in the globe and create a time-series chart. This example also shows how to customize the X-axis labels by supplying a list of Javascript date objects for `ticks` parameter.

![](images/gee_charts/surface_water_area.png "Surface Water Area Time-Series")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FSurface_Water_Area_TimeSeries_Chart)

{{< code-file "gee_charts/Supplement/Surface_Water_Area_TimeSeries_Chart" js >}}

## Histogram with Reducer

If you wish to compute histogram for a large region, you need to extract the image statistics using `ee.Reducer.fixedHistogram()` and create a FeatureCollection with the resulting values. This will allow you to Export large computations and you can then import the resulting FeatureCollection and use `ui.Chart.feature.byFeature()` to create the histogram.

![](images/gee_charts/histogram_reducer.png "Histogram of a Large Image")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FHistogram_with_Reducer)

{{< code-file "gee_charts/Supplement/Histogram_with_Reducer" js >}}

## Histogram of Multiple Bands

If you wish to compute a multi-band histogram, we can follow the same method used in the previous section [Histogram with Reducer](#histogram-with-reducer), but use the  `ui.Chart.feature.groups()` to create the plot.

![](images/gee_charts/multiband_histogram.png "Multi-band Histogram")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FMultiband_Histogram)

{{< code-file "gee_charts/Supplement/Multiband_Histogram" js >}}


## Precipitation Combo Chart

Google Charts also supports *Combo Charts* - where each series can be displayed with a different style. Here we create a chart with 2 series - monthly and cumulative precipitation. We can style each series independently using the *style* option. The script also shows how to add a border to the chart and adjust the margins to minimize whitespace.

![](images/gee_charts/precipitation_combochart.png "Precipitation Combo Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FPrecipitation_ComboChart)

{{< code-file "gee_charts/Supplement/Precipitation_ComboChart" js >}}

## Transect Chart

You can sample values from an image along a line transect and generate a FeatureCollection with latitude, longitude and DN values. This can be then plotted to create a transect chart like below.

![](images/gee_charts/transect.png)

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FTransect_Chart)

{{< code-file "gee_charts/Supplement/Transect_Chart" js >}}

## Logo Chart

A Table chart allows you to add an image along with any HTML-formatted text. You can use this to display a logo and a description along with a chart in your app.

![](images/gee_charts/logo_chart.png)

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FLogo_Chart)

{{< code-file "gee_charts/Supplement/Logo_Chart" js >}}

## Stacked Bar Chart (DataTable)

You can use the `isStacked` option to `true` on charts of type *ColumnChart* or *BarChart* to create a stacked chart. We continue with the dataset from the section on [DataTable charts](#datatable-charts) and create a stacked bar chart.


![](images/gee_charts/stacked.png "Regular vs. Stacked Bar Charts")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FDataTable_Stacked_BarChart)

{{< code-file "gee_charts/Supplement/DataTable_Stacked_BarChart" js >}}

## Colored Bar Chart (DataTable)

It is possible to assign a different color to each bar of a bar chart. You neeed to create a DataTable with a column having a *style* role and define the color for each row. Here we create a chart that uses a unique color for each bar that representing the year of forest loss. The chart has a one-to-one correspondence with the map palette - making it a very useful tool in interpretation of the spatial and temporal aspects of the trend.

![](images/gee_charts/colored_barchart.png "Colored Bar Chart")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FDataTable_Colored_Bars)

{{< code-file "gee_charts/Supplement/DataTable_Colored_Bars" js >}}

## Box Plot with Outliers (DataTable)

Regular box plot displays the whiskers at the minimum and maximum values. A variation of this is to instead first compute the Inter-Quartile Range (IQR) and display whiskers at *1.5 x IQR* above and below the IQR. If the minimum or maximum values fall outside of this range, they are displayed as outlier points. This script calculates the requires values and displays the outlier intervals as points.

![](images/gee_charts/box_plot_with_outliers.png "Box Plot with Outliers")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FBox_Plot_with_Outliers)

{{< code-file "gee_charts/Supplement/Box_Plot_with_Outliers" js >}}

## Spectral Profile Charts (DataTable)

Spectral profile charts allow you to review the spectral signature of all bands for different classes. Instead of just displaying mean spectra of multiple pixels, we can use a box plot to show the distribution and central tendency of pixels. The script shows how to automatically extract the requires statistics and create a box plot of spectral profiles for each class.

![](images/gee_charts/spectral_profile.png "Spectral Profile Charts")

[Open in Code Editor &#8599;](https://code.earthengine.google.co.in/?scriptPath=users%2Fujavalgandhi%2FGEE-Charts%3ASupplement%2FDataTable_Spectral_Profile)

{{< code-file "gee_charts/Supplement/DataTable_Spectral_Profile" js >}}

# References

- Google Earth Engine Developer Guide: [Chart Documentation](https://developers.google.com/earth-engine/guides/charts_overview)

# Data Credits

- Abatzoglou, J.T., S.Z. Dobrowski, S.A. Parks, K.C. Hegewisch, 2018, Terraclimate, a high-resolution global dataset of monthly climate and climatic water balance from 1958-2015, Scientific Data 5:170191, doi:10.1038/sdata.2017.191
- Funk, Chris, Pete Peterson, Martin Landsfeld, Diego Pedreros, James Verdin, Shraddhanand Shukla, Gregory Husak, James Rowland, Laura Harrison, Andrew Hoell & Joel Michaelsen. "The climate hazards infrared precipitation with stations-a new environmental record for monitoring extremes". Scientific Data 2, 150066. doi:10.1038/sdata.2015.66 2015.
- GFS: Global Forecast System 384-Hour Predicted Atmosphere Data. [Source](https://www.emc.ncep.noaa.gov/emc/pages/numerical_forecast_systems/gfs.php)
- MOD13Q1.006 Terra Vegetation Indices 16-Day Global 250m: Didan, K. (2015). MOD13Q1 MODIS/Terra Vegetation Indices 16-Day L3 Global 250m SIN Grid V006 [Data set]. NASA EOSDIS Land Processes DAAC. Accessed 2023-05-06 from [https://doi.org/10.5067/MODIS/MOD13Q1.006](https://doi.org/10.5067/MODIS/MOD13Q1.006)
- Li, Xuecao; Zhou, Yuyu; zhao, Min; Zhao, Xia (2020): Harmonization of DMSP and VIIRS nighttime light data from 1992-2020 at the global scale. figshare. Dataset. [https://doi.org/10.6084/m9.figshare.9828827.v5](https://doi.org/10.6084/m9.figshare.9828827.v5)
- Runfola D, Anderson A, Baier H, Crittenden M, Dowker E, Fuhrig S, et al. (2020) geoBoundaries: A global database of political administrative boundaries. PLoS ONE 15(4): e0231866. [https://doi.org/10.1371/journal.pone.0231866](https://doi.org/10.1371/journal.pone.0231866)
- Sentinel-2 Level-2A: Contains Copernicus Sentinel data.
- Zanaga, D., Van De Kerchove, R., Daems, D., De Keersmaecker, W., Brockmann, C., Kirches, G., Wevers, J., Cartus, O., Santoro, M., Fritz, S., Lesiv, M., Herold, M., Tsendbazar, N.E., Xu, P., Ramoino, F., Arino, O., 2022. ESA WorldCover 10 m 2021 v200. (doi:10.5281/zenodo.7254221)
- Global Energy Observatory, Google, KTH Royal Institute of Technology in Stockholm, Enipedia, World Resources Institute. 2019. Global Power Plant Database. Published on Resource Watch and Google Earth Engine. [http://resourcewatch.org/](http://resourcewatch.org/) [https://earthengine.google.com/](https://earthengine.google.com/)
- Wagemann, Julia, Siemen, Stephan, Seeger, Bernhard, & Bendix, Jörg. (2020). User requirements of Big Earth Data - Survey 2019 (0.1) [Data set]. Zenodo. [https://doi.org/10.5281/zenodo.4075058](https://doi.org/10.5281/zenodo.4075058)
- Elvidge, C.D, Zhizhin, M., Ghosh T., Hsu FC, Taneja J. Annual time series of global VIIRS nighttime lights derived from monthly averages:2012 to 2019. Remote Sensing 2021, 13(5), p.922, [https://doi.org/10.3390/rs13050922](https://doi.org/10.3390/rs13050922)
- Sims, K., Reith, A., Bright, E., McKee, J., & Rose, A. (2022). LandScan Global 2021 [Data set]. Oak Ridge National Laboratory. [https://doi.org/10](https://doi.org/10).
48690/1527702
- Hansen, M. C., P. V. Potapov, R. Moore, M. Hancher, S. A. Turubanova, A. Tyukavina, D. Thau, S. V. Stehman, S. J. Goetz, T. R. Loveland, A. Kommareddy, A. Egorov, L. Chini, C. O. Justice, and J. R. G. Townshend. 2013. "High-Resolution Global Maps of 21st-Century Forest Cover Change." Science 342 (15 November): 850-53. 10.1126/science.1244693 Data available on-line at: [https://glad.earthengine.app/view/global-forest-change](https://glad.earthengine.app/view/global-forest-change).
- Elvidge, C.D, Zhizhin, M., Ghosh T., Hsu FC, Taneja J. Annual time series of global VIIRS nighttime lights derived from monthly averages:2012 to 2019. Remote Sensing 2021, 13(5), p.922, doi:10.3390/rs13050922 doi:10.3390/rs13050922

# Citing and Referencing

You can cite the course materials as follows

* Gandhi, Ujaval, 2023. *Creating Publication Quality Charts with GEE* Course. Spatial Thoughts. [https://courses.spatialthoughts.com/gee-charts.html](https://courses.spatialthoughts.com/gee-charts.html)

# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
The course material (text, images, presentation, videos) is licensed under a [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

The code (scripts, Jupyter notebooks) is licensed under the MIT License. For a copy, see [https://opensource.org/licenses/MIT](https://opensource.org/licenses/MIT)

You are free to re-use and adapt the material but are required to give appropriate credit to the original author as below:

Copyright &copy; 2023 Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)
{{< /intro-media >}}

***
