---
title: "Sign-up for Google Earth Engine"
tocDepth: 2
description: "A step-by-step guide for signing-up for a GEE account with a cloud-project"
comments: true
---


Google Earth Engine requires all users to sign-up for an account. This account is linked with Google Cloud and users must create a Google Cloud Project to use the service. If you have a legacy Earth Engine account, it must be linked to a Google Cloud Project to continue using GEE. 

We have put together a step-by-step guide below for users who may not be familiar with Google Cloud. You may also read our [simplified FAQ](#faq) before signing up.

----


### Choose a Sign-up Method

* **First-time GEE Users**: Visit the [Project Registration Page](https://code.earthengine.google.com/register) to start the sign-up flow.
* **Existing GEE Users**: Visit the [Earth Engine Code Editor](https://code.earthengine.google.com) and click on the account logo in the top-right corner and select *Register a new Cloud Project*. This will start the sign-up flow that will connect your existing account to a Cloud Project.

![](images/gee_sign_up/existing.png)

### Sign-up Flow

{{< callout "info" >}}
In the steps that follow, we have shown the options that you may use to register a noncommercial project for use when taking our training courses. If you are registering a project for a different purpose - you can choose the options that apply to you.
{{< /callout >}}

1. On the *Product Registration Page*, provide details like *Project name*, *Organization* and *Location*. The project is like a workspace where you can enable certain APIs and configure services. You can choose any project name. It is recommended to include the words *Earth Engine* in the project name so you can identify the purpose for which you created this project. If you are activating the project for personal use, you can select the `No Organization` option for *Organization* and *Location*.

![](images/gee_sign_up/cloud1.png)

2. On the *Configuration* page, click on `Verify` to proceed with the registration. 

![](images/gee_sign_up/cloud2.png)
{width="50%"}

3. In the first configuration step, *Select your organization type* as `Earth Engine trainer or trainee` and click *Next*.

![](images/gee_sign_up/cloud3.png)
{width="50%"}

4. Next, you are at the step to *Check noncommercial eligibility*. Choose your role as `Participant` and provide start and end dates for the course. Click on on *Check eligibility*. 

![](images/gee_sign_up/cloud4.png)
{width="50%"}

5. You will see the note that stating that you are eligible for non commercial Earth Engine. Click *Next* to proceed.

![](images/gee_sign_up/cloud4.png)
{width="50%"}

6. Under the *Choose your plan* section, you will be asked to select a non-commercial quota tier. For new users of Earth Engine and participants of our courses, it is recommended to select the `Community` tier. This will help you get started with no additional configuration and allows you to explore the platform.  If you intend to use Earth Engine for large computations, you can later update your project to the `Contributor` tier. This requires you to setup a billing account to verify your identity and you get higher quota. However, note that setting up a [Cloud Billing Account](https://docs.cloud.google.com/billing/docs/concepts#billing_account) can be tricky and the process depends on your location and available payment methods. Click *Next* and proceed.


![](images/gee_sign_up/cloud6.png)
{width="50%"}

7. To *Describe your work*, choose `Classroom or education` in the drop-down and click *Next*.

![](images/gee_sign_up/cloud7.png)
{width="50%"}

8. The final step is to *Review the summery* and click on *Register* to complete the registration process.

![](images/gee_sign_up/cloud8.png)
{width="50%"}

9. After completing the registration process, you will see the conformation that you are registered for the noncommercial use. `Continue` to be redirected to the API page. 

![](images/gee_sign_up/cloud9.png)

10. Visit the [Earth Engine Code Editor](https://code.earthengine.google.com). Your code editor will now display information about the linked project.

![](images/gee_sign_up/cloud10.png)

Done! You are now ready to start using your Earth Engine account with a Cloud Project.


### FAQ 

* **Why the requirement for a Cloud Project?** Previously - Earth Engine was a separate Google service with it's own systems and was governed by its own Terms of Service. It is now integrated with Google Cloud Platform and is one of hundreds of other cloud offerings. This means that the usage of GEE is now governed by the *Google Cloud Platform Terms of Service* and it uses the standard cloud systems for access, logging, billing etc. It helps Earth Engine team offer better integration with other Google Cloud offerings. Using Google Cloud requires a *Project* - which is just a workspace where you can enable different services.
* **Should I sign-up for a Cloud Project?** As of November 2024, you do not have an option to use Earth Engine without a cloud project. If you have a legacy account and do not link it with a Cloud Project, your account will stop functioning at some point in the future.
* **Do I have to pay for Google Cloud?** Earth Engine remains free for [Noncommercial and Research Use](https://earthengine.google.com/noncommercial/). You do not need to setup a billing account or pay if you qualify for this category. For [Commercial Use](https://earthengine.google.com/commercial/), you will need to setup a billing account and choose a [Pricing Plan](https://cloud.google.com/earth-engine/pricing).


----
