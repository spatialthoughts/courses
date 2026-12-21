---
title: "Google Cloud Sign-up Guide"
tocDepth: 2
description: "A step-by-step guide for signing-up for Google Cloud services."
comments: true
---


Google Cloud offers many services that help geospatial developers host data and run their computation. The following are some of the key geospatial offerings of Google Cloud Platform.

- Google Maps Platform
- Google Earth Engine
- Google Cloud Storage
- Google BigQuery
- Google Colab Enterprise

This guide will help you sign-up for an account, create your first project, set-up a billing account and activate services.

If you are looking to sign-up for Google Earth Engine - please visit our [Google Earth Engine Account Sign-up Guide](gee-sign-up.html).

{{< callout "info" >}}
This is a simplified guide for our course participants and not an official document. Refer to the [Google Cloud Documentation](https://docs.cloud.google.com/docs) for official instructions.
{{< /callout >}}

----


## Create a Project and Setup a Billing Account

1. Visit Google Cloud Console [https://console.cloud.google.com/](https://console.cloud.google.com/). If you had previously not activated any cloud projects, you will be presented with a sign-up dialog. Choose your country and review the Terms of Service. Check the box to agree to the Terms of Service and click *Agree and continue*. When you first login, you maybe presented with an offer for a free trial. You can also claim this offer later on when you first setup a billing account.

![](images/google_cloud_sign_up/signup1.png)
{width="50%"}

2. Next step is to setup a **Project**. The project is like a workspace where you can enable certain APIs and configure services. Click on *Select a project* button.

{{< callout "warning" >}}
If you already have a project created for non-commercial access to Google Earth Engine, do not use the same project. Create a new one for using paid cloud services.
{{< /callout >}}

![](images/google_cloud_sign_up/signup2.png)

3. If this is your individual account, your projects will be part of a group named *No organization*. Click on the *New project* button.

![](images/google_cloud_sign_up/signup3.png)
{width="50%"}

4. Enter a project name. You can choose any project name. It is recommended to make it descriptive so you can identify the purpose for which you created this project.

![](images/google_cloud_sign_up/signup4.png)
{width="50%"}

5. Once the project is created, click on *Select Project*.

![](images/google_cloud_sign_up/signup5.png)
{width="40%"}

6. The newly created project will be selected.

![](images/google_cloud_sign_up/signup6.png)

7. Next, you need to setup a billing account and connect it to the project. Many Google Cloud services have a free tier but they still require setting up a billing account. Open the menu on the left-hand panel and select *Billing*.

![](images/google_cloud_sign_up/signup7.png)

8. When prompted to connect a billing account, click *Link a billing account*.

![](images/google_cloud_sign_up/signup8.png)
{width="40%"}

9. In the confirmation dialog, click *Create billing account*.

![](images/google_cloud_sign_up/signup9.png)
{width="40%"}

10. The billing setup will depend on your country and available payment methods. Go through the setup and enter your payment information.

![](images/google_cloud_sign_up/signup10.png)

## Setup a Budget and Alerts

As the saying goes: **"When using cloud services, you don't pay for what you use, you pay for services you forgot to turn off!"**

A good practice when using cloud services is to setup a mothly budget and alerts when you exceed a certain amount of spending. You are billed at the end of the month, and it is quite common for users to get a large bill because you accidentally turned on a service or used an expensive resource without realizing it. Setting up an alert will help you catch these problems before you incur more costs.

1. Go to the linked billing account for your project by selecting *Billing* from the main menu.

![](images/google_cloud_sign_up/budget1.png)

2. Go to the *Budgets and alerts* section and click *+ Create budget*.

![](images/google_cloud_sign_up/budget2.png)

3. In the *Scope* section, enter a name, time range and select all the projects and services in your account. Click *Next*.

![](images/google_cloud_sign_up/budget3.png)
{width="50%"}

4. Enter the amount. If you do not use cloud services frequently, a small amount like $5 (or equivalent in your currency) is a good choice. Click *Next*.

![](images/google_cloud_sign_up/budget4.png)
{width="40%"}

5. Review the alert thresholds. You will get an email each time the 50%, 90%  and 100% of your budget has been consumed. Click *Finish*.

![](images/google_cloud_sign_up/budget5.png)
{width="50%"}

## Install Google Cloud CLI

The Google Cloud Command-Line Tool (CLI) `gcloud` lets you work with Google Cloud from a terminal. It is useful for authenticating your local machine, uploading data to Google Cloud Storage, managing your projects and services, and more.

1. Visit the [gcloud CLI installation guide](https://cloud.google.com/sdk/docs/install). Select your operating system and follow the instructions to install it.

![](images/google_cloud_sign_up/gcloud01.png)

2. Once installed, follow the instructions to configure the gcloud CLI. The instructions will guide you how to run the `gcloud init` command. When prompted to log in, enter **Y** and complete the sign-in flow in your browser.

![](images/google_cloud_sign_up/gcloud02.png)

3. You'll be asked to select a Google Cloud project. Select the project that you [created earlier](#create-a-project-and-setup-a-billing-account). You can visit the [Google Cloud Console](https://console.cloud.google.com/) to see the available project names.

![](images/google_cloud_sign_up/gcloud03.png)

Your Google Cloud CLI is now installed and configured.

## Next steps

You can follow our [Google Cloud Storage (GCS) Setup Guide](google-cloud-storage.html) to create a bucket for storing data in the cloud.

----
