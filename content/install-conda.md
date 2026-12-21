---
title: "Conda Installation Guide"
tocDepth: 2
description: "A Step-by-step guide for conda installation and configuration."
comments: true
---


## Why Conda?

Conda is an easy and reliable way to get a Python installation with all required packages and dependencies for your project. Conda provides the `conda` command that is used to install various Python packages and create isolated environments for different projects. Conda is cross-platform (Windows, Mac, Linux) and works across many different system configurations. We use conda for setting up your Python environments for all our courses.

{{< callout "warning" >}}
Use of Conda by large commercial companies may require a license. For more details and alternatives, read our [Frequently Asked Questions (FAQs)](#faqs).
{{< /callout >}}

## Anaconda Distribution vs Miniconda

Anaconda offers multiple installers. 

* *Anaconda Distribution*: This is a large installer that comes with many pre-install packages and a graphical program to manage them.
* *Miniconda*: A light-weight and minimal installer that comes give you a command-line interface via the `conda` command. 

**Miniconda** is the preferred installation option for all our course participants.

## Install Miniconda on Windows

1. Visit the [Miniconda Download](https://www.anaconda.com/download/success) page and then select the `Windows 64-Bit Graphical Installer` under Miniconda. It will download an `.exe` file.

![](images/common/miniconda_windows1.png)

2. Once downloaded, run the installer by double-clicking it. Click *Next*.

![](images/common/miniconda_windows2.png)

3. Read the terms of conditions and click *I Agree* to accept them.

![](images/common/miniconda_windows3.png)

4. Select *Just Me (recommended)* option for installation and click *Next*.

![](images/common/miniconda_windows4.png)

5. For *Choose Install Location*, you can keep the the default suggested directory as the *Destination Folder*. Click *Next*

{{< callout "warning" >}}
Note: If your username has spaces, or non-English characters, it can causes problems with some packages. In that case, you can install it to a path such as  `C:\miniconda3`.
{{< /callout >}}

![](images/common/miniconda_windows5.png)

6. Confirm the *Advanced Installation Options* and click *Install*.

![](images/common/miniconda_windows6.png)

7. Once the installation finishes, click *Finish* to exit the installer.

![](images/common/miniconda_windows7.png)

8. Your installation is complete, but we need to verify it and configure a few settings. Open a new *Anaconda Powershell Prompt* from the Start Menu. 

![](images/common/miniconda_windows8.png)

9. A new *Anaconda Powershell Prompt* window will open and display your `base` environment activated by default. Enter the following command which will initialize and configure conda to work with Powershell.

```bash
conda init powershell
```

![](images/common/miniconda_windows9.png)

10. Finally, run the following command to accept the Anaconda [Terms of Service (ToS)](https://www.anaconda.com/legal).

```bash
conda tos accept
```

![](images/common/miniconda_windows10.png)

Your setup is now complete.

## Install Miniconda on Mac

1. Visit the [Miniconda Download](https://www.anaconda.com/download/success) page and then select the `64-bit (Apple silicon) Graphical Installer` under Miniconda. It will download a `.pkg` installer.

![](images/common/miniconda_mac1.png)

2. Once downloaded, run the installer by double-clicking it. Click *Continue*.

![](images/common/miniconda_mac2.png)

3. Read the terms of conditions and click *Agree* to accept them.

![](images/common/miniconda_mac3.png)

4. Confirm the install location and click *Continue*.

![](images/common/miniconda_mac4.png)

5. Wait for the installer to finish and then click *Close*.

![](images/common/miniconda_mac5.png)

6. Open a new *Terminal* window. If your installation was successful, the terminal will start without any errors and will display your `base` environment activated by default.

![](images/common/miniconda_mac6.png)

7. Run the following command to accept the Anaconda [Terms of Service (ToS)](https://www.anaconda.com/legal).

```bash
conda tos accept
```

![](images/common/miniconda_mac7.png)

Your setup is now complete.

## Install Miniconda on Linux

1. Visit the [Miniconda Download](https://www.anaconda.com/download/success) page and then download the appropriate Linux installer under Miniconda. Choose the `64-Bit (x86) Installer` for Intel based systems and `64-Bit (AWS Graviton2 / ARM64) Installer` for systems with ARM processors.

![](images/common/miniconda_linux1.png)

2. Open a Terminal and `cd` to the directory containing the downloaded file. Run the following command to start the installer. Pick the command for the installer you have downloaded.

```bash
bash ~/Miniconda3-latest-Linux-x86_64.sh
```

```bash
bash ~/Miniconda3-latest-Linux-aarch64.sh
```

![](images/common/miniconda_linux2.png)

3. Read the terms of conditions and type `yes` to accept them.

![](images/common/miniconda_linux3.png)

4. Confirm the install location and press *Enter*.

![](images/common/miniconda_linux4.png)

5. Wait for the installer to finish and when prompted to *Proceed with initialization?*, enter `yes`.

![](images/common/miniconda_linux5.png)

6. Restart the Terminal for the changes to take effect. The terminal will now display your `base` environment activated by default. Run the following command to accept the Anaconda [Terms of Service (ToS)](https://www.anaconda.com/legal).

```bash
conda tos accept
```

![](images/common/miniconda_linux6.png)

Your setup is now complete.

## FAQs

### Is Conda free? 

Anaconda's [Terms of Service](https://www.anaconda.com/legal/terms/terms-of-service) requires commercial entities with more than 200 employees purchase a license. Python ecosystem has many other package managers that are offered under more liberal licensing terms. Once you learn the basics of creating environments and installing packages using conda, you may consider switching to any of the following alternatives.

* [Mamba](https://mamba.readthedocs.io/en/latest/index.html) is an alternate open-source package manager that is fully compatible with conda and does not have the commercial licensing requirements of conda.
* [Pixi](https://pixi.prefix.dev/latest/) is a fast and modern alternative to conda.

### Can I use UV?

Working with Geospatial Python requires installing binary packages such as *GDAL* - which are not supported by pure Python package managers like `pip` or `uv`. You can read more about [Python package managers](https://jacobtomlinson.dev/posts/2025/python-package-managers-uv-vs-pixi/) which details all the options and their tradeoffs.
