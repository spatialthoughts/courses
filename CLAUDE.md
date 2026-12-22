# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

Source for the Spatial Thoughts OpenCourseWare site (courses.spatialthoughts.com): a Hugo website, built and deployed to GitHub Pages by `.github/workflows/deploy.yml` on every push to `master`.

- `content/*.md`: one page per course/install guide. `content/gdal-tools.md` is published at `/gdal-tools.html`.
- `code/<course_name>/`: notebooks, scripts and data for each course. Pages read them at build time.
- `images/<course>/`: tutorial images.
- `layouts/`, `assets/`, `hugo.toml`: templates, styles and settings of this site.
- `themes/spatialthoughts/`: the theme shared with spatialthoughts.com, a git submodule of the public repo github.com/spatialthoughts/spatialthoughts-hugo-theme. Do not edit it here: put changes for this site in `layouts/` and `assets/`, and shared design changes in the theme repo, then move the submodule pointer with `git submodule update --remote themes/spatialthoughts`. After cloning, run `git submodule update --init`.

## Do not edit

- `docs/`: the old R Markdown site, kept only to be able to switch back. Nothing builds it and it is no longer published.
- `public/`, `resources/`: Hugo build output (gitignored).

## Build

- Preview: `hugo server`. Saved changes to pages and notebooks show up at once. Search only works on the published site.
- Check before pushing: `HUGO_ENVIRONMENT=production hugo`. A wrong notebook or script path stops the build.
- Pushing to `master` publishes the site.
- Do not watch the deployment after pushing (no waiting for the GitHub Actions run or checking the live site), unless asked.
- `<course>-package.sh` scripts are not part of the build. They copy code from or into sibling repos under `~/projects`, zip into `~/Downloads`, and upload to GitHub releases (some only with `--update-release`). Always ask before running one.
- Lint Python/notebooks: `conda run -n ruff ruff check code/<course>`. PyQGIS course folders (`pyqgis`, `qgis_actions`, `qgis_plugin_workshop`, `advanced_qgis`) are excluded in `ruff.toml` (they rely on QGIS console globals like `iface`).
- `python-remote-sensing-package.sh` requires zsh (array indexing); other scripts are bash.

## Notebooks

- Numeric-prefix names (`01_xarray_basics.ipynb`); each module has `assignmentN.ipynb`.
- Keep the standard Setup cell pattern: detect Colab via `COLAB_RELEASE_TAG`, `%%capture` + `!pip install` only on Colab, `data_folder = 'data'`, `output_folder = 'output'` (both gitignored).
- The site shows the outputs saved in the notebook. It does not run it.
- Outputs: keep useful image outputs and clear the rest. Don't blanket-clear or blanket-keep outputs.
- Each course has its own conda env; ask which one to use. The root `environment.yml` is stale.

## Page syntax

- Front matter: `title`, `description`, `comments: true`, and `tocDepth: 2` to shorten the table of contents.
- Screenshot: `![](images/course/name.png "Optional caption")` on its own line, 75% wide. For another width, put `{width="50%"}` on the next line. Image names are case-sensitive on the published site.
- Notebook: `{{% notebook "python_foundation/01_variables.ipynb" %}}` (percent signs, so its headings reach the table of contents). Script: `{{< code-file "pyqgis/car.py" python >}}`. Paths are relative to `code/`.
- Colab and GitHub buttons: `{{< notebook-links "spatialthoughts/courses/blob/master/code/<course>/<name>.ipynb" >}}`. Add `"inline"` for only the Colab button inside a sentence.
- Video: `{{< video "https://www.youtube.com/watch?v=..." >}}`.
- Introduction and module openings: `{{< intro-media video="..." >}}text{{< /intro-media >}}`, or `image="/images/..."`. Prefer the video. List presentations under "Get the Presentations", not in the introductions.
- License section, last on every course page: `# License`, then `{{< license title="Course Name" year="2026" >}}`. The wording is in `layouts/_shortcodes/license.html`. The copyright holder is Ujaval Gandhi, not Spatial Thoughts.
- Link anchors drop the number: "1.2 Batch Processing" is `#batch-processing`. Renaming a heading breaks links to it, so search `content/`, `code/` for the old anchor.

## Writing style (course pages)

- Formatting (see the style guide in `README.md`):
  - UI labels (windows, tabs, dialogs, buttons) and keyboard keys: `*label*`
  - Menus and Processing algorithms: `**Menu &rarr; Submenu**` (use `&rarr;`)
  - Values the learner enters or selects: `**value**`
  - Layer and file names: backticks
  - External links: `[text](url)`. They open in a new tab automatically. Do not add `{target="_blank"}`, it would show up as text.
  - Callouts: `{{< callout "info" >}}` for notes and tips, `{{< callout "warning" >}}` for warnings, closed with `{{< /callout >}}`. Start the text with `Note:`, `Tip:` or `Warning:`. In notebooks use `> Note:`, which gets the same look on the site. For a real quotation, put `{.quote}` on the line after the `>` text.
- Voice: simple, action-oriented, learner-centric ("We will now learn...", "Next, open this notebook.").
- Hands-on steps are a numbered list. Each step = the action, what the learner will see, and a short explanation of why. Document warnings and confirmation dialogs and what to click.
- GUI walkthroughs (QGIS, install guides, web consoles): one screenshot after every step. The text must precisely reproduce what the screenshot shows (every field, option and button set).
- Never add a step without a screenshot. Merge it into the neighbouring step that has one. If it truly needs its own step, flag it for manual review in your reply instead of adding it.
- Link official docs when introducing a a specific concept, option or function. Point to the exact section or function reference. Examples:
  - "The default mode of classification is Quantile... There are other modes of classification as well. You can learn more about Data Classification Modes in the [QGIS Documentation](https://docs.qgis.org/testing/en/docs/user_manual/working_with_vector/vector_properties.html?#graduated-renderer)."
  - "Let's filter noise and small patches from the result using the [xrspatial.sieve.sieve()](https://xarray-spatial.readthedocs.io/en/stable/reference/_autosummary/xrspatial.sieve.sieve.html) function."
- Agentic coding steps: agent output varies between runs. Describe what Claude Code does in general terms ("Claude Code will propose a workflow"). When describing a specific result from the screenshots, use past tense ("In this instance it decided to..."). Don't walk through the contents of plans or summaries.
- Frame refinement prompts as a reusable technique: "If you want to change X, do Y. For example, ..." followed by the prompt.
- Include only what the learner needs to act or understand. Leave out incidental details and commentary. (unused layers, output file locations, styling).
