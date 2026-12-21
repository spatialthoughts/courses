---
title: "Claude Code Installation Guide"
description: "A step-by-step guide for installing Claude Code."
comments: true
---


## What is Claude Code?

[Claude Code](https://claude.com/product/claude-code) is an agentic coding tool by Anthropic. It runs locally on your machine with the terminal as its primary interface, giving it direct access to execute shell commands, read and write files, and integrate with your existing development environment. This guide will help you install Claude Code on your system.


## Sign-up for Claude

Visit [Claude AI](https://claude.ai/) and sign-up for an account. Using Claude Code requires a **Claude Pro account or higher**. We recommend you purchase a *monthly Claude Pro subscription* - which is more than enough to get started and learn agentic coding.

![](images/install_claude_code/signup1.png)

## Install Claude Code

You can visit [Claude Code Quickstart Guide](https://code.claude.com/docs/en/quickstart) for official installation guide. We have provided simplified instructions below for our course participants.

### Install Claude Code on Windows

1. From the Start Menu, search for Windows Powershell and launch it. Paste the following command and press *Enter*. The installer will run and install Claude Code.

```
irm https://claude.ai/install.ps1 | iex
```

![](images/install_claude_code/wininstall1.png)

2. Next, you need to update the system PATH variable so you can launch Claude Code from the terminal. Press *Windows Key + R*, type `sysdm.cpl` and press *Enter*. In the *System Properties* dialog, go to *Advanced*, and click *Environment Variables*.

![](images/install_claude_code/wininstall2.png)

3. Locate the **Path** variable and click *Edit...*.

![](images/install_claude_code/wininstall3.png)

4. Click *New* and enter the following path and click *OK*

```
%USERPROFILE%\.local\bin
```

![](images/install_claude_code/wininstall4.png)

5. Once you have updated the PATH variable, close and restart the Powershell window. In the new Powershell window, type the following command to launch Claude Code.

```
claude
```

{{< callout "info" >}}
If you get an error, ensure that you have restarted Powershell after updating the Path.
{{< /callout >}}

![](images/install_claude_code/wininstall5.png)

6. The first time you launch Claude Code, you will be prompted to choose a theme. Use your arrow keys to pick a theme and press *Enter*.

![](images/install_claude_code/wininstall6.png)

7. Next, you will be prompted to login to your account. Choose **Claude account with subscription** and press Enter. Complete the login process through the browser.

![](images/install_claude_code/wininstall7.png)

8. After successful login, you will be presented with security warnings. Press *Enter*.

![](images/install_claude_code/wininstall8.png)

9. Claude Code is meant to run from project folders. Since we ran the command from your home directory, you will be presented with  another security warning. We will not be doing any work in this folder, so you can safely select **Yes, I trust this folder**.

![](images/install_claude_code/wininstall9.png)

10. If you are prompted to try the fullscreen renderer, you can select **Yes, try it**.

![](images/install_claude_code/wininstall10.png)

11. Once the initialization is complete, you can enter a simple prompt as below. If you get a response back without any errors, your setup is now complete. You can press *Ctrl + C* to exit Claude Code and close the Powershell window.

```
hello
```

![](images/install_claude_code/wininstall11.png)

### Install Claude Code on Mac

1. Open a Terminal window. Paste the following command and press *Enter*. 

```
curl -fsSL https://claude.ai/install.sh | bash
```

![](images/install_claude_code/macinstall1.png)

2. The installer will run and install Claude Code.

![](images/install_claude_code/macinstall2.png)

3. In case, you get a warning that the installation is not in your PATH, run the command displayed in the output. 

{{< callout "info" >}}
If you do not get this warning, skip this step.
{{< /callout >}}


![](images/install_claude_code/macinstall3.png)

4. Once installed,  type the following command to launch Claude Code.

```
claude
```

![](images/install_claude_code/macinstall4.png)

5. The first time you launch Claude Code, you will be prompted to choose a theme. Use your arrow keys to pick a theme and press *Enter*.

![](images/install_claude_code/macinstall5.png)

6. Next, you will be prompted to login to your account. Choose **Claude account with subscription** and press Enter. Complete the login process through the browser.

![](images/install_claude_code/macinstall6.png)

7. After successful login, you will be presented with security warnings. Press *Enter*.

![](images/install_claude_code/macinstall7.png)

8. You will be prompted to choose your preference for the terminal setup. Select **Yes, use recommended settings**.

![](images/install_claude_code/macinstall8.png)

9. Claude Code is meant to run from project folders. Since we ran the command from your home directory, you will be presented with  another security warning. We will not be doing any work in this folder, so you can safely select **Yes, I trust this folder**.

![](images/install_claude_code/macinstall9.png)

10. Once the initialization is complete, you can enter a simple prompt as below. If you get a response back without any errors, your setup is now complete. You can press *Ctrl + C* to exit Claude Code and close the Terminal window.

```
hello
```

![](images/install_claude_code/macinstall10.png)


### Install Claude Code on Linux

Claude Code has beta installers available for Ubuntu and Debian. You can visit [Claude Code on Linux](https://code.claude.com/docs/en/desktop-linux) for detailed installation instructions.