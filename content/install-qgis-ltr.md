---
title: "Install QGIS-LTR"
tocDepth: 2
description: "A Step-by-step guide for QGIS installation on Windows, Mac and Linux."
comments: true
---



## Install QGIS on Windows


{{< callout "warning" >}}
Before you start: If you already have an older version of QGIS installed in your system, you need to uninstall it to avoid  dependency related errors. To uninstall, see our [uninstallation guide](uninstall-qgis-ltr.html#uninstall-qgis-on-windows).
{{< /callout >}}


1. Visit the [QGIS.org Download](https://qgis.org/en/site/forusers/download.html) page. On the page, you may donate or click on **Skip it and go to download** to see the download options. 

![](images/common/winInstall01.png)

2. Scroll-down to find the option *Download for Windows*. Click the **OSGeo4W Network Installer**. The OSGeo4W Network Installer is the preferred way to install QGIS because it ensures you get all the required dependencies for the software.

![](images/common/winInstall02.png)
{width="60%"}

3. You will see the *Installation steps*. Click the **OSGeo4W Installer** link to start the download.

![](images/common/winInstall03.png)
{width="60%"}

4. Once downloaded, double-click the osgeo4w-setup.exe to launch the installer.

![](images/common/winInstall04.png)
{width="50%"}

5. In the **OSGeo4W Setup** window, choose **Express Install** and click *Next*. If you are prompted to *Choose a Download Site*, select `http://download.osgeo.org` and click *Next*.

![](images/common/winInstall05.png)
{width="50%"}

6. Select **QGIS LTR** and click *Next*. 

![](images/common/winInstall06.png)
{width="50%"}

7. Accept all the terms and conditions and click *Next*. You will have to accept terms for some  non open-source packages.

![](images/common/winInstall07.png)

8. Download will begin. 

![](images/common/winInstall08.png)
{width="50%"}

9. Once the download gets completed, search for **QGIS** in the Windows Start Menu and choose the *QGIS Desktop 3.44*, click *Open*. 

{{< callout "info" >}}
You may have a slightly different minor version than shown here. As long as the version number starts with 3.44, it should be fine.
{{< /callout >}}

![](images/common/winInstall09.png)
{width="60%"}

## Install QGIS on Mac

There are several different ways to install QGIS on Mac computers. We recommend the official installers provided by QGIS.org and have provided step-by-step instructions for their installation below. 

### Official Installers

QGIS.org recently launched notarized versions of Mac packages. These packages are signed with OSGEO certificate and approved by Apple. These packages are *fat binaries* - that offer native support for `x86_64` and `arm64` processors - meaning they will work on both new macs with Apple M-processors as well as older Intel macs.

We highly recommend installting QGIS via the official packages on Mac.

1. Visit the [QGIS.org Download](https://qgis.org/en/site/forusers/download.html) page. On the page, you may donate or click on **Skip it and go to download** to see the download options.

![](images/common/mac1.png)

2. Go to **Download for macOS** under *Installation Downloads*. Click on the **Long Term Release 3.44** to start the download.


![](images/common/mac2.png)

3.Once downloaded, double-click the `qgis-macos-pr.dmg` file to open the package. Drag the **QGIS** icon to the *Applications* folder.

![](images/common/mac3.png)

4. It will copy QGIS to the *Application* folder. This process can take up to 15 minutes.

![](images/common/mac4.png)
{width="60%"}

5. Once finished, Go to the *Applications* folder. Find the **QGIS** application and double-click to launch it.

![](images/common/mac5.png)

### Third-party Installers

There are QGIS packages offered by other packagers with different mix of dependencies and requirements. They also offer an archive of older packages that can be used to install a specific version.

* [MacPorts](https://www.qgis.org/resources/installation-guide/#macports): Provides native packages for Intel as well as Apple processors. Support for latest libraries and formats. Slightly more complex installation process.
* [Conda Installer Packages](https://github.com/opengisch/qgis-conda-builder/releases): Installers based on conda packages. Provides native packages for Intel as well as Apple processors. Allows you to easily manage multiple versions of QGIS on your system. Lacks support for GRASS.

## Install QGIS on Ubuntu

QGIS-LTR packages are provided on a variety of Ubuntu versions. The instructions provided here are forUbuntu 22.04 Jammy Jellyfish, but they should work on other versions as well. 

1. Open a terminal. First install some required packages. Run the following command. You will be prompted for a confirmation, type **Y** and press *Enter*.

```
sudo apt install gnupg software-properties-common
```

![](images/common/ubuntu1.png)

2. Next we install the QGIS Signing Key, so QGIS software from the QGIS repo will be trusted and installed

```
sudo mkdir -m755 -p /etc/apt/keyrings
sudo wget -O /etc/apt/keyrings/qgis-archive-keyring.gpg https://download.qgis.org/downloads/qgis-archive-keyring.gpg
```

![](images/common/ubuntu2.png)


3. Now we need the QGIS-LTR repository for the Ubuntu version you are using. Note that the LTR packages are in the `qgis.org/ubuntu-ltr` repository. If you want the latest version of QGIS instead of LTR, replace it with `qgis.org/ubuntu`. First run `lsb_release -cs` to check the name of your version. You will need to use that name in the next step. Next, we need to add a new file with the details of the QGIS repository. Here we are using the `nano` editor to edit the file.

```
sudo nano /etc/apt/sources.list.d/qgis.sources
```

![](images/common/ubuntu3.png)

4. Paste the following content in the editor. Remember to change `jammy` with the name of your ubuntu version. After that press `Ctrl+O` (Save), now you will be prompted to give a file name. Leave it to default and press `Enter`, then press `Ctrl+X` (Exit).

```
Types: deb deb-src
URIs: https://qgis.org/ubuntu-ltr
Suites: jammy
Architectures: amd64
Components: main
Signed-By: /etc/apt/keyrings/qgis-archive-keyring.gpg
```

![](images/common/ubuntu4.png)


5. Update your repository to fetch the information from the newly added repository. 

```
sudo apt-get update
```

![](images/common/ubuntu5.png)

6. Once updated, you can install the `qgis` package. The `qgis-plugin-grass` is also recommended to get access to GRASS tools within QGIS. You will be prompted for a confirmation, type **Y** and press *Enter*.

```
sudo apt install qgis qgis-plugin-grass
```

![](images/common/ubuntu6.png)

7. From Ubuntu Desktop, click the *Show Applications* button and locate the **QGIS** application. Click to launch it.

![](images/common/ubuntu7.png)

8. You now have QGIS-LTR version 3.44 running on your Ubuntu system.

![](images/common/ubuntu8.png)


## Install QGIS on Linux

QGIS is supported on many linux flavors. 

* Ubuntu: Refer to our [step-by-step guide](#install-qgis-on-ubuntu).
* Other Distros: Follow the instructions for your distribution from [QGIS.org Downloads](https://qgis.org/en/site/forusers/alldownloads.html#linux).

## Install QGIS via Conda

QGIS recipes are available on conda-forge and work across all major distributions. This is a reliable and preferred method to setup a working environment for PyQGIS Development. You not only get all the Python bindings, but also a full QGIS installation with the user interface.

Follow our step-by-step [Conda Installation Guide](install-conda.html) to install Miniconda for your operating system. Once you have installed conda, follow the steps below.

1. *(Windows users)* Search for Anaconda Powershell Prompt in the Start Menu and launch it. *(Mac/Linux users)*: Open a Terminal window. 
  
![](images/common/qgisconda1.png)

2. Run the following command to create a new conda environment.

```
conda create --name qgis_ltr -y
```

![](images/common/qgisconda2.png)

3. Activate the newly created environment.

```
conda activate qgis_ltr
```

![](images/common/qgisconda3.png)

4. To install the `QGIS-LTR` version from Conda, you must specify the full version name. Search the `conda-forge` repository for available versions. The following command searches for all available packages for the LTR version 3.44 for your operating system.

{{< callout "info" >}}
3.44 packages are currently not available for MacOS.
{{< /callout >}}

```
conda search  -c conda-forge -f qgis=3.40
```

![](images/common/qgisconda4.png)

5. Pick the version from the list to install.

```
conda install -c conda-forge qgis=3.40.3 -y
```

![](images/common/qgisconda5.png)

6. The full QGIS software, along with all the Python bindings is now installed on your system. To launch QGIS, just type `qgis` in the terminal. You can use this version of QGIS for your GIS tasks. Remember to always activate the conda environment before typing the `qgis` command.

{{< callout "info" >}}
There maybe some warnings and errors displayed on the terminal. You can ignore these.
{{< /callout >}}

```
qgis
```

![](images/common/qgisconda6.png)
