---
title: "Agentic Coding for Geospatial (Full Course)"
tocDepth: 2
description: "A practical guide to using AI coding agents for real-world geospatial problems."
comments: true
---






# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=tfSCoHd8g2g" >}}
This course covers agentic coding workflows specializing in geospatial data science. You will get hands-on experience setting up your agent and understand how to use skills and MCP servers to augment domain-specific capabilities. We cover best practices for using coding agents to rapidly solve complex problems - grounded in established science and human-in-the-loop validation. We cover hands-on examples using Claude Code - including crime hotspot mapping, route optimization, and object detection from aerial imagery. You will also learn how to use agents to manage a personal knowledge base and create a website that automatically updates with new information.
{{< /intro-media >}}

# Get the Data Package

The code examples and reference materials used in this course are supplied to you in the `agentic_coding_geospatial.zip` file. Unzip this file to a directory - preferably to the `<home folder>/Desktop/agentic_coding_geospatial/` folder. 

Download [agentic_coding_geospatial.zip](https://github.com/spatialthoughts/courses/releases/download/data/agentic_coding_geospatial.zip).

{{< callout "info" >}}
Note: Certification and Support are only available for participants in our paid instructor-led classes. [Learn more](https://spatialthoughts.com/academy/).
{{< /callout >}}

# Get the Presentations

The presentations used in this course are available as Google Slides and PDF.

- Introduction and Course Overview: [Google Slides](https://docs.google.com/presentation/d/1gQV_YIBTE_o8ziY0Oza-BX8BOmvATfPq6vHaC4_cNKI/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_Introduction.pdf)
- Introduction to Agentic Coding: [Google Slides](https://docs.google.com/presentation/d/1iRaSLeWlBHvqVOyt5BSy2gkpDyhYlCQi-7P1XgN1p7M/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_Introduction_to_Agentic_Coding.pdf)
- Mapping Crime Hotspots: [Google Slides](https://docs.google.com/presentation/d/1QQ8xg4sUDbYMx8D9VXLCBN0Ox57-R_rTv4pfF8iDQGY/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_Mapping_Crime_Hotspots.pdf)
- Network Analysis and Route Optimization: [Google Slides](https://docs.google.com/presentation/d/1qF0D-697kSUbosBGBZkNYfQ7sn4pxcvGI53OpWs9dGE/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_Network_Analysis_and_Route_Optimization.pdf)
- Building an AI Second Brain: [Google Slides](https://docs.google.com/presentation/d/1w2N_7FtX4v9nHJoX-se3rLw-KcbfKepEhr9b6Lk7wPI/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_Personal_Knowledge_Base.pdf)
- Agent Skills: [Google Slides](https://docs.google.com/presentation/d/18zyVBK70rY-mv0tiZwKQqRO6pY1A4762HAYrJCVKCjk/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_Using_Skills.pdf)
- Using MCP Servers: [Google Slides](https://docs.google.com/presentation/d/1uaxad3a4VE9AqHTUwyfiSqUIEch9kJeAzN6n27FlFj4/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_Using_MCP_Servers.pdf)
- GeoAI: [Google Slides](https://docs.google.com/presentation/d/15vWZLJmcAAc_66IkVfVuh31NmpzwxhV7s33coDDM-B4/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Agentic_Coding_for_Geospatial_GeoAI_Basics.pdf)

# Get the Course Video

The course is accompanied by a video covering all the modules. This video is recorded from our live instructor-led classes and is edited to make it easier to consume for self-study. We have 2 versions of the video:

## YouTube

The video on YouTube is ideal for online learning and sharing. You may also turn on *Subtitles/closed-captions* and adjust the playback speed to suit your preference. [Access the YouTube Video &#8599;](https://youtu.be/tfSCoHd8g2g)

## Vimeo

We have also made full-length video available on Vimeo. This video can be downloaded for offline learning. [Access the Vimeo Video &#8599;](https://vimeo.com/1252335345?share=copy&fl=sv&fe=ci)

# Installation and Preparation

## Sign up for GitHub

Visit [GitHub.com](https://github.com/) and create a free account. If you already have an account, skip this step.

## Install Git and GitHub CLI

Follow our [Git and GitHub CLI Installation Guide](install-git-github.html) to install and configure Git and GitHub CLI.

## Install Conda and Set up an Environment

We will use conda to install the required Python packages and manage local development environments. 

Follow our step-by-step [Conda Installation Guide](install-conda.html) to install Miniconda for your operating system. Once you have a working conda installation, follow the steps below.

1. *(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Run the following commands to create a fresh environment and activate it.

```bash
conda create --name claude_code_workshop -y
conda activate claude_code_workshop
```

2. Now your environment is ready. We will install the required packages from `conda-forge`.

```bash
conda install -c conda-forge pandas geopandas matplotlib jupyterlab rioxarray gdal rio-cogeo ipykernel uv
```

Your local development environment is now ready.

## Install Visual Studio Code

We recommend Visual Studio Code (VS Code) editor for this course. 

Follow our step-by-step [Visual Studio Code Installation Guide](install-vscode.html) to install and configure VS Code on your system. Make sure to complete the steps to set VS Code as your default editor.

## Install Claude Code

Follow our step-by-step [Claude Code Installation Guide](install-claude-code.html) to install and configure Claude Code on your system.

*Note that you will need a Claude Pro subscription (or higher) to use Claude Code. The concepts apply to any coding agent, but the hands-on exercises are built around Claude Code, and commands and workflows differ a lot from one agent to the next. Having a Claude subscription lets you follow along step by step. Once you've learned the fundamentals of agentic coding, you will be able to use any coding agent of your choice (Codex, Copilot, OpenCode, etc.).*

## Install Obsidian

[Obsidian](https://obsidian.md/) is a free app for creating and managing notes. We will be using Obsidian for setting up your personal knowledge base using Claude. Visit [Obsidian Download](https://obsidian.md/download) page and install Obsidian for your platform.

## Sign up for OpenRouteService API

[OpenRouteService (ORS)](https://openrouteservice.org/) provides a free API for routing, distance matrix, geocoding, route optimization etc. using OpenStreetMap data. To obtain an API key, visit the [HeiGIT Sign Up page](https://account.heigit.org/signup) and create an account. Once your account is activated, you can visit the [Dashboard](https://account.heigit.org/manage/key) and copy the long string displayed under *Basic Key*. 

## Install QGIS

We will configure and use the QGIS MCP server to allow Claude Code to use QGIS directly. Please follow our [QGIS-LTR Installation Guide](install-qgis-ltr.html) to install QGIS. If you already have a recent QGIS version (`3.40+` or `4.0+`) installed on your computer, you can skip this step.


# Get Familiar with the Terminal

Our primary interface for this course will be the Terminal. We will now cover basic terminal commands that will help you get comfortable with the environment.

*(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. 

The following are some of the common terminal commands we will need to browse and manage files.


|   **Command**    | **Description**                     | **Example**     |
|:-----------------|:------------------------------------|:---------------------|
| `cd`             | Change directory                    | `cd Desktop` |
| `cd ..`          | Change to the parent directory      | `cd ..` |
| `ls`             | List files in the current directory | `ls` |
| `rm `            | Delete a file                       | `rm test.txt` |
| `rm -R`          | Delete a directory (Mac/Linux)      | `rm -R test` |
| `rm -Recurse`    | Delete a directory (Windows)        | `rm -Recurse test` |
| `mkdir`          | Create a directory                  | `mkdir test` |
| `cat`            | Print the contents of a file        | `cat test.txt` |
| `clear`          | Clear screen                        | `clear` |


# 1. Agentic Coding Basics

## 1.1 Introduction to Agentic Coding

{{< intro-media image="/images/agentic_coding_geospatial/agentic_coding.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1iRaSLeWlBHvqVOyt5BSy2gkpDyhYlCQi-7P1XgN1p7M/edit?usp=sharing" >}}

{{< /intro-media >}}

## 1.2 Setting up your Agent

A good practice is to always set up a [CLAUDE.md](https://code.claude.com/docs/en/memory) file for your project. This file contains instructions and rules to be followed when working inside the project directory. If you already have a directory with some code or have cloned a Git repository, Claude Code can automatically create the `CLAUDE.md` file using the `/init` command. Here we are starting with a blank project, so we will create a new `CLAUDE.md` file with instructions.

1. We will first navigate to the project directory and start Claude Code. *(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Use the `cd` command to change the current working directory to the project directory.

*Windows*

```bash
cd Desktop\agentic_coding_geospatial
```

*Mac/Linux*

```bash
cd Desktop/agentic_coding_geospatial
```

![](images/agentic_coding_geospatial/init1.png)

2. Once you are inside the project folder, launch Claude Code by entering the following command. The first time you start Claude Code inside a directory, there will be a security notification. You can choose **Yes, I trust this folder**. 

```bash
claude
```

![](images/agentic_coding_geospatial/init2.png)

3. Invoke the `/memory` command to set up the project `CLAUDE.md`

```
/memory
```

![](images/agentic_coding_geospatial/init3.png)

4. Select **Project instructions** and press *Enter*.

![](images/agentic_coding_geospatial/init4.png)

5. Your default editor (Visual Studio Code) will now open with a new `CLAUDE.md` file. Paste the following content and save the file. Close the file once saved.

```
# CLAUDE.md

## Geospatial Stack Preferences

- Prefer Python-based approaches
- Use existing packages instead of building solutions from scratch
- My preference for geospatial packages are below
  - Pandas for tabular data
  - GeoPandas for vector geospatial data
  - XArray ecosystem (rioxarray, xarray-spatial etc) for raster geospatial data
  - Scikit-learn for Machine Learning
  - GeoAI (geoai-py) for Deep Learning
  - Matplotlib/Folium/Lonboard for data visualization in notebooks

## Other Preferences

- Write code that is simple to understand and explain
- Always install python packages in a conda environment. Never install anything in the base environment. Ask the user for confirmation on their preferred conda environment before installing anything.
- Do not use emojis
```

![](images/agentic_coding_geospatial/init5.png)

6. Make sure you now have a `CLAUDE.md` file in your `<home folder>/Desktop/agentic_coding_geospatial/` folder.

![](images/agentic_coding_geospatial/init6.png)

7. You can also use the `/context` command to check if the file contents have been loaded into the current context. 

{{< callout "info" >}}
Note: Learn more about [Managing Context](https://code.claude.com/docs/en/best-practices#manage-context-aggressively)
{{< /callout >}}

```
/context
```

![](images/agentic_coding_geospatial/init7.png)

8. Verify that you have the Memory file in the context.

![](images/agentic_coding_geospatial/init8.png)

9. At the prompt, you can invoke several [commands](https://code.claude.com/docs/en/commands) for configuration. You can type `/help` to see all available commands. Let's run a few commands. First enable [Plan mode](https://code.claude.com/docs/en/permission-modes#analyze-before-you-edit-with-plan-mode) by entering the `/plan` command. Next choose the model using the `/model` command. The default model choice is good for now, and you can change the model at any time.

![](images/agentic_coding_geospatial/init9.png)

Now we are ready to use Claude Code for our first data analysis task.

## 1.3 Exploratory Data Analysis (EDA)

We will now use Claude Code to do some data exploration, cleaning and analysis. This will give you a feel of how agents work and how to guide them. We will take the Police.uk data on street-level crime for the City of London (The *Square Mile* area) and identify crime hotspots.

1. Enter the following prompt into Claude Code and press *Enter*. Make sure the *Plan mode* is on. This will ensure Claude Code will first make an implementation plan and wait for your approval before diving into coding.

```
I would like to do an exploratory data analysis of crime data in the folder data/london_crime_2024. 

* Give me a summary of the rows, columns and any missing data. 
* Flag any data quality issues. 
* Create charts showing different types of crime and monthly patterns.

Produce the output as a Python script and PNG images.
```

![](images/agentic_coding_geospatial/eda1.png)

2. As the project-level `CLAUDE.md` states, all the work needs to be done in a conda virtual environment. Claude Code will prompt you to choose an environment. Choose the **claude_code_workshop** environment created for this class and press *Enter*.

![](images/agentic_coding_geospatial/eda2.png)

3. For the *Output format*, choose **Python script + saved PNGs**.

![](images/agentic_coding_geospatial/eda3.png)

4. Review the answers and select *Submit answers*. Press *Enter*.

{{< callout "info" >}}
Note: Depending on your operating system, Claude Code version, and selected model, you may see a slightly different set of questions.
{{< /callout >}}

![](images/agentic_coding_geospatial/eda4.png)

5. Now Claude Code will go through the data and come up with a plan for building the required script for exploratory data analysis. You can review the plan and edit it as per your requirements. Use the *Ctrl+G* shortcut to open an editor with the plan and make any necessary edits. Once you are satisfied, confirm the execution by selecting **Yes, and use auto mode**.

![](images/agentic_coding_geospatial/eda5.png)

6. Claude Code will write the Python script and run it using the installed packages in the conda environment.

![](images/agentic_coding_geospatial/eda6.png)

7. Once done, it will print the summary of its findings.

![](images/agentic_coding_geospatial/eda7.png)

8. The analysis will also produce some charts in the `outputs/` subfolder.
 
![](images/agentic_coding_geospatial/london_crime_2024_eda.png)

## 1.4 Data Cleaning and Spatial Analysis (Mapping Crime Hotspots)

{{< intro-media image="/images/agentic_coding_geospatial/crime_hotspots.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1QQ8xg4sUDbYMx8D9VXLCBN0Ox57-R_rTv4pfF8iDQGY/edit?usp=sharing" >}}

{{< /intro-media >}}

Now that we have a good understanding of the data structure, we can ask Claude Code to help us with analyzing the data. In this section, we will go through the workflow of identifying theft hotspots. Starting with data cleaning, we will iteratively improve our analysis and learn how we can use existing references (research papers, manuals etc.) to ground the behavior of the model.

1. Back in Claude Code, switch to *Plan mode*. You can press *Shift+Tab* until you see *plan mode on*. Enter the following prompt. Claude Code will ask you clarifying questions. You can read through the explanation and select the options that make sense for the analysis.

```
I want to analyze theft hotspots. 
Help me select the categories for theft crimes and filter the data.
```

![](images/agentic_coding_geospatial/hotspot1.png)

2. For the *merge goal*, select **Align to official ONS groupings**.

![](images/agentic_coding_geospatial/hotspot2.png)

3. Select *Submit answers* and press *Enter*.

![](images/agentic_coding_geospatial/hotspot3.png)

4. Review the plan and make any adjustments if required. Select **Yes, and use auto mode** to proceed.

![](images/agentic_coding_geospatial/hotspot4.png)

5. Claude Code will produce a merge script and the output CSV file.

![](images/agentic_coding_geospatial/hotspot5.png)

6. This is the cleaned version of our original dataset. We can use this for mapping hotspots. Switch to *Plan mode* (*Shift+Tab*) and enter the following prompt. 

```
I want to map the theft hotspots. 
Suggest what would be the best technique for the analysis.
```

![](images/agentic_coding_geospatial/hotspot6.png)

7. Answer the clarifying questions and select the **Kernel Density Estimation (KDE)** as the technique. Select *Submit answers* and press *Enter*.

![](images/agentic_coding_geospatial/hotspot7.png)

8. Once the analysis is planned, enter the following prompt to build the script.

```
Use Kernel Density Estimation (KDE) technique.
Create a static visualization using matplotlib.
```

![](images/agentic_coding_geospatial/hotspot8.png)

9. Claude Code will produce a script and a map with hotspot visualization.

![](images/agentic_coding_geospatial/hotspot9.png)

![](images/agentic_coding_geospatial/theft_hotspot_kde.png)

10. While this is a good starting point, we can improve it by providing well-known and high quality reference material to guide the implementation. We have an extract of a research report [Mapping Crime: Understanding Hot Spots](https://www.ojp.gov/pdffiles1/nij/209393.pdf) that contains useful tips and best practices for crime mapping. We can improve our analysis by using this reference. Switch to *Plan mode* (*Shift+Tab*) and enter the following prompt.

```
I have some reference material for crime mapping at
https://github.com/spatialthoughts/courses/releases/download/documents/hotspots.pdf
Incorporate suggestions from that and give me an updated plan.
Follow the reference exactly and report any deviations in the plan.
```

![](images/agentic_coding_geospatial/hotspot10.png)

11. Select the option to use the **Quartic kernel** and deny option to extend the analysis beyond the scope of the original request.

![](images/agentic_coding_geospatial/hotspot11.png)

12. Once the plan is ready, review it. We can be explicit about the desired output, so you can select **Tell Claude what to change**.

![](images/agentic_coding_geospatial/hotspot12.png)

13. Ask for the following change.

```
Save the updated script and chart with the _v2 suffix.
```

![](images/agentic_coding_geospatial/hotspot13.png)

14. Claude Code will build the required script and produce the new hotspot visualization. 

![](images/agentic_coding_geospatial/hotspot14.png)


![](images/agentic_coding_geospatial/theft_hotspot_kde_v2.png)

15. The new map is much more interpretable and based on a scientifically validated technique. Let's extract the hotspots. Enter the following prompt.

```
Use the criteria "Greater than 5x mean" to extract hotspots and convert them to polygons.
Save the results as a GeoJSON london_theft_hotspots.geojson.
```

![](images/agentic_coding_geospatial/hotspot15.png)

16. The raster hotspots will be vectorized using the given threshold and saved as a GeoJSON file.

![](images/agentic_coding_geospatial/hotspot16.png)

17. We can visualize and explore the results in GeoLibre. Open [https://web.geolibre.app/](https://web.geolibre.app/) in a browser. Drag and drop the GeoJSON file and verify the results.

![](images/agentic_coding_geospatial/hotspot17.png)

## Useful Commands

* `/usage`: Check your plan utilization in the current session and how much quota is left.
* `/clear`: Reset context between unrelated tasks. Long sessions with irrelevant context can reduce performance.
* `claude --resume`:  Resume from a previous session. Use `/rename` to give an easy to remember name for your session.

# 2. Building Complex Workflows

## 2.1 Using Web APIs (Network Analysis and Route Optimization)

{{< intro-media image="/images/agentic_coding_geospatial/optimization.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1qF0D-697kSUbosBGBZkNYfQ7sn4pxcvGI53OpWs9dGE/edit?usp=sharing" >}}
In this section, we will learn how to use Claude Code to build Jupyter notebooks for data analysis and interactively guide the agent to reach the desired solution and validate the results. We will be implementing a real-world scenario of optimizing delivery routes based on a route optimization algorithm.

In your data package, you will find the following files in the `data/route_optimization/` folder.

* `Delivery_Locations.geojson`: A set of 100 addresses in Washington DC area representing delivery locations.
* `Grocery_Store_Locations.geojson`: A set of 14 grocery store locations which need to fulfill the delivery to these locations.

We will use Claude Code to build a Jupyter Notebook that builds an end-to-end workflow that loads the data, finds optimal delivery routes and writes PDF manifests with delivery schedule for each store.
{{< /intro-media >}}

## 2.2 Using Claude Code in VS Code

Let's install the **Claude Code for VS Code** extension.

1. Click the *Extensions* button on the left-hand panel. Search for **Claude** and select the **Claude Code for VS Code by Anthropic** extension.

![](images/agentic_coding_geospatial/vscode1.png)

2. Click *Install*.

![](images/agentic_coding_geospatial/vscode2.png)

3. Once installed, it can be invoked from the *Toggle Chat* button and selecting the *Claude Code* tab. 

![](images/agentic_coding_geospatial/vscode3.png)

## 2.3 Building Notebooks

Now that we have Claude Code running inside VS Code, we can prompt it to build a Jupyter notebook for us.

1. Ensure the course folder `agentic_coding_geospatial` is open in VS Code. Enter the following prompt.

```
I want to build a notebook to find optimal delivery routes. 
Create a new notebook scripts/route_optimization.ipynb
Read the .geojson files in data/route_optimization/ folder and
display the data on an interactive map.
```

![](images/agentic_coding_geospatial/notebook1.png)

2. This is a simple and straightforward task. Our project level `CLAUDE.md` already has preferences listed for how to set up the environment and what packages to use. Claude Code will start creating the notebook and will pause periodically for confirmation. You can choose **Yes** to proceed.

![](images/agentic_coding_geospatial/notebook2.png)

3. Once the task finishes, a new notebook `route_optimization.ipynb` will be created in the `scripts/` folder as instructed.

![](images/agentic_coding_geospatial/notebook3.png)

4. Locate the notebook in the *Explorer* tab and double-click to open it. The notebook will have the datasets visualized on an interactive map. The default folium map uses basemap tiles form Carto which requires an API key at time of writing this course. If the agent chose to use the default visualization from GeoPandas/Folium and the basemap tiles do not load, you can add a follow-up prompt to use a different basemap service.

```
Use the OpenStreetMap.Mapnik basemap from xyzservices package.
Update CLAUDE.md to use this as the default for folium based maps.
```

![](images/agentic_coding_geospatial/notebook4.png)

## 2.4 Interactive Data Analysis

Now, let's build the core of our data analysis to find the optimal delivery routes. This is a complex problem that requires a lot more context and direction. We will use the *Plan mode* and guide Claude Code towards building the code that solves the problem.

1. Make sure the notebook `route_optimization.ipynb` is open. Open Claude Code from the *Toggle Chat* button.

![](images/agentic_coding_geospatial/interactive1.png)

2. Switch to *Plan mode*.

![](images/agentic_coding_geospatial/interactive2.png)
{width="50%"}

3. Enter the following prompt.

```
I want to use OpenRouteService API. 
Give me options on different approaches to plan for the most optimal delivery routes from each store. 

Here are the constraints:

- A single trip will consist of 10 deliveries at maximum.
- The delivery will originate at a grocery store and end at the same delivery store.
- All stores are capable of fulfilling the order but can do a maximum of 5 delivery trips each day.

The goal is to minimize the total distance traveled.

The output is the assignment and delivery schedule for each store along with a GeoJSON of the optimal delivery routes for visual inspection.
```

![](images/agentic_coding_geospatial/interactive3.png)
{width="50%"}

4. Claude Code will trigger the *AskUserQuestion* tool to collect more information. For the Vehicle Routing Problem (VRP) approach, select the **ORS Optimization API (VROOM)**.

![](images/agentic_coding_geospatial/interactive4.png)
{width="60%"}

5. We need to enter our API key. Select **Other** and enter the API key in the response below, replacing the `<your-api-key>` with your actual API key. If you do not have your key handy, you can login to your [HeiGIT Account](https://account.heigit.org/manage/key) and copy the long string displayed under *Basic Key*. 

```
Yes, I have a key. Save the API key in a separate cell in the notebook.

ORS_API_KEY='<your-api-key>'
```

![](images/agentic_coding_geospatial/interactive5.png)
{width="60%"}

6. For the *Conda env*, select the **claude_code_workshop** conda environment that we have set up. You can then click *Submit answers*.

![](images/agentic_coding_geospatial/interactive6.png)
{width="60%"}

7. As we are asking for delivery schedules, you may be prompted to choose store operating hours. We keep things simple and choose **Trip order per store** listing.

![](images/agentic_coding_geospatial/interactive7.png)
{width="60%"}

8. After obtaining the necessary information, Claude Code will kick-off an agent to do the planning. Approve any permissions it may need.

![](images/agentic_coding_geospatial/interactive8.png)
{width="60%"}

9. The OpenRouteService API has limits on how many Origin-Destination pairs it can solve. If you get prompted to choose for an approach, choose **Two-stage: assign + batch, then ORS Optimization per trip** approach.

![](images/agentic_coding_geospatial/interactive9.png)
{width="60%"}

10. Once the plan is ready, it will be opened in VS Code. Review the plan and suggest any changes by adding comments. You can select any text and enter comments on what you would like changed. For example, in the initial plan that Claude Code came up with - it wanted to use the `openrouteservice` Python package. We can instead ask it to use the API directly instead of a client library by adding a comment like below.

```
Instead, use the REST API directly from https://api.heigit.org/
```

![](images/agentic_coding_geospatial/interactive10.png)

11. After adding the comment, choose **Send feedback and keep planning**.

![](images/agentic_coding_geospatial/interactive11.png)
{width="60%"}

12. Once the plan is modified and you are satisfied, choose **Yes, and auto-accept**.

![](images/agentic_coding_geospatial/interactive12.png)

13. Claude Code will now start implementing the plan. 

![](images/agentic_coding_geospatial/interactive13.png)
{width="60%"}

14. Once the notebook is built, it will also test it to ensure it runs without any errors. Once everything is done, it will print a summary.

![](images/agentic_coding_geospatial/interactive14.png)
{width="60%"}

15. Open the notebook and review the results. You will see the map with the planned routes for all the delivery locations.

![](images/agentic_coding_geospatial/interactive15.png)

## 2.5 Validation and Export

When building with AI - you need to spend most of your time validating the results and guiding the model. Let's learn some techniques for validation.

1. When reviewing the initial output of the delivery route, you will notice that some of the routes are very long and does not look optimal. We can ask Claude Code to fix this using the following prompt.

```
I see that some stores are not assigned any deliveries even if they are quite close to an address. 
The assignment tries to assign 10 deliveries in each route - 
making some of them quite long while nearby stores end up without any deliveries.
Update the plan to address this problem.
```

![](images/agentic_coding_geospatial/validation1.png)

2. Claude Code will go through the notebook and come up with a fix. Give your approval to apply the fix.

![](images/agentic_coding_geospatial/validation2.png)

3. Your prompt will also force Claude Code to do a more thorough validation of the results.

![](images/agentic_coding_geospatial/validation3.png)
{width="50%"}

4. The updated routes look much better, but we still need to do a closer inspection. We can export the results in any vector data format, so we can use a GIS to view and verify it better. Enter the below prompt.

```
Save the routes as a single GeoJSON file in the outputs/route_optimization/
folder so I can validate the results.
```

![](images/agentic_coding_geospatial/validation4.png)
{width="50%"}

5. A new file `routes.geojson` will be created. Locate it in the VS Code *Explorer*. Right-click and select *Reveal in File Explorer* to open the folder on your computer.

![](images/agentic_coding_geospatial/validation5.png)

6. We can visualize and explore the results in GeoLibre. Open [https://web.geolibre.app/](https://web.geolibre.app/) in a browser. Drag and drop `routes.geojson`, along with the source data `Delivery_Locations.geojson` and `Grocery_Store_Locations.geojson` and verify the results.

![](images/agentic_coding_geospatial/validation6.png)

7. Once we are satisfied with the output, we can generate PDF manifests with the planned routes. These files are the output from our analysis that can be handed over to the operations team for implementation. Enter the following prompt. If prompted for a PDF library, choose **Install reportlab** and click *Submit answers*.

```
Generate PDF manifests in the outputs/route_optimization/ folder containing
delivery order and addresses for each trip.
1 manifest per store.
```

![](images/agentic_coding_geospatial/validation7.png)
{width="50%"}

8. The code will be added to the notebook and PDFs will be generated.

![](images/agentic_coding_geospatial/validation8.png)
{width="50%"}

9. The PDFs now contain delivery routes for each store.

![](images/agentic_coding_geospatial/validation9.png)
{width="60%"}

# Assignment

Now you are ready to put your agentic coding skills to test by solving a spatial analysis problem from scratch. 

**Problem Statement**

You are a data scientist for a real-estate company who wants to enhance their property listings by assigning a **livability score** to each of their properties to help buyers pick properties that suit their lifestyle. 

Your task is to calculate such a score for all the *Apartment Buildings* in your city. Consider the factors that are important to home buyers. You can design the score using metrics such as:

* Total number of parks within a certain distance
* Total number of restaurants within a certain distance
* Distance to the nearest metro/rail/bus stop
* Distance to the nearest school
* ...

These are some examples and you can pick the criteria that make sense to you based on the knowledge of your city. You can use OpenStreetMap to obtain the data for apartment building polygons and the required amenities.

**Required output**

* A GeoPackage containing the apartment buildings layer enriched with attributes for each factor and the final livability score.
* A 1-2 page report on your analysis describing the methodology and steps you have taken to validate the results. 

Below are example reports shared by participants of our live class for inspiration:

* [Livability of Stockholm's apartment buildings](https://github.com/spatialthoughts/courses/releases/download/documents/stockholm_livability_report.pdf) by Marco Hernández
* [Bozeman Apartment Livability Index: Methodology Report](https://github.com/spatialthoughts/courses/releases/download/documents/Bozeman_Livability_Index_Methodology_Report.pdf) by Colin A. Shaw

**Tips**

* You can prompt the agent to use the Python package `osmnx` which can easily extract the required data from OpenStreetMap.
* Instead of trying to one-shot the whole analysis, build your notebook by prompting the agent to plan and build one step at a time. Validate the output from each step before moving to the next.
* Start simply and use a simple buffer / linear distance. You may add an option to use a network distance or isochrone instead of a simple circular buffer for more realistic distances.
* Look at methodology followed by existing livability scores on websites such as [AreaVibes](https://www.areavibes.com/madison-wi/capitol/) and [PropTiger](https://www.proptiger.com/buzz/livability-score).


# 3. Building an AI Second Brain

{{< intro-media image="/images/agentic_coding_geospatial/personal_knowledge.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1w2N_7FtX4v9nHJoX-se3rLw-KcbfKepEhr9b6Lk7wPI/edit?usp=sharing" >}}
An AI second brain is a persistent digital memory system that stores your notes and ideas. Andrej Karpathy popularized the idea of implementing such a knowledge base using the note taking app Obsidian and coding agents like Claude Code. In this section, we will take the core ideas behind the [LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) system and learn how to set up a simplified version to collect, organize and maintain an archive of your notes and bookmarks. We will also publish and host them as an auto-updating website on GitHub Pages so you can always find and recall items from your archive.
{{< /intro-media >}}

## 3.1 Setting up your Personal Knowledge Base

We will now create a new folder on your computer and set up a structure to create a personal knowledge base.

1. *(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Create a new directory using the `mkdir` command.

*Windows*

```bash
mkdir Desktop\personal_knowledge_base
```

*Mac/Linux*

```bash
mkdir Desktop/personal_knowledge_base
```

![](images/agentic_coding_geospatial/folder_setup1.png)

2. Next, switch to the directory using the `cd` command.

*Windows*

```bash
cd Desktop\personal_knowledge_base
```

*Mac/Linux*

```bash
cd Desktop/personal_knowledge_base
```

![](images/agentic_coding_geospatial/folder_setup2.png)

3. Start Claude Code and when prompted, choose **Yes, I trust this folder**. 

```bash
claude
```

![](images/agentic_coding_geospatial/folder_setup3.png)

4. Invoke the `/memory` command to set up the project `CLAUDE.md`

```
/memory
```

![](images/agentic_coding_geospatial/folder_setup4.png)

5. Select **Project instructions** and press *Enter*.

![](images/agentic_coding_geospatial/folder_setup5.png)

6. Your default editor (Visual Studio Code) will now open with a new `CLAUDE.md` file. Paste the following content and save the file. Close the file once saved.

{{< code-file "agentic_coding_geospatial/personal_knowledge_base/CLAUDE.md" text >}}

![](images/agentic_coding_geospatial/folder_setup6.png)

7. Once the `CLAUDE.md` is set up, enter the following prompt.

```
Read CLAUDE.md and set up the folder structure for my notes
```

![](images/agentic_coding_geospatial/folder_setup7.png)

8. Claude Code will set up the structure as per instructions in the `CLAUDE.md` file.

![](images/agentic_coding_geospatial/folder_setup8.png)

## 3.2 Populating Notes with Obsidian

Obsidian works with a folder of plain Markdown files called a vault. We will open our knowledge base folder in Obsidian, add a few notes and ask Claude Code to process them into linked topic pages. We will also learn how to clip web pages directly into the vault using the Obsidian Web Clipper.

1. Launch Obsidian. Click *Open* and browse to the `personal_knowledge_base` folder to open it as a vault.

![](images/agentic_coding_geospatial/obsidian1.png)
{width="50%"}

2. You will see your `personal_knowledge_base` folder along with the subfolders created in the previous step. Select the `raw/New_Notes.md` file.

![](images/agentic_coding_geospatial/obsidian2.png)

3. Add some notes to this file. Each new line becomes a separate note. You can copy the following 3 notes to get started.

```
https://cloudnativegeo.org/blog/2026/02/the-technical-debt-of-earth-embedding-products/ Article comparing different earth embeddings

https://github.com/montimaj/agribound Python package for delineating field boundaries

https://zenodo.org/records/18647054
```

![](images/agentic_coding_geospatial/obsidian3.png)

4. In the Claude Code session, enter the following prompt.

```
Ingest new notes
```

![](images/agentic_coding_geospatial/obsidian4.png)

5. Claude Code will visit the URLs and populate each note with a summary, keywords and topics.

![](images/agentic_coding_geospatial/obsidian5.png)

6. You will see new files appear in your Obsidian vault. Open the `notes/` folder to see the newly created pages. The `index.md` is the homepage for the knowledge base where all topics are listed.

![](images/agentic_coding_geospatial/obsidian6.png)

7. You can open individual topic pages to see the notes contained in them.

![](images/agentic_coding_geospatial/obsidian7.png)

8. Each note has links to different topics. You can visualize these connections using a graph view. Click on the *Open graph view* button.

![](images/agentic_coding_geospatial/obsidian8.png)

9. The default visualization includes all subfolders along with the `index.md` file. We can remove them from the view to see the actual shape of the notes. Click *Filters* and enter the following expression. You can also toggle the *Existing files only* and *Orphans* buttons.

```
path:notes  -file:log -file:index
```

![](images/agentic_coding_geospatial/obsidian9.png)

10. You will now see the connection between the notes clearly.

![](images/agentic_coding_geospatial/obsidian10.png)

11. To help collect and add notes from the web to your vault, you can use the [Obsidian Web Clipper](https://obsidian.md/clipper) extension. Install the extension for your browser. Once installed, locate the icon in your browser's extension area.

![](images/agentic_coding_geospatial/obsidian11.png)

12. The Web Clipper lets you extract text from any web page and save it directly to your Obsidian vault. Many websites - such as ones requiring user login - are not accessible by AI Agents. The extension makes it easy to add such pages as notes. Visit the following post from LinkedIn and click the *Obsidian Web Clipper* icon.

{{< callout "info" >}}
Note: If you do not have a LinkedIn account, you can use any other web page for this step.
{{< /callout >}}

```
https://www.linkedin.com/feed/update/urn:li:activity:7478690057026207745/
```

![](images/agentic_coding_geospatial/obsidian12.png)

13. The extension will populate a note. Change the folder name to be **raw** instead of the default *Clippings*. Click *Add to Obsidian* button.

![](images/agentic_coding_geospatial/obsidian13.png)

14. A new Markdown page will be added in the `raw/` folder. Our vault is set up to process all the inputs from this folder, so we can now ask Claude Code to process this note.

![](images/agentic_coding_geospatial/obsidian14.png)

15. Enter the following prompt in Claude Code.

```
Ingest new notes
```

![](images/agentic_coding_geospatial/obsidian15.png)

16. The vault will be updated with the new note.

![](images/agentic_coding_geospatial/obsidian16.png)


## 3.3 Publishing Your Notes Website

Claude Code can build, deploy and update websites. We will learn how to use these capabilities by turning our local Obsidian folder into a static website and host it for free on GitHub Pages. We will also configure it so it updates automatically every time we add new notes to our personal knowledge base. This allows you to always access and search your notes from anywhere.

1. We will first verify and ensure you are logged in to your GitHub account in the Terminal. *(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window and enter the following command. If you get an error message, or do not see your account listed, follow our [Configure GitHub CLI](install-git-github.html#configure-github-cli) to complete the steps for logging in.

```bash
gh auth status
```

![](images/agentic_coding_geospatial/website1.png)

2. We have provided a template for a website based on the MkDocs static site generator. Visit the template repository at [https://github.com/spatialthoughts/personal-notes-website-template](https://github.com/spatialthoughts/personal-notes-website-template)

![](images/agentic_coding_geospatial/website2.png)

3. Copy the instructions for Claude Code from the `README.md` page.

![](images/agentic_coding_geospatial/website3.png)

4. Paste it in your Claude Code session and press *Enter*.

![](images/agentic_coding_geospatial/website4.png)

5. You will be prompted to enter a repository name for your website. Pick the repository name of your choice.

![](images/agentic_coding_geospatial/website5.png)

6. Claude Code will now copy the relevant files from the template and set up your vault as a MkDocs website. Enter the following prompt to push your changes to GitHub and make the website live.

```
Push the changes
```

![](images/agentic_coding_geospatial/website6.png)

7. GitHub provides free hosting service for public repositories via GitHub Pages. Select **Yes, create public repo** when prompted to choose what type of repository to set up.

![](images/agentic_coding_geospatial/website7.png)

8. Claude Code will use the `gh` command to create and configure the repository. Once the deployment is complete, you can go to the URL of your website displayed in the output.

![](images/agentic_coding_geospatial/website8.png)

9. You will see all your notes from the Obsidian vault published on the website.

![](images/agentic_coding_geospatial/website9.png)

10. The website is set up to auto-deploy whenever a new change is pushed. Let's test this. Enter a new note in your Obsidian vault.

{{< callout "info" >}}
Tip: You can indicate the main topic for the note by enclosing it in `[[ ]]`. This is the Obsidian syntax for indicating internal links.
{{< /callout >}}

```
https://www.geomermaids.com/cookbook/duckdb-spatial/ Optimizing DuckDB Spatial Queries [[SQL]]
```

![](images/agentic_coding_geospatial/website10.png)

11. Ask Claude Code to **Ingest new notes** and it will update the vault and push updates to the GitHub repository.

![](images/agentic_coding_geospatial/website11.png)

12. Wait for 1-2 minutes for the GitHub Action to deploy the updated site. You will see the new site with the updated note.

![](images/agentic_coding_geospatial/website12.png)

## Useful Resources

* [LLM-Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f): Andrej Karpathy's original write-up on setting up a personal knowledge base.
* [Karpathy's LLM Wiki - Full Beginner Setup Guide](https://www.youtube.com/watch?v=iXd0t60YmMw): Video tutorial on setting up a full LLM-Wiki knowledge base.
* [OpenKnowledge](https://openknowledge.ai/): AI-native markdown editor. Similar to Obsidian but fully open-source and comes with a [built-in template](https://openknowledge.ai/docs/workflows/karpathy-llm-wiki) for building a personal knowledge base.


# 4. Agent Skills

{{< intro-media image="/images/agentic_coding_geospatial/skills.png" alt="View Presentation" link="https://docs.google.com/presentation/d/18zyVBK70rY-mv0tiZwKQqRO6pY1A4762HAYrJCVKCjk/edit?usp=sharing" >}}
Skills are a set of instructions that teach an AI agent how to perform specific, multi-step workflows. [Skills in Claude Code](https://code.claude.com/docs/en/skills) are defined by a `SKILL.md` containing natural-language instructions for the agent along with specific examples and patterns. You can also publish your skill on GitHub and make it available for others to download and use with their own agent.
{{< /intro-media >}}

## 4.1 Installing a Skill

There are multiple ways to install skills. The [`npx skills`](https://github.com/vercel-labs/skills) command provides an easy way to install skills for a wide range of coding agents. However this requires installation of Node.js on your system. For Claude Code, you can install skills directly as plugins. We will install Matt Pocock's [Skills for Real Engineers](https://github.com/mattpocock/skills/) - which contain many widely used agent skills for engineering and productivity.

1. *(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Activate the course environment and use the `cd` command to change the current working directory to the project directory. Run the following command to install the skills as a plugin. You will see a message confirming that the plugin was installed with the `user` scope, which makes the skills available in all your projects.

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

![](images/agentic_coding_geospatial/installskill1.png)

2. Start Claude Code by entering `claude`. Type `/skills` and press *Enter* to list the available skills.

```
/skills
```

![](images/agentic_coding_geospatial/installskill2.png)

3. You will see the skills installed by the plugin, with names starting with `mattpocock-skills:`. Use the arrow keys to scroll through the list, or type `/` to search. Press *Esc* to close.

![](images/agentic_coding_geospatial/installskill3.png)


## 4.2 Using a Skill (Earth Embeddings Research)

You can invoke a skill directly by typing `/` followed by the skill name. We will use the `research` skill to investigate a question using primary sources.

1. Enter the following prompt. It starts with the name of the skill, followed by the question we want to research.

```
/mattpocock-skills:research What earth embedding model is best suited for
mapping agriculture?
```

![](images/agentic_coding_geospatial/usingskill1.png)

2. Claude Code will follow the instructions in the skill. In this instance it started a background agent that worked from primary sources only, such as model papers, official model cards and benchmark papers. 

{{< callout "info" >}}
Research tasks can take a while, you may move to the next section of the course to explore other skills while the background agent is working.
{{< /callout >}}

![](images/agentic_coding_geospatial/usingskill2.png)

3. Once the sub-agent has finished, Claude Code will summarize the findings, including a suggested next step and any gaps in the research.

![](images/agentic_coding_geospatial/usingskill3.png)

4. The full report will be saved as a Markdown file in the folder of your project. Open it in Visual Studio Code to read the recommendation along with the references.

![](images/agentic_coding_geospatial/usingskill4.png)

## 4.3 Using a Skill (QGIS Plugin Design)

Skills can be triggered automatically when your prompt matches the task handled by a skill. Each skill has a description, and Claude Code uses it when the keywords in your prompt match the description. We will use the `/mattpocock-skills:grill-me` skill to refine an idea for a QGIS plugin before writing any code. The skill makes Claude Code interview you with a series of questions until every design decision is settled. The result of the process is an implementation plan.

1. Enter the following prompt. We do not name the skill, but the phrase *Grill me* matches the description of the `grilling` skill. Claude Code will load the skill automatically and start asking questions. Each question comes with a set of options and a recommendation.

```
I want to build a QGIS plugin to load data from our company's PostGIS database.
Grill me on this idea.
```

![](images/agentic_coding_geospatial/grillme1.png)

2. Answer the questions that need your input and accept the recommendations for the rest. Here we explain the real problem the plugin should solve (Q1) and who the users are (Q2). Your answers shape the follow-up questions in the next round.

```
Q1 - There are too many layers and we want to give easy access to commonly used layers
Q2 - Mostly non-GIS users
```

![](images/agentic_coding_geospatial/grillme2.png)

3. Claude Code will continue with more rounds of questions, covering topics such as the database setup, authentication, the user interface and how the plugin will be released. Review each round and reply with your choices. In this instance we accepted all recommendations, entering the prompt below after each round.

{{< callout "info" >}}
In practice, you must deliberate on each choice carefully, do additional research and discuss the requirements with each stakeholder. This is the most important part of your job in working with AI Agents.
{{< /callout >}}

```
yes to all recommendations.
```

![](images/agentic_coding_geospatial/grillme3.png)

4. Once all questions are answered, Claude Code will summarize the full design and ask you to confirm it. Review the summary and reply to confirm, or tell it what to change.

```
yes, looks right.
```

![](images/agentic_coding_geospatial/grillme4.png)

5. Claude Code will propose an order in which to build the plugin. In this instance it also saved the design decisions to its project memory. Let's save the design as a file so we can review it and use it in later sessions. Enter the following prompt.

```
Save the design as a plan in the current directory.
```

![](images/agentic_coding_geospatial/grillme5.png)

6. The design will be saved as a Markdown file in the current directory. In this instance it was saved as `PLAN.md`. You can now ask Claude Code to start building the plugin using this plan.

![](images/agentic_coding_geospatial/grillme6.png)

## 4.4 Creating a Skill (Cloud-Optimized GeoTIFFs)

The real power of skills lies in automating custom workflows. We will learn how to create a new skill for your custom workflow and use it. We will create a new skill named `create-cog` for converting raster data into a Cloud Optimized GeoTIFF (COG) format.

1. Enter the following prompt. `Create a new skill from the following text:` and paste the content below.

{{< code-file "agentic_coding_geospatial/create-cog-skill.md" text >}}

![](images/agentic_coding_geospatial/createskill1.png)

2. If prompted, install the skill as a project-level skill. This will be installed in the `.claude` directory in the current folder.

![](images/agentic_coding_geospatial/createskill2.png)

3. Run the following command to reload the skills so the new skill is available.

```
/reload-skills
```

![](images/agentic_coding_geospatial/createskill3.png)

4. Let's test the skill. You have a regular GeoTIFF file in your data package. Let's ask Claude Code to convert it. Enter the prompt below.

```
Convert the file data/chirps/chirps-v3.0.2025.tif to a Cloud Optimized GeoTIFF
```

![](images/agentic_coding_geospatial/createskill4.png)

5. The skill will be invoked and a new file will be generated as per the instructions in the skill.

![](images/agentic_coding_geospatial/createskill5.png)

6. Let's test the skill with a remote file. Enter the following prompt.

```
Convert the file https://data.chc.ucsb.edu/products/CHIRPS/v3.0/annual/global/tifs/chirps-v3.0.2024.tif to a COG
```

![](images/agentic_coding_geospatial/createskill6.png)

7. As specified in the skill, Claude Code will use the `/vsicurl` virtual file system to access the file instead of downloading it.

![](images/agentic_coding_geospatial/createskill7.png)

8. Skills can also be invoked using commands. Let's test the skill to ensure it follows the validation instructions. Enter the following prompt.

```
/create-cog Convert this file https://storage.googleapis.com/spatialthoughts-public-data/ntl/viirs/viirs_ntl_2021_global.tif
```

![](images/agentic_coding_geospatial/createskill8.png)

9. As our input is already a COG, the skill will correctly stop and not convert the file.

![](images/agentic_coding_geospatial/createskill9.png)


## Useful Skills

* [Anthropic Official Skills](https://github.com/anthropics/skills/tree/main): Official skills repository by Anthropic. `skill-creator`, `pdf`, `xlsx` are useful skills for Data Science work.
* [Karpathy-Inspired Claude Code Guidelines](https://github.com/multica-ai/andrej-karpathy-skills): Improve Claude Code behavior, derived from Andrej Karpathy's observations on LLM coding pitfalls.
* [Skills Leaderboard](https://www.skills.sh/): Discover, install and manage skills using the `skills` CLI.
* [Geospatial Skills for Agents](https://isaac.earth/geospatial-skills/#catalog): A catalog of installable geospatial tools and capabilities designed for coding agents, covering raster/vector processing, satellite data, and interactive visualization.
* [SpatialThoughts AI Skills](https://github.com/spatialthoughts/spatialthoughts-ai-skills/): Repository containing skills accompanied with Spatial Thoughts Courses. 
* [GeoSQL](https://github.com/dekart-xyz/geosql): Skill for data scientists and analysts working with geospatial data on PostGIS, BigQuery, Snowflake, and Wherobots.


# 5. Using MCP Servers

{{< intro-media image="/images/agentic_coding_geospatial/mcp.png" alt="View Presentation" link="https://docs.google.com/presentation/d/1uaxad3a4VE9AqHTUwyfiSqUIEch9kJeAzN6n27FlFj4/edit?usp=sharing" >}}
The [Model Context Protocol (MCP)](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) is an open standard for connecting external tools to AI Agents. MCP Servers allow your Agent to carry out tasks on different applications. In this section, we will learn how MCP servers work and how to configure your agents to use them.
{{< /intro-media >}}

## 5.1 Using the NASA Earthdata MCP Server

The [NASA Earthdata MCP Server](https://github.com/nasa/earthdata-mcp) allows your agent to search NASA's Common Metadata Repository (CMR) for datasets (collections), individual files (granules), variables and services. NASA hosts this server, so there is nothing to install on your computer. We will ask Claude Code to set it up for us and then use it to find relevant datasets for a region of interest.

1. Start Claude Code and enter the following prompt. Claude Code will read the instructions from the repository and work out how to configure the server.

```
Setup the NASA EarthData MCP Server from https://github.com/nasa/earthdata-mcp
```

![](images/agentic_coding_geospatial/earthdata1.png)

2. Claude Code will add the server using the `claude mcp add` command and confirm that it is set up and connected. In this instance it added the server only for the current project folder. It also explained that searching for datasets needs no login, while downloading data files needs a free [Earthdata Login](https://urs.earthdata.nasa.gov/) account. 

{{< callout "info" >}}
Note: Servers can be added at different scopes. A *local* server is available only in the current project, while a *user* server is available in all your projects. You can learn more about scopes in the [Claude Code Documentation](https://code.claude.com/docs/en/mcp#mcp-installation-scopes).
{{< /callout >}}

![](images/agentic_coding_geospatial/earthdata2.png)

3. The new tools are not available in the current session, so we need to restart Claude Code. Exit Claude Code and start it again by entering `claude` in the terminal.

```
claude
```

![](images/agentic_coding_geospatial/earthdata3.png)

4. Run the `/mcp` command. Verify that `earthdata` is listed under *Local MCPs* with a green check mark. Press *Esc* to exit.

```
/mcp
```

![](images/agentic_coding_geospatial/earthdata4.png)

5. Let's use the MCP server to find datasets for a specific application. Enter the following prompt. Claude Code will call the tools provided by the MCP server to search for relevant collections and check whether data files actually exist over the region.

```
What water quality datasets are available for Bangalore, India?
```

![](images/agentic_coding_geospatial/earthdata5.png)

6. Claude Code will summarize the datasets it found along with the reasoning for its choices. In this instance it found no ready-made water quality product for Bangalore and recommended the 30 m [Harmonized Landsat Sentinel-2 (HLS)](https://www.earthdata.nasa.gov/data/projects/hls) surface reflectance datasets (`HLSL30` and `HLSS30`) for calculating water quality indices, and the [OPERA DSWx-HLS](https://www.earthdata.nasa.gov/data/projects/opera) water extent dataset for masking the lakes. Scroll down to review the other options. MCP servers like this let the agent query live catalogs, so its recommendations are based on the data that is actually available rather than on what the model remembers.

![](images/agentic_coding_geospatial/earthdata6.png)

The Earthdata MCP server is great for starting your research into available datasets for your region of interest and time period. If you find a dataset you want to download and use, you can ask Claude Code to build you a Python notebook. The MCP server is used only to find the data. The notebook uses the [earthaccess](https://earthaccess.readthedocs.io/en/latest/) Python package to repeat the same search in code, log in to Earthdata and download the files, so it can be run again without an agent. For example, we used the following prompts to find the latest [NASA Black Marble](https://blackmarble.gsfc.nasa.gov/) nighttime lights image over Bangalore and build a notebook to download and process it.

```
What is the latest NASA Blackmarble image available over Bangalore, India?
```

```
Write the notebook to fetch, process and download the latest tile.
```

If you want to use the sample notebook generated from these prompts, click the button below. You will need a free [Earthdata Login](https://urs.earthdata.nasa.gov/) account to download the data.

{{< notebook-links "spatialthoughts/courses/blob/master/code/agentic_coding_geospatial/download_blackmarble_earthdata.ipynb" >}}

## 5.2 Using the QGIS MCP Server

The QGIS MCP server allows you to connect Claude Code to QGIS and provides tools to add layers, edit features, call processing algorithms and more. Configuring the MCP server is a two-step process:

* Install the [QGIS MCP](https://plugins.qgis.org/plugins/qgis_mcp_plugin/) plugin in QGIS. 
* Configure Claude Code with the QGIS MCP server.

We will go through each step and learn how to set up the server and use it from Claude Code.

1. Open QGIS. Go to **Plugins &rarr; Manage and Install Plugins...**.

![](images/agentic_coding_geospatial/qgismcp1.png)

2. In the *Plugin Manager*, select the *All* tab, search and locate the **QGIS MCP** plugin. Click on the *Install Plugin* button to install it.

![](images/agentic_coding_geospatial/qgismcp2.png)

3. Once installed, you may get a configuration pop-up. No need to change any settings here. Click *Close*.

![](images/agentic_coding_geospatial/qgismcp3.png)
{width="50%"}

4. Start the MCP server from **Plugins &rarr; QGIS MCP &rarr; Run MCP**.

![](images/agentic_coding_geospatial/qgismcp4.png)

5. You can also start the server from the *Plugin Toolbar* menu. Once started, the plugin button will turn green to indicate that the server is running.

![](images/agentic_coding_geospatial/qgismcp5.png)

6. *(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Activate the course environment and run the following command to add the QGIS MCP server to Claude Code configuration.

{{< callout "info" >}}
Note: The `-s user` option adds the QGIS MCP server at the *user* scope, so it is available in all your projects.
{{< /callout >}}

```bash
conda activate claude_code_workshop
claude mcp add -s user qgis -- uvx --from https://github.com/nkarasiak/qgis-mcp/archive/refs/heads/main.zip qgis-mcp-server
```

![](images/agentic_coding_geospatial/qgismcp6.png)

7. Start Claude Code. Run the following command for managing MCP servers.

```
/mcp
```

![](images/agentic_coding_geospatial/qgismcp7.png)

8. Verify that `qgis` is connected. Press *Esc* to exit.

![](images/agentic_coding_geospatial/qgismcp8.png)

9. Enter the following prompt to test the connection to the QGIS MCP server. If the connection is working fine, you will get a success return message.

```
ping qgis
```

![](images/agentic_coding_geospatial/qgismcp9.png)

10. Let's use the MCP server. Enter the following prompt.

```
Load the raster data/chirps/chirps-v3.0.2025.tif in QGIS
```

![](images/agentic_coding_geospatial/qgismcp10.png)

11. Claude Code will use the tools provided by the MCP server to load the data layer in QGIS.

![](images/agentic_coding_geospatial/qgismcp11.png)

## 5.3 Setting up Project Instructions

Before we start asking our agent to perform tasks in QGIS, let's update our `CLAUDE.md` file with QGIS best practices and preferences.

1. Invoke the `/memory` command to update the project `CLAUDE.md`.

```
/memory
```

![](images/agentic_coding_geospatial/qgisinstructions1.png)

2. Select **Project instructions** and press *Enter*.

![](images/agentic_coding_geospatial/qgisinstructions2.png)

3. Your default editor (Visual Studio Code) will now open with the project's `CLAUDE.md` file. Paste the following content after the first section. Save and close the file.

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
```

![](images/agentic_coding_geospatial/qgisinstructions3.png)


## 5.4 Spatial Analysis with QGIS MCP Server (QGIS Multicriteria Overlay)

We will now use the QGIS MCP server to carry out a multicriteria overlay analysis. Our goal is to find suitable locations for new bicycle parking facilities based on several spatial criteria. We have a QGIS project with layers of bicycle theft hotspots, cycling routes, existing cycle parking and the borough boundary. We will ask Claude Code to design the workflow and run it in QGIS via the MCP Server.

1. Make sure QGIS is open and the MCP server is running. Enter the following prompt to load the project. Claude Code will open the `Bicycle_Theft_Multicriteria` project stored in the `multicriteria.gpkg` GeoPackage and summarize the layers it contains. 

```
Load the Bicycle_Theft_Multicriteria project from data/multicriteria_overlay/
in QGIS
```

![](images/agentic_coding_geospatial/multicriteria1.png)

2. Switch to *Plan mode* (*Shift+Tab*) and enter the following prompt. We will ask Claude Code to suggest a workflow based on the layers we have, and will refine it to ensure it matches our expectation.

```
I want to do a multicriteria overlay analysis to find locations for new
bicycle parking facilities. Suggest the workflow to do this in QGIS with my
existing data layers.
```

![](images/agentic_coding_geospatial/multicriteria2.png)

3. Claude Code will propose a workflow. Once the plan is updated, press *Ctrl+G* to open it in Visual Studio Code and review it. 

![](images/agentic_coding_geospatial/multicriteria3.png)

4. If you want to update the plan, close the file, and select **Tell Claude what to change** and enter what you want to change. For example, our initial plan excluded loading any intermediate layers and had questions about building a model. We can address these by entering the following prompt. Claude Code will update the plan. Press *Ctrl+G* to open it in Visual Studio Code and review it. When you are happy with the plan, save the file and close it.

```
Load all intermediate layers (turned off by default) so I can verify
the results. Also build a processing model with configurable distances.
```

![](images/agentic_coding_geospatial/multicriteria4.png)

5. Back in Claude Code, select **Yes, and use auto mode** to proceed.

![](images/agentic_coding_geospatial/multicriteria5.png)

6. Claude Code will run the analysis step by step using the MCP server, then run the new model with the same default distances and confirm both produce identical results. It will report the candidate zones ranked by the number of bicycle thefts inside each zone. In QGIS, you will see a `Results` group with the `candidate_zones` and `candidate_sites` layers. 

![](images/agentic_coding_geospatial/multicriteria6.png)

7. Expand the `Intermediate` group and turn on the layers one at a time to verify the analysis. For example, turning on `01_routes_buffer`, `02_hotspots_buffer` and `03_parking_buffer` shows the areas near cycling routes, near theft hotspots and around existing parking. Checking the intermediate outputs visually is an important step in verifying the work done by an agent.

![](images/agentic_coding_geospatial/multicriteria7.png)

8. Turn off the `Intermediate` group and turn on the `candidate_sites` layer. Each point is a suggested site for new bicycle parking, located inside one of the candidate zones.

![](images/agentic_coding_geospatial/multicriteria8.png)

9. Once we have verified the results, we no longer need the intermediate layers. Read the *Things to know* section of the summary, which notes small differences between the plan and the model, such as the output names. Enter the following prompt to clean up the project.

```
Remove the intermediate layers from the QGIS project.
```

![](images/agentic_coding_geospatial/multicriteria9.png)

10. The model created by Claude Code is a regular QGIS processing model that anyone can run without an agent. In the *Browser* panel, expand the `multicriteria_overlay` folder and double-click the `Bicycle Parking Site Selection` model to open it. The *Parameters* tab shows all the inputs we can configure. Let's see what happens if we change one of them. Set *Buffer around theft hotspots (m)* to **0**, *Min distance from existing parking* to **50** and *Max distance from cycling route* to **50**. Click *Run*.

![](images/agentic_coding_geospatial/multicriteria10.png)

11. A new set of `candidate_sites` and `candidate_zones` layers will be added to the project. Compare the new sites with the original ones. Changing the parameters resulted in a very different output. The results of a multicriteria overlay depend on the distance thresholds we pick, and these thresholds are often a judgement call. In the next section, we will test how sensitive our results are to these choices.

![](images/agentic_coding_geospatial/multicriteria11.png)

## 5.5 Sensitivity Analysis with QGIS Models

A sensitivity analysis tests how the results change when the input parameters change. Sites that are selected across a wide range of buffer values are reliable choices, while sites that appear only for certain values depend on our assumptions. Since we have a processing model with configurable distances, we can ask Claude Code to run it many times with different values and summarize the results.

1. Enter the following prompt.

```
I want to do sensitivity analysis to test for the effects of different buffer
values. Use the QGIS model to run different variables of the analysis to
reliably detect candidate sites.
```

![](images/agentic_coding_geospatial/sensitivity1.png)

2. Claude Code will describe its design before running the model. In this instance it decided to run the model 27 times, covering every combination of 3 values each for `route_distance`, `hotspot_buffer` and `parking_distance`, while keeping `min_area` fixed at 500 m2. It then counted how often each location falls in a candidate zone, using a 25 m point grid over Westminster. This gives the share of runs in which each location is selected.

![](images/agentic_coding_geospatial/sensitivity2.png)

3. Once the runs are complete, Claude Code will report how often each of the original candidate sites was selected. Sites 4 and 2 were selected in all 27 runs and are marked as *Robust*. The other sites appear only for certain combinations of buffer values. Scroll down to read how each buffer affects the results.

![](images/agentic_coding_geospatial/sensitivity3.png)

4. In QGIS, you will see a `Sensitivity results` group. The `site_stability` layer shows each candidate site styled by the percentage of runs in which it was selected. Turn on only the **82.4 - 100** category to see the 2 sites that are selected regardless of the buffer values. These are the most reliable locations for new bicycle parking. The group also contains a `robustness_grid` layer with the selection frequency for each grid point, a `robust_zones_75pct` layer with areas selected in at least 75% of the runs, and a `run_summary` table with the results of each run.

![](images/agentic_coding_geospatial/sensitivity4.png)

## Useful MCP Servers

* [Geospatial MCP Servers](https://github.com/sparkgeo/geo-mcp-servers): A curated, tracked list of Model Context Protocol (MCP) servers for geospatial, GIS, mapping, and earth-observation work.

# 6. GeoAI

{{< intro-media image="/images/agentic_coding_geospatial/geoai.png" alt="View Presentation" link="https://docs.google.com/presentation/d/15vWZLJmcAAc_66IkVfVuh31NmpzwxhV7s33coDDM-B4/edit?usp=sharing" >}}
We will now build a notebook that uses a pre-trained model to detect buildings from aerial imagery, running on Google Colab so we can take advantage of its free GPU access. We will select an image from OpenAerialMap and use a pre-trained model to extract building polygons from it.
{{< /intro-media >}}

## 6.1 Configuring the Colab MCP Server

We will set up and configure a connection to the [Google Colab MCP](https://github.com/googlecolab/colab-mcp) server which will allow Claude Code to create, modify and run Google Colab notebooks.

1. Start Claude Code in the Terminal. *(Windows users)*: Search for Anaconda Powershell Prompt and launch it. *(Mac/Linux users)*: Launch a Terminal window. Use the `cd` command to change the current working directory to the project directory.

```bash
claude
```

![](images/agentic_coding_geospatial/mcp1.png)

2. Enter the prompt below to set up the MCP server. In the world of agentic coding, you can point your agent to install instructions like these and it will configure itself instead of you doing this yourself.

```
Set up an MCP server according to the instructions at
  https://github.com/googlecolab/colab-mcp
```

![](images/agentic_coding_geospatial/mcp2.png)

3. You can select the course conda environment when prompted to select an environment for installing dependencies.

![](images/agentic_coding_geospatial/mcp3.png)

4. Claude Code will install the dependency and update the local configuration file `.claude.json` with the required information. Restart Claude Code for the changes to take effect. You can exit the session using *Ctrl+C* and start it again by typing `claude`.

![](images/agentic_coding_geospatial/mcp4.png)

5. Once the session is restarted, enter the following command.

```
/mcp
```

![](images/agentic_coding_geospatial/mcp5.png)

6. If everything went fine, you should see the `colab-mcp` server connected.

![](images/agentic_coding_geospatial/mcp6.png)


## 6.2 Building Notebooks in the Cloud

Now that we have configured the MCP server, we can prompt Claude Code to create cloud-hosted notebooks using Google Colab.

1. Enter the following prompt.

```
Create a new colab notebook
```

![](images/agentic_coding_geospatial/colabnotebook1.png)

2. Claude Code will use the `colab-mcp` server to open a connection. Approve the execution requests.

![](images/agentic_coding_geospatial/colabnotebook2.png)

3. A new tab will open in Google Chrome and you will be prompted to connect to the Colab MCP server. Click *Connect*. Ensure that you are signed-in to your Google account.

![](images/agentic_coding_geospatial/colabnotebook3.png)

4. If this round-trip command was successful, a new notebook will be created. If you get errors, see the steps outlined in [Debugging Colab MCP Connection](#debugging-colab-mcp-connection).

![](images/agentic_coding_geospatial/colabnotebook4.png)

5. Next, let's add some code and execute it. Enter the following prompt.

```
Add a cell to print "hello world" and run it
```

![](images/agentic_coding_geospatial/colabnotebook5.png)

6. The MCP server will add the cell and run the notebook in a cloud-hosted machine.

![](images/agentic_coding_geospatial/colabnotebook6.png)

### Debugging Colab MCP Connection

Colab MCP server can be a bit flaky and you may see errors when establishing the connection. Here are a few things you can try.

1. Type `/mcp` and check whether the `colab-mcp` server is connected. If it is disconnected, select it and press *Enter* to reconnect.

![](images/agentic_coding_geospatial/colab_debug1.png)

2. If you have a Google Colab tab open but the Claude Code is not able to connect to it, you can go to **Tools &rarr; Command palette**.

![](images/agentic_coding_geospatial/colab_debug2.png)

3. Search for **mcp** and select *Connect to a local Colab MCP server* to connect that notebook to the MCP server.

![](images/agentic_coding_geospatial/colab_debug3.png)

## 6.3 Connecting to a GPU

Deep learning models run much faster on a GPU. Google Colab provides free access to GPUs, but notebooks run on a CPU by default. We will now learn how to switch the Colab runtime to a GPU.

1. Open your Google Colab notebook. Click the dropdown for *Additional connection options* next to the *RAM* / *Disk* indicator and select *Change runtime type*.

![](images/agentic_coding_geospatial/gpu1.png)

2. In the *Change runtime type* dialog, keep the *Runtime type* as **Python 3** and select **T4 GPU** under *Hardware accelerator*. The T4 GPU is available on the free tier. Click *Save*. You can learn more about the available hardware in the [Google Colab FAQ](https://research.google.com/colaboratory/faq.html#gpu-availability).

![](images/agentic_coding_geospatial/gpu2.png)

3. You will see a *Disconnect and delete runtime* confirmation dialog warning that changing runtime attributes may terminate your current session. Click *OK*.

![](images/agentic_coding_geospatial/gpu3.png)

4. Colab will connect to a new runtime. Hover over the *RAM* / *Disk* indicator to confirm that you are connected to a *Python 3 Google Compute Engine backend (GPU)*. The status bar at the bottom will also show **T4 (Python 3)**.

![](images/agentic_coding_geospatial/gpu4.png)

## 6.4 Using Deep Learning Models (Building Detection)

With the Colab MCP server and a GPU-backend connected, we can now ask Claude Code to build a complete deep learning workflow. We will use a pre-trained building footprint extraction model from the GeoAI package, run it on a free GPU in Colab and verify the detected buildings against the source imagery.

1. Enter the following prompt to build the notebook.

```
I have connected to a T4 GPU backend in my Colab Notebook.

Delete any existing cell and add new cells to build a workflow to use a pre-trained model for building footprint extraction from GeoAI and run it on the provided image. 

Structure the notebook following this example https://opengeoai.org/examples/building_footprints_africa/

The provided image can be large. So use the GeoAI package to split the input image into tiles 

Reproject the tiles to a suitable local UTM crs.

The model is trained on images around 50cm-1m resolution images. Check the resolution of the provided image and if it is higher resolution (i.e. 5cm, 10cm) - resample the tiles to 50cm resolution before running the inference. 

Save the results as a GeoJSON file in EPSG:4326 CRS.

The default map visualization uses OpenStreetMap tiles for the basemap. Switch the basemap to ESRI World Imagery basemap from xyzservices.

Use this image from OpenAerialMap to test the notebook https://oin-hotosm-temp.s3.us-east-1.amazonaws.com/69493c8084a859b011c94266/0/69493c8084a859b011c94267.tif

Run the notebook and verify the workflow.
```

![](images/agentic_coding_geospatial/building1.png)

2. Claude Code will now build the workflow and run the cells in the Colab notebook. The test image covers a fairly large area and takes between 5-10 minutes to complete the building extraction.


![](images/agentic_coding_geospatial/building2.png)

3. View the notebook and you will get the detected building footprints as a polygon layer. Let's download and view the results. Click on the *Files* tab from the left-hand panel in Colab.

![](images/agentic_coding_geospatial/building3.png)

4. Browse to the directory where the output is saved and locate the `building_footprint.geojson` file.

![](images/agentic_coding_geospatial/building4.png)

5. Click on the *:* button next to it and select *Download*.

![](images/agentic_coding_geospatial/building5.png)

6. We can open the source imagery and the detections in GeoLibre Web for detailed QA. Visit [https://web.geolibre.app/](https://web.geolibre.app/) and select **Add Data &rarr; Raster Layer**.

![](images/agentic_coding_geospatial/building6.png)

7. Paste the URL of the image that we used for the notebook and click *Load*

```
https://oin-hotosm-temp.s3.us-east-1.amazonaws.com/69493c8084a859b011c94266/0/69493c8084a859b011c94267.tif
```

![](images/agentic_coding_geospatial/building7.png)

8. Next, go to **Add Data &rarr; Vector Layer**. Click on the *Drop file or click to browse* panel. Browse to the downloaded GeoJSON file and select it and click *Load*.

![](images/agentic_coding_geospatial/building8.png)

9. Check how well the model performed in detecting and extracting the buildings.

![](images/agentic_coding_geospatial/building9.png)

10. Save the completed notebook by going to **File &rarr; Save a copy in Drive**.

![](images/agentic_coding_geospatial/building10.png)

If you want to use a sample notebook generated in this step, click the button below.

{{< notebook-links "spatialthoughts/courses/blob/master/code/agentic_coding_geospatial/building_detection.ipynb" >}}


## 6.5 Using OpenAerialMap Imagery

Our notebook works with any aerial image that is available as a GeoTIFF URL. We will now find a new image from [OpenAerialMap](https://imagery.hotosm.org/), an open catalog of satellite and drone imagery, and run the building detection workflow on it.

1. Visit [OpenAerialMap](https://imagery.hotosm.org/) and click *Browse imagery*.

![](images/agentic_coding_geospatial/oam1.png)

2. Click the *Any Resolution* dropdown and select **< 0.5 m**. Our notebook resamples high-resolution imagery to 50cm before running the model, so drone imagery works well. The grid squares on the map show how many images are available in each area.

![](images/agentic_coding_geospatial/oam2.png)

3. Zoom in to a region of interest until individual image footprints appear. Make sure the image contains a few buildings. Click on a footprint to select it.

![](images/agentic_coding_geospatial/oam3.png)

4. The details of the selected image will be shown in the left-hand panel. Scroll down and click *Open in STAC Browser &rarr;*.

![](images/agentic_coding_geospatial/oam4.png)

5. The STAC Browser shows the metadata and assets for the image. Under *Assets*, in the *HTTPS* tab, click *Copy URL* next to *Cloud-Optimized GeoTIFF image*.

![](images/agentic_coding_geospatial/oam5.png)

6. Back in Claude Code, enter the following prompt, pasting the copied URL at the end. Claude Code will update the notebook with the new image URL and run it.

```
Run the notebook on this image <paste URL here>
```

![](images/agentic_coding_geospatial/oam6.png)

# Data Credits

- London Crime Statistics: ASB Incidents, Crime and Outcome - UK Home Office. Retrieved 2026-07-01. [https://data.police.uk/about/](https://data.police.uk/about/)
- Addresses and Store Locations: District of Columbia Open Data Catalog. Accessed: July 2026 [https://opendata.dc.gov/](https://opendata.dc.gov/)
- Bicycle Parking: Cycling Infrastructure data: Public Tfl data. Contains OS data © Crown copyright and database rights 2016 and Geomni UK Map data © and database rights [2019]
- Cycling Thefts: London Individual crime and anti-social behavior (ASB) incidents, including street-level location information and subsequent police and court outcomes associated with the crime. Published by Single Online Home National Digital Team under Open Government Licence v3.0. Downloaded from https://data.police.uk/
- Westminster Boundary: Statistical GIS Boundary Files for London. Contains National Statistics data © Crown copyright and database right [2015], Contains Ordnance Survey data © Crown copyright and database right [2015]
- Aerial imagery captured by WELL Labs on 31 August 2025, retrieved via OpenAerialMap. [https://imagery.hotosm.org/](https://imagery.hotosm.org/)

# References

* Chainey, S., Tompson, L., & Uhlig, S. (2008). The utility of hotspot mapping for predicting spatial patterns of crime. *Security Journal*, 21(1-2), 4-28. [https://doi.org/10.1057/palgrave.sj.8350066](https://doi.org/10.1057/palgrave.sj.8350066)
* Coupey, J., Nicod, J.-M., & Varnier, C. (2024). VROOM v1.14: Vehicle Routing Open-source Optimization Machine. Verso, Besançon, France. [http://vroom-project.org/](http://vroom-project.org/)
* Eck, J. E., Chainey, S., Cameron, J. G., Leitner, M., & Wilson, R. E. (2005). Mapping Crime: Understanding Hot Spots. National Institute of Justice Special Report, NCJ 209393. Washington, DC: U.S. Department of Justice. [https://www.ojp.gov/pdffiles1/nij/209393.pdf](https://www.ojp.gov/pdffiles1/nij/209393.pdf)
* HeiGIT. openrouteservice: Open source route planner API. Heidelberg Institute for Geoinformation Technology. [https://openrouteservice.org/](https://openrouteservice.org/)
* Open Geospatial Consortium (2023). OGC Cloud Optimized GeoTIFF Standard, Version 1.0 (OGC 21-026). J. Maso (Ed.). [https://docs.ogc.org/is/21-026/21-026.html](https://docs.ogc.org/is/21-026/21-026.html)
* Wu, Q. (2026). GeoAI: A Python package for integrating artificial intelligence with geospatial data analysis and visualization. *Journal of Open Source Software*, 11(118), 9605. [https://doi.org/10.21105/joss.09605](https://doi.org/10.21105/joss.09605)

# License

{{< intro-media image="/images/spatial_thoughts_logo.png" alt="Spatial Thoughts" width="250" >}}
This course material is licensed under a [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). You are free to re-use and adapt the material but are required to give appropriate credit to the original author as below:

*Agentic Coding for Geospatial* course by Ujaval Gandhi [www.spatialthoughts.com](https://spatialthoughts.com)

&copy; 2026 Spatial Thoughts [www.spatialthoughts.com](https://spatialthoughts.com)
{{< /intro-media >}}

