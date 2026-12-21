---
title: "Uninstall QGIS-LTR"
description: "A Step-by-step guide to remove QGIS on Windows, Mac and Linux."
comments: true
---


## Uninstall QGIS on Windows

{{< callout "info" >}}
This is a guide to **Un-Install** QGIS from your system. If you need to install QGIS, please see our [Install QGIS-LTR on Windows](install-qgis-ltr.html#install-qgis-on-windows) guide.
{{< /callout >}}

Our installation guide recommends installing QGIS via the OSGeo4W installer. This is also the preferred way to remove it from your system.

1. Visit the [QGIS.org Download](https://qgis.org/en/site/forusers/download.html) page. Click the **OSGeo4W Network Installer** link to download the installer. Once downloaded, double-click the `osgeo4w-setup.exe` to launch the installer. Make sure to close any running QGIS applications before starting the installer.

![](images/common/winUninstall01.png)

2. In the **OSGeo4W Setup** window, choose **Advanced Install** and click *Next*. 

![](images/common/winUninstall02.png)
{width="50%"}

3. When asked to *Choose a Download Source*, select `Install from Internet` and click *Next*.

![](images/common/winUninstall03.png)
{width="50%"}

4. The default location of the *Root Directory* is `C:\OSGeo4W`. Keep it to the default value unless you have installed QGIS in a different location. Click *Next*.

![](images/common/winUninstall04.png)
{width="50%"}

5. Keep the *Local Package Directory* and *Start menu name* to be their default choices and click *Next*. 

![](images/common/winUninstall05.png)
{width="50%"}

6. In the *Select Connection Type* choose `Direct Conection`. If you are on a corporate or a university network that uses a proxy server, you can configure it here. Click *Next*.

![](images/common/winUninstall06.png)
{width="50%"}

7. You will be prompted to *Choose a Download Site*. Select `http://download.osgeo.org` and click *Next*. 

![](images/common/winUninstall07.png)
{width="50%"}

8. Next you will be presented with a dialog to *Select Packages*. Here is where you specify packages that you want to remove. Keep clicking on the text *Default* next to each section until it turns to *Uninstall*. Doing this will ensure all QGIS versions and dependecies will be removed from your system. If you want to remove a specific version of QGIS, expand the *Desktop* section, and choose *Uninstall* for that version.

![](images/common/winUninstall08.png)
{width="50%"}

9. Now the un-install process will begin, his can take time depending on your machine configuration. 

![](images/common/winUninstall09.png)
{width="50%"}

10. When finished, you will see a dialog with the message *Uninstalls complete*.

![](images/common/winUninstall10.png)
{width="50%"}

11. The last step is to remove the `C:\OSGeo4W` folder from your system. Open *Windows Explorer* and navigate to the `C:\` directory. Select the `OSGeo4W` folder and delete it.

![](images/common/winUninstall11.png)

You have now successfully removed QGIS from your Windows computer.

## Uninstall QGIS on Mac

{{< callout "info" >}}
This is a guide to **Un-Install** QGIS from your system. If you need to install QGIS, please see our [Install QGIS-LTR on Mac](install-qgis-ltr.html#install-qgis-on-mac) guide.
{{< /callout >}}

1. Go to the *Applications* folder. Find the **QGIS-LTR** application.

![](images/common/macUninstall1.png)

2. Hold the *Ctrl* key and click on the **QGIS-LTR** icon. In the contextual menu, select *Move to Bin*. 

![](images/common/macUninstall2.png)

You have now successfully removed QGIS from your Mac.

## Uninstall QGIS on Ubuntu

{{< callout "info" >}}
This is a guide to **Un-Install** QGIS from your system. If you need to install QGIS, please see our [Install QGIS-LTR on Ubuntu](install-qgis-ltr.html#install-qgis-on-ubuntu) guide.
{{< /callout >}}

1. Open a terminal. Type the following command to remove all QGIS-related packages from your system.

```
sudo apt remove '*qgis*' --dry-run
```

2. Check the list of packages that will be removed. If you are sure you want to remove them, run the commnad again without the ``--dry-run`` flag.

```
sudo apt remove '*qgis*'
```


## Uninstall QGIS on Linux

{{< callout "info" >}}
This is a guide to **Un-Install** QGIS from your system. If you need to install QGIS, please see our [Install QGIS-LTR on Linux](install-qgis-ltr.html#install-qgis-on-linux) guide.
{{< /callout >}}

Please follow the instructions for your Linux distribution from [QGIS.org Downloads](https://qgis.org/en/site/forusers/alldownloads.html#linux).
