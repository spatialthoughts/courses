---
title: "Building Your Geospatial Portfolio Website (Full Workshop)"
tocDepth: 2
description: "A hands-on workshop for creating a modern portfolio website using GitHub Pages and MkDocs."
comments: true
---

# Introduction 

{{< intro-media video="https://www.youtube.com/watch?v=iN7Nsx3VV5M" >}}
This workshop is a gentle introduction to Git, GitHub and Web Development with the goal of creating and publishing a personal portfolio website. We will learn how to set up your GitHub repository and a static site generator to publish your website. At the end of the workshop, you will have a beautiful, modern and customized portfolio website that is hosted for free on GitHub Pages and ready to be shared with your network. 
{{< /intro-media >}}



----

# Installation and Preparation

## Sign-up for GitHub

Visit [GitHub.com](https://github.com/) and create a free account. If you already have an account, skip this step.

## Install Git and GitHub CLI

Follow our [Git and GitHub CLI Installation Guide](install-git-github.html) install and configure Git and GitHub CLI.

## Install Conda

We will use conda to install the required Python packages and manage local development environment. 

Follow our step-by-step [Conda Installation Guide](install-conda.html) to install Miniconda for your operating system.

## Install Visual Studio Code

We recommend Visual Studio Code (VS Code) editor for this workshop. 

Follow our step-by-step [Visual Studio Code Installation Guide](install-vscode.html) to install and configure VS Code on your system.

## Sign-up for Claude

We rely heavily on LLM-based AI assistants for populating the content of your portfolio. If you already have a favorite coding assistant (ChatGPT, Microsoft Copilot etc.), you may use it for this workshop. However, we strongly recommend using Claude. You can sign-up for a free account using the instructions below.

1. Visit [Claude AI](https://claude.ai/) and sign-up for an account. Select the *Free* plan.

![](images/common/claude1.png)

2. For this workshop, we will be using the web interface.  Click *Skip* when prompted to install the app.

![](images/common/claude2.png)

## Prepare Content for the Portfolio

Before you start building the portfolio, it will be helpful to have the following items saved to a local directory on your computer.

* **Profile Picture**: Save your preferred profile photo as a PNG file named `profile.png`. Preferably 300px x 300px in size.
* **Homepage Picture**: A photo for the *About Me* section. Save a photo you would like to use on the homepage as a PNG file named `about.png`. Maximum 500px width.
* **Your Resume/CV**: Save a copy of your CV as a PDF file named `[YOUR NAME]-CV.pdf`. If your name is John, the file would be `John-CV.pdf`.
* **Project Artifacts**: Project Reports, Jupyter Notebooks or any other data relating to the projects you would like to showcase in the portfolio.

# Get the Presentations

The presentations used in this workshop are available as Google Slides and PDF.

- Introduction and Workshop Overview: [Google Slides](https://docs.google.com/presentation/d/1BjkdVbgNy9d8wJ3KcRGytiaDkaq8AVAXzMmev1YHUrE/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Geospatial_Portfolio_Workshop_Introduction_and_Workshop_Overview.pdf)
- Basics of Git, GitHub and Web Development: [Google Slides](https://docs.google.com/presentation/d/1gPhdcBnQPbQLWJTkW2xqbuL9O-xT5E00iW625dGprP4/edit?usp=sharing) | [PDF](https://github.com/spatialthoughts/courses/releases/download/presentations/Geospatial_Portfolio_Workshop_Basics_of_Git_GitHub_and_Web_Development.pdf)


# Get the Workshop Videos

The workshop is accompanied by a set of videos covering the all the modules. These videos are recorded from our live instructor-led classes and are edited to make them easier to consume for self-study. We have 2 versions of the videos:

### YouTube

We have created a YouTube Playlist with separate videos for each notebook and exercise to enable effective online-learning. [Access the YouTube Playlist &#8599;](https://www.youtube.com/playlist?list=PLppGmFLhQ1HI6h-dml0gqBjolJgZQFOx4)

### Vimeo

We are also making combined full-length video for each module available on Vimeo. These videos can be downloaded for offline learning. [Access the Vimeo Playlist &#8599;](https://vimeo.com/showcase/12285842)



# 1. Basics of Web Development

Every web page is built from three types of files that your browser reads and displays. HTML (`.html`) defines the content and structure of the page. CSS (`.css`) controls how the content looks: colors, fonts and layout. JavaScript (`.js`) adds interactivity and makes the page respond to the user. We will now build a simple *Hello World* page and add each of these one at a time.

1. On your computer, create a new folder named `geospatial_portfolio_workshop` on your `Desktop`. We will keep all files for this workshop in this folder.

![](images/geospatial_portfolio_workshop/helloworld1.png)

2. Launch *Visual Studio Code*. Click the *Explorer* button to open the file browser and click *Open Folder*. Browse to the `geospatial_portfolio_workshop` folder, select it and click *Open*. If you are prompted with a security warning, click *Yes, I trust the authors*.

![](images/geospatial_portfolio_workshop/helloworld2.png)

3. The folder is now open in the *Explorer*. Click the *New Folder...* button and name the folder `hello_world`.

![](images/geospatial_portfolio_workshop/helloworld3.png)

4. Right-click the `hello_world` folder and select *New File...*. Name the file `index.html`. Web servers show the `index.html` file by default when someone visits a folder, so it is the standard name for the main page of a website.

![](images/geospatial_portfolio_workshop/helloworld4.png)

5. Enter the following HTML in the `index.html` file and save it from **File &rarr; Save**. HTML uses *tags* to mark up the content. Here `<h2>` marks a heading and `<p>` marks a paragraph. Each tag has an opening tag and a closing tag starting with `/`.

{{< code-file "geospatial_portfolio_workshop/hello_world/index1.html" html >}}

![](images/geospatial_portfolio_workshop/helloworld5.png)

6. Let's see how this page looks in a browser. Right-click `index.html` and select *Open in Integrated Browser*.

![](images/geospatial_portfolio_workshop/helloworld6.png)

7. The page opens in a new browser tab inside the editor. The browser shows the heading and the paragraph with its default styles. To see the code and the page side by side, right-click the browser tab and select **Split & Move &rarr; Move Right**.

![](images/geospatial_portfolio_workshop/helloworld7.png)

8. Now we will add some styles to the page with CSS. Right-click the `hello_world` folder, select *New File...* and name the file `style.css`.

![](images/geospatial_portfolio_workshop/helloworld8.png)

9. Enter the following CSS in the `style.css` file and save it. CSS allows us to apply styles such as fonts and colors to each element.

{{< code-file "geospatial_portfolio_workshop/hello_world/style.css" css >}}

![](images/geospatial_portfolio_workshop/helloworld9.png)

10. Open `index.html` and add a `<link>` tag at the top that connects the stylesheet to the page. Save the file and refresh the browser tab. You will see the page with the new background color, the centered text and the heading in the *Pacifico* font.

{{< code-file "geospatial_portfolio_workshop/hello_world/index2.html" html >}}

![](images/geospatial_portfolio_workshop/helloworld10.png)

11. Next, we will make the page interactive with JavaScript. Right-click the `hello_world` folder, select *New File...* and name the file `script.js`. Enter the following code and save the file. The code finds the heading and the button on the page and defines a function `dropLetters()` that makes each letter of the heading fall to the bottom of the page. The last line runs this function whenever the button is clicked.

{{< code-file "geospatial_portfolio_workshop/hello_world/script.js" javascript >}}

![](images/geospatial_portfolio_workshop/helloworld11.png)

12. Open `index.html` and update it as shown below. The `<script>` tag loads `script.js`. We also add a `<button>` element. Save the file and refresh the browser tab. You will see the new *Click Me* button.

{{< code-file "geospatial_portfolio_workshop/hello_world/index3.html" html >}}

![](images/geospatial_portfolio_workshop/helloworld12.png)

13. Click the *Click Me* button. The letters of the heading will fall down the page. Refresh the browser tab to bring them back. You have now built a complete web page with HTML, CSS and JavaScript.

![](images/geospatial_portfolio_workshop/helloworld13.png)

# 2. Basics of Git and GitHub

Git is a version control system that keeps track of every change to the files in a folder. A folder tracked by Git is called a *repository*. GitHub is a platform that hosts Git repositories online so you can share and collaborate on them. GitHub also offers [GitHub Pages](https://pages.github.com/), a free service that publishes the HTML, CSS and JavaScript files in a repository as a website. In this section, we will create a GitHub repository, upload the *Hello World* page and publish it with GitHub Pages.

1. Login to your GitHub account. Click the *+* button at the top and select *New repository*.

![](images/geospatial_portfolio_workshop/github1.png)

2. Under *General*, enter the *Repository name* as **hello-world**. Under *Configuration*, keep the visibility as *Public*. GitHub Pages is free for public repositories.

![](images/geospatial_portfolio_workshop/github2.png)

3. Scroll down and leave all other options as-is. Click *Create repository*.

![](images/geospatial_portfolio_workshop/github3.png)

4. Your new repository is empty. Under *Quick setup*, click the *uploading an existing file* link.

![](images/geospatial_portfolio_workshop/github4.png)

5. Click *choose your files* and browse to the `geospatial_portfolio_workshop/hello_world` folder on your computer. Select the `index.html`, `script.js` and `style.css` files and click *Open*. You can also drag and drop the files on this page. The selected files will be listed below.

![](images/geospatial_portfolio_workshop/github5.png)

6. Scroll down to the *Commit changes* section. A *commit* saves a snapshot of the changes to the repository along with a message that describes them. Keep the default message *Add files via upload* and click *Commit changes*.

![](images/geospatial_portfolio_workshop/github6.png)

7. The files are now in your repository. We will now set up GitHub Pages to publish them as a website. Click the *Settings* tab.

![](images/geospatial_portfolio_workshop/github7.png)

8. Select *Pages* from the left-hand panel. Under *Build and deployment*, the *Source* is set to *Deploy from a branch* and the *Branch* is set to *None*, which means GitHub Pages is not enabled yet.

![](images/geospatial_portfolio_workshop/github8.png)

9. Under *Branch*, select **main** from the dropdown and leave the folder as **/ (root)**. Click *Save*. GitHub Pages will now publish the files from the root of the `main` branch.

![](images/geospatial_portfolio_workshop/github9.png)

10. GitHub starts a job to build and deploy your site. Click the *Actions* tab to follow it. You will see a workflow run named *pages build and deployment*. Wait for a minute until the run is complete.

![](images/geospatial_portfolio_workshop/github10.png)

11. Go back to **Settings &rarr; Pages**. You will see the message *Your site is live at* along with the URL of your site. Click *Visit site*.

![](images/geospatial_portfolio_workshop/github11.png)

12. Your *Hello World* page is now published at `https://your-username.github.io/hello-world/`. Anyone with this link can open it. Click the *Click Me* button to check that the JavaScript works on the live site.

![](images/geospatial_portfolio_workshop/github12.png)

# 3. Introduction to Static Content Generators

{{< intro-media image="/images/geospatial_portfolio_workshop/mkdocs1.png" >}}
Writing every page of a website in HTML by hand is slow and repetitive. A static site generator lets you write the content in a simple format such as Markdown and creates the HTML, CSS and JavaScript files of the website for you. [MkDocs](https://www.mkdocs.org/) is a Python-based static site generator focused on building project documentation sites. The template we are using is setup to use MkDocs to create the portfolio website.
{{< /intro-media >}}

In this section, we will clone your GitHub repository, install the required packages, and start a local preview server to preview the website created by the MkDocs.

1. Login to your GitHub account. Go to the template repository at [https://github.com/spatialthoughts/portfolio-website-template/](https://github.com/spatialthoughts/portfolio-website-template/). Go to **Use this template &rarr; Create a new repository**.

![](images/geospatial_portfolio_workshop/setup1.png)

2. Under *General*, enter the `Repository name`. To use GitHub Pages for free at [https://your-username.github.io](https://your-username.github.io), name the repository exactly as `your-username.github.io` (replace your-username with your actual GitHub username). For example, if the github username is `spatialthoughts`, the repository name should be `spatialthoughts.github.io`. This is a special repository naming pattern that GitHub uses to publish the site at the root of your GitHub pages . Optionally, you may use any other name and the the site will be published at [https://your-username.github.io/your-repository-name](https://your-username.github.io/your-repository-name). Leave all other options as-is and click *Create Repository*.

![](images/geospatial_portfolio_workshop/setup2.png)

3. In your GitHub repository, click the *Code* button and copy the repository URL shown for *HTTPS*. The URL should be in the form `https://github.com/<your-username>/<your-username>.github.io.git`.

![](images/geospatial_portfolio_workshop/setup3.png)

4. On your computer, launch *Visual Studio Code*. Click the *Explorer* button to open the file browser and click *Open Folder*. Browse to the `geospatial_portfolio_workshop` folder on your `Desktop` that we created in the [Basics of Web Development](#basics-of-web-development) section. We will clone the Git repository in this folder. Select it and click *Open*. If you are prompted with a security warning, click *Yes, I trust the authors*.

![](images/geospatial_portfolio_workshop/setup4.png)

5. Once the folder is open, open a new terminal by going to **Terminal &rarr; New Terminal**.

![](images/geospatial_portfolio_workshop/setup5.png)

6. A new terminal will open and the current working directory will be set to the open folder in the editor. Also the conda environment will be initialized and you should see the `base` environment activated. 

{{< callout "info" >}}
On some Windows systems, you may get a Powershell `UnauthorizedAccess` error. Run this command and restart the terminal to fix it.
{{< /callout >}}

```
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

![](images/geospatial_portfolio_workshop/setup6.png)

7. Now we will clone your Git repository to computer. Enter the following command - replacing the URL with your own repository URL.

```bash
git clone https://github.com/<your-username>/<your-username>.github.io.git
```

![](images/geospatial_portfolio_workshop/setup7.png)

8.  This will copy the repository to your computer. Use the `cd` (*Change Directory*) command to go to the folder with the newly cloned repository.

```bash
cd <your-username>.github.io
```

![](images/geospatial_portfolio_workshop/setup8.png)

9. Next we create a new conda environment and install the required packages. Run the following commands to create a new environment using this file. This will create a new conda environment named `portfolio` and install the required packages.

```bash
conda create --name portfolio -y
conda activate portfolio
conda install -c conda-forge pip -y
pip install mkdocs-material mkdocs-jupyter
```

If you get an error during the `pip install` command, prefix `python -m` before the command

```bash
python -m pip install mkdocs-material mkdocs-jupyter
```

![](images/geospatial_portfolio_workshop/setup9.png)

10. Once the installation is successful, Next, we start a local MkDocs server which will build the portfolio website from the source content. The `--livereload` option tells the server to watch the files in the repository and automatically rebuild the site whenever we update any content.

{{< callout "info" >}}
A warning maybe displayed about the MkDocs 2.0 version. You can ignore it.
{{< /callout >}}

```bash
mkdocs serve --livereload
```

![](images/geospatial_portfolio_workshop/setup10.png)

11. Once the server has started, open your browser and go to [http://127.0.0.1:8000](http://127.0.0.1:8000). You will see the portfolio website.

![](images/geospatial_portfolio_workshop/setup11.png)

12. Your local development environment is now setup. Keep the server running so you will be able to preview changes as you edit the content. Click the *Hide Panel* button to close the Terminal window. If you want to see it, you can open it from **View &rarr; Terminal**

![](images/geospatial_portfolio_workshop/setup12.png)


# 4. Introduction to Markdown

Markdown is a simple formatting language to create structured documents. It allows you to write plain-text documents with simple markups that is both human and machine-readable. It is a widely used standard for creating documents, websites, and prompts for AI models. We will now practice writing Markdown by editing the `README.md` file in your repository.

1. Expand your repository's folder in Visual Studio Code's *Explorer*. Click on the `README.md` file.

![](images/geospatial_portfolio_workshop/markdown1.png)

3. Delete the existing text and enter new text about your repository in the Markdown format. Below is the sample text you can use. You can use the *Open Preview to the Side* button to see the rendered version of your text.

{{< callout "info" >}}
You can see Github's [Markdown Guide](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) for help with syntax.
{{< /callout >}}

```
# [YOUR NAME]'s Portfolio

This is the repository for my portfolio website. The portfolio is hosted at https://<your-username>.github.io/

 This website is built using the following tools
 
* MkDocs
* GitHub Pages
* GitHub Actions

> Tip: You can get the portfolio template from [Spatial Thoughts](https://github.com/spatialthoughts/portfolio-website-template)
```

![](images/geospatial_portfolio_workshop/markdown2.png)

3. Check the preview and fix any formatting issues.

![](images/geospatial_portfolio_workshop/markdown3.png)

4. Once you are done, save the changes from **File &rarr; Save**.

![](images/geospatial_portfolio_workshop/markdown4.png)


# 5. Publishing Your Portfolio Site

We will now edit the content files using a code editor, preview the updated portfolio and then push the changes to GitHub.

## 5.1 Updating the Site Configuration

MkDocs uses a central configuration file named `mkdocs.yml`. This file is in the YAML format (`.yml`). You can learn about all available settings  at [MkDocs Configuration](https://www.mkdocs.org/user-guide/configuration/) page. We will edit this file with the main configuration settings now.

1. From your GitHub repository folder, locate the `mkdocs.yml` file. Click on the filename to edit it.Update the placeholders with your name and information. At the least, you should update the `site_name`, `site_description`, `site_author`, `site_url`, `copyright` and `extra.social` values. 

![](images/geospatial_portfolio_workshop/config1.png)
{width="60%"}

## 5.2 Editing and Committing Changes

All the content pages as in the Markdown format (.md). We can edit these files and preview the resulting site. Once we are happy with the changes, we will commit and push these changes to GitHub.

1.We will start by updating the homepage of the site which is built from the `index.md` file. The homepage requires a profile picture and an about me picture. We will first upload these image. Go to the `docs/assets/` folder, right-click and select *Reveal in File Explorer*. 

![](images/geospatial_portfolio_workshop/homepage1.png)

2. In the `docs/assets/` folder, copy your CV. You can name your file `<your name>-CV.pdf` (If your name is John, name the file `John-CV.pdf`).

{{< callout "warning" >}}
GitHub has a limit of 25MB per file. Ensure your CV file is smaller than the limit. You can use a tool such as [Smallpdf](https://smallpdf.com/compress-pdf) to compress your file.
{{< /callout >}}

![](images/geospatial_portfolio_workshop/homepage2.png)

3. Next, replace the placeholder images in the `docs/assets/images/` folder with your own. Copy your profile photo named `profile.png` (case sensitive). Similarly, copy your about me picture named `about.png`. 

{{< callout "warning" >}}
Ensure your photos are not too large. These photos are loaded every time someone visits your homepage. To ensure optimal experience, ensure the pictures are not too large. Use *Resize image* tool on your computer to reduce the size of the images to a maximum of 500px.
{{< /callout >}}

![](images/geospatial_portfolio_workshop/homepage3.png)

4. Now we will update the Markdown file for the homepage. Locate the `index.md` file in the `docs/` folder. Click to open it.

![](images/geospatial_portfolio_workshop/homepage4.png)

5. In the editor, update the placeholders `[YOUR NAME]`, `[YOUR JOB TITLE]`, `[YOUR TAGLINE]` with your information. In the *About Me* section, replace the paragraph with your bio. If your uploaded images have different names, make sure to update them as well. Scroll down and update the *Skills* and *Connect* sections. You can delete cards and links which are not relevant for you. Once done, save your changes.

![](images/geospatial_portfolio_workshop/homepage5.png)

6.  Your homepage is now ready. Head over to the browser tab connected to the local development server. You should see the homepage with your pictures and information. If you see any formatting errors, you can go back and update the `index.md` file. If the images do not appear, ensure they are uploaded in the correct folder and the names match as specified in the `index.md` file. 


![](images/geospatial_portfolio_workshop/homepage6.png)

7. We will now commit these changes and push them to GitHub. Go to **View &rarr; Terminal**. Click the *+ New Terminal* button. 

![](images/geospatial_portfolio_workshop/homepage7.png)

8. Change the directory to the GitHub repository and enter the following command to see the status.

```bash
cd <your-username>.github.io
```

```bash
git status
```

![](images/geospatial_portfolio_workshop/homepage8.png)

9. We have some modifications to existing files and some new files that needs to be committed. We first use `git add` command to move these changes to the staging area. `git add .` stages all changes in the current directory and its sub-directories.

```bash
git add .
```

![](images/geospatial_portfolio_workshop/homepage9.png)

10. Now we commit these changes to the Git repository. The `-m` option is to add a commit message that will appear in the Git history.

```bash
git commit -m "update"
```

![](images/geospatial_portfolio_workshop/homepage10.png)

11. Next, we push the locally committed changes to the GitHub repository. 

{{< callout "info" >}}
If you get an error, make sure you have signed-in to your GitHub account using the [GitHub CLI](install-git-github.html#configure-github-cli)
{{< /callout >}}

```bash
git push
```

![](images/geospatial_portfolio_workshop/homepage11.png)

## 5.3 Publishing on GitHub Pages

[GitHub Pages](https://pages.github.com/) is a static site hosting service that turns your repository files into a live website. You can enable Github Pages on your repository and configure it to publish the content from a branch to your user site. MkDocs is setup to create static HTML pages in a separate branch called `gh-pages`. We will now create this branch, deploy the content and setup GitHub Pages to serve from that branch.

![](images/geospatial_portfolio_workshop/mkdocs_ghdeploy.png)
{width="60%"}

1. After you have pushed your changes to the `main` branch, activate the conda environment in the same Terminal window.

```bash
conda activate portfolio
```

![](images/geospatial_portfolio_workshop/ghpages1.png)

2. Once the environment is activated run the following command that will create the HTML pages and push them to a branch named `gh-pages`.

```bash
mkdocs gh-deploy
```

![](images/geospatial_portfolio_workshop/ghpages2.png)

3. Go to your portfolio repository on Github. Select the `gh-pages` branch to see the website content pushed there. We will now setup GitHib Pages to serve this content.

![](images/geospatial_portfolio_workshop/ghpages3.png)

4. Navigate to **Settings &rarr; Pages**.

![](images/geospatial_portfolio_workshop/ghpages4.png)

5. For user repositories named `<your-username>.github.io`, GitHub Pages is enabled by default. If it is not enabled for your repository, select a branch under *Deploy from a branch* option.

![](images/geospatial_portfolio_workshop/ghpages5.png)

6. Select `gh-pages` and click *Save*.

![](images/geospatial_portfolio_workshop/ghpages6.png)


7. The content will now be served as a static website on GitHub Pages. Wait for a minute for this process to finish and go to **Settings &rarr; Pages** and click on the *Visit site* button.

![](images/geospatial_portfolio_workshop/ghpages7.png)

8. You will now see the site deployed and accessible from a public URL `<your-username>.github.io`.

![](images/geospatial_portfolio_workshop/ghpages8.png)

This is a one-time configuration. Now your repository is set to automatically build and deploy to GitHub Pages. Next time you update any content in the `main` branch, run `mkdocs gh-deploy` and the site will be updated.

# 6. Updating the Site Content

## 6.1 Updating Content Pages (LLM Assisted)

You are now familiar with the process of updating the content of a page with Markdown text. You can update the `contact.md`, `experience.md` and `publications.md` with personalized content. Most of this content will already be present in your CV, LinkedIN profile or Google Scholar. In this section, we will learn how we can use LLM AI Assistants to automatically format existing content to Markdown for easily updating your portfolio. 

{{< callout "info" >}}
We recommend using [Claude AI](https://claude.ai/new) but you may use your favorite AI assistant.
{{< /callout >}}

1. Locate and open the `experience.md` file in the `docs/` folder. This file is for the page on your portfolio that lists your work experience, education, certifications etc. We will automatically create this content from your CV. Click on the file and open it.

![](images/geospatial_portfolio_workshop/experience1.png)


2. Go to [Claude AI](https://claude.ai/new) and start a new chat. Attach your CV and enter a prompt like below. Copy content of the `experience.md` file and include it in the prompt.

```
I want to use the information from my attached CV to update my online portfolio. See the Markdown text below for the required format. Format the content from my CV as Markdown that I can copy/paste to update that file.

<Paste the content of your experience.md file>
```

![](images/geospatial_portfolio_workshop/experience2.png)

3. Copy the LLM generated Markdown content and paste it as the content of the `experience.md` page and save it.

![](images/geospatial_portfolio_workshop/experience3.png)

4. Go to the browser tab connected to the local development server at [http://127.0.0.1:8000/](http://127.0.0.1:8000/) and preview the content. Make edits in your editor as required.

![](images/geospatial_portfolio_workshop/experience4.png)

5. Once satisfied, commit the changes by running the following sequence of Git commands.

```bash
git status
git add .
git commit -m "update'
git push
```

![](images/geospatial_portfolio_workshop/experience5.png)

6. Deploy the changes to your live portfolio. 

```bash
mkdocs gh-deploy
```

![](images/geospatial_portfolio_workshop/experience6.png)


You can repeat this process for the `publication.md` page to pull your publications from your CV, ResearchGate or Google Scholar profile.

## 6.2 Adding a New Page

The template provides you with a handful of pages pre-configured for the website. It is quite easy to add new pages. Adding a new page is a 2-step process - you first create a new file with the content and then update the `mkdocs.yml` file to add it to the navigation. Let's create a new page.

1. Right-click the `docs` folder and select *New File...*.

![](images/geospatial_portfolio_workshop/addpage1.png)

2. You can name the page with the `.md` extension. Here we are creating a new page that lists learning resources so we have named it `resources.md`. Add the content for the page in the Markdown format. Here we are using the [Grids](https://squidfunk.github.io/mkdocs-material/reference/grids/) provided by the Material theme to organize the resources in a responsive layout. Save the file.

![](images/geospatial_portfolio_workshop/addpage2.png)

3. Next go to the root of your repository and locate the `mkdocs.yml` file. Open it for editing and scroll down to the `nav:` section. Add the newly created page to the navigation menu. Save the file.

![](images/geospatial_portfolio_workshop/addpage3.png)

4. Go to the browser tab connected to the local development server at [http://127.0.0.1:8000/](http://127.0.0.1:8000/) and preview the content.

![](images/geospatial_portfolio_workshop/addpage4.png)

5. Commit, push and deploy the changes.

```
git add .
git commit -m "update'
git push
mkdocs gh-deploy
```

![](images/geospatial_portfolio_workshop/addpage5.png)

## 6.3 Deleting a Page

If there are pages from the template that you would like to remove, you can first remove it from the navigation menu in `mkdocs.yml` and delete the file. Let's see the process by removing the `publications.md` page.

1. Open the `mkdocs.yml` file and scroll down to the `nav:` section. Locate the item with the page that you would like to delete.

![](images/geospatial_portfolio_workshop/delete1.png)

2. Delete the line and save the file. This will now remove the reference to this page from the navigation menu.

![](images/geospatial_portfolio_workshop/delete2.png)

3. Go to the `docs/` folder and right-click the file that you want to delete and select **Delete** and confirm.

![](images/geospatial_portfolio_workshop/delete3.png)

4. Commit and push the changes.

```
git status
git add .
git commit -m "update'
git push
```

![](images/geospatial_portfolio_workshop/delete4.png)

5. Deploy the changes to GitHub Pages.

```
mkdocs gh-deploy
```

![](images/geospatial_portfolio_workshop/delete5.png)

6. Refresh the portfolio and you will see the updated menu.

![](images/geospatial_portfolio_workshop/delete6.png)

## 6.4 Adding a Project Page (LLM Assisted)

The portfolio template is custom design to showcase your project. You can add multiple projects to your site. Each project will be shown using a card layout. Adding a project requires uploading a cover image and creating a Markdown file.

1. Select a cover image for your project. The project images are shown as horizontal cards, so choose an appropriate image with a landscape layout. You can drag-and-drop the image file to the `docs/assets/images/` folder in Visual Studio Code.

![](images/geospatial_portfolio_workshop/project1.png)

2. The template comes with a `sample-project.md` file with suggested sections for a project. Open the file and copy its content. We will use this to prompt an LLM Assistant to help us draft the project page.

![](images/geospatial_portfolio_workshop/project2.png)

3. Go to [Claude AI](https://claude.ai/new) and start a new chat. Enter a prompt shown below, replacing the image name and file path with your own. Claude will ask you questions about the project and share as much information as you can. You can optionally attach your project report or add a link with information about your project. Once the content is created, click the *Copy* button.

```
I want to add a project to my portfolio

My cover image path is docs/assets/images/project1-cover.png

My template content is pasted below

Ask me questions regarding my project and once you have enough information, generate the content in Markdown format that I can use to create the page
```

![](images/geospatial_portfolio_workshop/project3.png)

4. Back in your editor, go to `docs/projects/` folder, right-click and select **New File....**. Enter the name as `<project-name>.md` - replacing `<project-name>` is an appropriate name for your project. 

![](images/geospatial_portfolio_workshop/project4.png)

5. Paste the Markdown content from Claude. Edit it as required and save the file.

![](images/geospatial_portfolio_workshop/project5.png)

6. We need to add the project to the card layout. Open the `docs/projects/index.md` file. Edit the first project card section with the project name and description. Update the cover image and project file path. 

![](images/geospatial_portfolio_workshop/project6.png)

7. Next, we add this project to the navigation menu. Edit the `mkdocs.yml` file and add the name and path of the project file and save it.

![](images/geospatial_portfolio_workshop/project7.png)

8.  Go to the browser tab connected to the local development server at [http://127.0.0.1:8000/](http://127.0.0.1:8000/) and head over to the *Projects* page to see the new project.

![](images/geospatial_portfolio_workshop/project8.png)

9. Commit, push and deploy the changes.

```
git status
git add .
git commit -m "update'
git push
mkdocs gh-deploy
```

![](images/geospatial_portfolio_workshop/project9.png)


## 6.5 Adding a Notebook Project

The portfolio template also supports using Jupyter Notebooks (`.ipynb`) as project pages. The notebooks can have cells with Markdown content, code, charts, interactive maps. These will be converted to compatible Markdown content by MkDocs and will be rendered as a project page. Adding a project via a notebook requires uploading a cover image and a notebook file.

1. Copy your notebook in the `projects` folder.

![](images/geospatial_portfolio_workshop/notebook1.png)

2. Prepare your project notebook. Make sure to add a Markdown cell at the top with the project title. You may clear outputs of cells with warnings or unwanted outputs so your resulting page is clean. Also make sure to replace any API Keys with placeholders.

![](images/geospatial_portfolio_workshop/notebook2.png)

3. Next, go to the `docs/assets/images/` folder and copy a cover image for the project.

![](images/geospatial_portfolio_workshop/notebook3.png)

4. Update the `index.md` in the `docs/projects/` folder with the card for the newly uploaded project.

![](images/geospatial_portfolio_workshop/notebook4.png)

5. Add this project to the navigation menu by editing the `mkdocs.yml` file and adding the name and path of the project file.

![](images/geospatial_portfolio_workshop/notebook5.png)

6. Save all the changes and go to the browser tab connected to the local development server at [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Head over to the *Projects* page to see the new project.

![](images/geospatial_portfolio_workshop/notebook6.png)

7. Commit, push and deploy the changes.

```
git status
git add .
git commit -m "update'
git push
mkdocs gh-deploy
```

![](images/geospatial_portfolio_workshop/notebook7.png)

# Example Portfolios

You can check out some of the portfolios created by the participants of this class for inspiration.

* [Luciano Rivas](https://luchorivas991-ecology.github.io/)
* [Somdeep Kundu](https://somdeepkundu.github.io/)
* [Alex Maverick Pabillaran](https://alexmaverickp.github.io/)
* [Gokul Gopan](https://gokulgpn.github.io/)
* [Yashas Ramesh](https://yashasramesh8.github.io/)
* [Manjar Alam](https://manjar-alam.github.io/)

# Supplement

## Adding a Cover Image on the Homepage

To add a cover image to your homepage, add a banner image `assets/images/hero-image.png` and update the *Hero section* in the `assets/css/extra.css` as below.

```css
/* Hero section on the Home page */
.hero {
  text-align: center;
  padding: 1rem 1rem 1.25rem 1rem;
  background:
    linear-gradient(135deg, 
      rgba(232,244,248,0.82) 0%,
      rgba(240,247,255,0.82) 50%, 
      rgba(232,240,254,0.82) 100%),
    url('../images/hero-image.png') center / cover no-repeat;
  border-radius: 8px;
}
```

![](images/geospatial_portfolio_workshop/hero_cover.png)


## Automating Deployment with GitHub Actions

[GitHub Actions](https://github.com/features/actions) is feature of the GitHub platform that allows you to automate workflows. You can setup actions to trigger a task when a specific event happens. A useful automation is to add a workflow action that watches your repository and runs MkDocs to generate new set of static HTML pages whenever you update the `main` branch. This way you are able to edit your files online and update your website without having access to a local development environment.

1. Go to your repository homepage on GitHub and click *Actions*.

![](images/geospatial_portfolio_workshop/action1.png)

2. Click the *New workflow* buttton to setup a new action.

![](images/geospatial_portfolio_workshop/action2.png)

3. Choose the *Simple workflow* template and click *Configure*.

![](images/geospatial_portfolio_workshop/action3.png)

4. GitHub actions are stored in a hidden folder in your repository at `.github/workflows/`. Enter the name of the file as `deploy.yml` and enter the content below. The configuration is in the YAML format and is very sensitive to whitespaces, so ensure you paste the content exactly as it is below. Once done, click *Commit changes...* and click *Commit changes* when prompted for confirmation.

```yml
name: Run MkDocs and Create HTML pages

on:
  push:
    branches:
      - main

permissions:
  contents: write

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Preserve CNAME if present
        run: |
          if [ -f CNAME ]; then
            cp CNAME docs/CNAME
          fi

      - name: Deploy
        run: mkdocs gh-deploy --force
```

![](images/geospatial_portfolio_workshop/action4.png)

5. Your action is setup. Now wheever you push new changes to the `main` branch of your repository, this action will be triggered and will publish the `gh-pages` automatically by running `mkdocs gh-deploy`. 

![](images/geospatial_portfolio_workshop/action5.png)

## Using a Custom Domain

GitHub Pages allows to connect your site to your own domain name and host the GitHub Pages site on it. See [About custom domains and GitHub Pages
](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/about-custom-domains-and-github-pages) for official instructions. We are providing simplified version of these instructions here for the most common setup.

1. To use a custom domain, you need to purchase a domain name. There are many registrars who sell domain names. The cost depends on the uniqueness of the domain and the extension (like `.com`, `.in`, `.ai`). We recommend [Hover](https://www.hover.com/) for purchasing the domain but you can use any registrar of your choice. All you need is the access to the control panel.

{{< callout "warning" >}}
Make sure to include [WHOIS privacy](https://support.hover.com/support/solutions/articles/201000064738-domain-whois-privacy) when purchasing a domain. Skipping this may expose your contact information to the public.
{{< /callout >}}

![](images/geospatial_portfolio_workshop/domain1.png)

2. Once you have access to the domain, login to the control panel. Go to *Forwards* and setup a forward from `your-domain.com` to `www.your-domain.com`. This greatly simplifies the configuration needed to connect the domain to GitHub.

![](images/geospatial_portfolio_workshop/domain2.png)

3. Next, go to the *DNS* and add a `CNAME` record for the host `www` with the value `your-username.github.io` (replacing `your-username` with your GitHub username).

![](images/geospatial_portfolio_workshop/domain3.png)

4. Now, go to your GitHub repository. Go to **Settings &rarr; Pages** and add the custom domain name. Make sure to prefix `www` to the name and click *Save*. The site URL will update and your portfolio will be visible at the new domain.

{{< callout "info" >}}
DNS propagation can take some time. So you may need to wait 15-30mins before the new domain starts working.
{{< /callout >}}

![](images/geospatial_portfolio_workshop/domain4.png)

## Static Site Hosting Alternatives

There are many services that offer free hosting for static sites similar to GitHub Pages. Below are some of the other popular alternatives

* [Netlify](https://www.netlify.com/): Offers additional option of hosted backends that allows you to easily add forms, database and serverless functions.
* [Cloudflare Pages](https://pages.cloudflare.com/): Free plan with unlimited bandwidth and Workers to add dynamic logic.
* [GitLab Pages](https://docs.gitlab.com/user/project/pages/): Allows private repositories in the free plan.

# License

{{< license title="Building Your Geospatial Portfolio Website" year="2026" >}}
