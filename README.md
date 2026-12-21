# Spatial Thoughts OpenCourseWare

This repository powers the content at [courses.spatialthoughts.com](https://courses.spatialthoughts.com/)

The site is built with [Hugo](https://gohugo.io/). Every push to `master` builds it and publishes it to GitHub Pages.

## Updating the content

| Folder | Contents |
| ------ | -------- |
| `content/` | One Markdown page per course or guide |
| `code/` | Notebooks, scripts and data for each course |
| `images/` | Images for each course |

1. [Install Hugo](https://gohugo.io/installation/) (extended edition, version 0.155 or later).
2. Run `hugo server` and open [http://localhost:1313](http://localhost:1313).
3. Edit the page in `content/`, or the notebook or script in `code/`. The preview updates when you save.
4. Commit and push to `master`. The site is updated in about two minutes.

Pages read notebooks and scripts straight from `code/`. Hugo shows the outputs saved in a notebook, but does not run it.

The `docs/` folder holds the previous version of the site and is no longer updated.

### Adding images, code and videos

| Type | Markdown |
| ---- | -------- |
| Image | `![](images/gdal/name.png "Optional caption")` |
| Image width (75% by default) | `{width="50%"}` on the line after the image |
| Notebook | `{{% notebook "python_foundation/01_variables.ipynb" %}}` |
| Buttons to open a notebook | `{{< notebook-links "spatialthoughts/courses/blob/master/code/python_foundation/01_variables.ipynb" >}}` |
| Script | `{{< code-file "pyqgis/car.py" python >}}` |
| Video | `{{< video "https://www.youtube.com/watch?v=..." >}}` |
| Text with a video beside it | `{{< intro-media video="https://www.youtube.com/watch?v=..." >}}text{{< /intro-media >}}` |
| Note or tip | `{{< callout "info" >}}Note: ...{{< /callout >}}` |
| Warning | `{{< callout "warning" >}}Warning: ...{{< /callout >}}` |
| License section | `{{< license title="Mastering GDAL Tools" year="2020" >}}` |

### Package scripts

Some courses have a `<course>-package.sh` script. The scripts are not needed to build the site. Depending on the course, a script does one or more of the following:

- Copies the latest code into `code/` from the course's own repository.
- Copies the updated code to another repository. Commit and push the changes there.
- Creates the data package for the course.
- Downloads the presentations as PDF and uploads them to the GitHub release.

The scripts expect the other repositories to be cloned in the `~/projects` directory. Read the script before running it, as some of them upload files to GitHub.

### Formatting Guide

We prefer the following style while writing the tutorials.

| Type                                        | Markdown        |
| ------------------------------------------- | --------------- |
| Title                                       |``` # ```|
| Heading 1                                   | ```##``` |
| Heading 2                                   | ```###``` |
| Window titles, Tabs, Dialogs and buttons    | ```*label*``` |
| Menu items                                  | ``` ** menu &rarr; submenu1 &rarr; submenu2 ** ``` |
| Processing algorithms                       | ``` ** Processing Toolbox &rarr; Vector Overlay &rarr; Clip** ``` |
| Layer and file names                        | ``` ``layer_name`` ``` |
| Text input or values selected by the user   | ``` **value** ```|
| Keyboard shortcuts                          | ``` *Enter* ```| 
| Hyper Link's                                | ``` [Spatial Thoughts](https://spatialthoughts.com) ```|
