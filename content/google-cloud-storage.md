---
title: "Google Cloud Storage (GCS) Setup Guide"
description: "A step-by-step guide for creating and configuring Google Cloud Storage buckets."
comments: true
---


Google Cloud Storage is a data storage service that allows you to store binary and unstructured data. It is a cheap and fast option to store geospatial data in cloud-optimized formats such as Cloud Optimized GeoTIFFs (COGs), Zarr archives and GeoParquet files. This guide will show you how to use this service to activate the service, create a bucket, configure it for public access and upload your data.

{{< callout "info" >}}
This is a simplified guide for our course participants and not an official document. Refer to the [Google Cloud Storage Documentation](https://docs.cloud.google.com/storage/docs) for official instructions.
{{< /callout >}}

----


## Before You Start

To use the Google Cloud Storage service, you must have a Google Cloud Project with billing enabled. See our [Google Cloud Sign-up Guide](google-cloud-sign-up.html) to learn how to setup a project and enable billing.

## Create a Public Bucket

A **Bucket** is the top-level container in Google Cloud Storage. It is like a *folder* that can contain other folders and files. Let's create a bucket and configure it for public access.

1. Open your [Google Cloud Console](https://console.cloud.google.com/). Open the menu from the left-hand panel and go to the **Cloud Storage &rarr; Overview**.

![](images/google_cloud_storage/bucket1.png)

2. Click the *+ Create bucket* button.

![](images/google_cloud_storage/bucket2.png)

3. Enter a bucket name. The bucket name has to be globally-unique as you can refer to your bucket with just it's name like `gs://<my-bucket-name>` without referring to a project or an account name. Once you find a unique name for your bucket, click *Continue*.

![](images/google_cloud_storage/bucket3.png)
{width="50%"}

4. Next, choose a region for your data. The data will be stored in a data center in the chosen region. You should choose a region closest to the users who will access the data. Click *Continue*.

![](images/google_cloud_storage/bucket4.png)
{width="50%"}

5. Next, you need to decide the storage class. For data that will be accessed in your web applications and GIS viewers, the *Standard** storage class is a good choice. Click *Continue*.

![](images/google_cloud_storage/bucket5.png)
{width="50%"}

6. If you are create a bucket for public access (i.e. hosting data for a website), uncheck the *Enforce public access prevention on this bucket* option. You can review the defaults for *Choose how to protect object data* and Click *Create*.

![](images/google_cloud_storage/bucket6.png)
{width="50%"}

7. Your bucket is now created.

![](images/google_cloud_storage/bucket7.png)

### Grant Public Access

Unchecking *Enforce public access prevention* allows the bucket to be made public, but the data is not public yet. We will now make all files in the bucket readable by anyone on the internet by giving the **Storage Object Viewer** role to `allUsers` - a special identifier that represents everyone on the internet. You can learn more in the [Making data public](https://docs.cloud.google.com/storage/docs/access-control/making-data-public) documentation.

1. Click your bucket name and select the *Permissions* tab. The *Public access* panel shows that the bucket is *Not public*. Under *Permissions*, click *Grant access*.

![](images/google_cloud_storage/public1.jpg)

2. In the *Grant access* dialog, enter **allUsers** in the *New principals* field. You will see a warning that adding *allUsers* makes this resource public and accessible to anyone on the internet.

![](images/google_cloud_storage/public2.jpg)
{width="50%"}

3. Under *Assign roles*, click *Select a role*. Select **Cloud Storage** from the list on the left and choose **Storage Object Viewer**. This role allows anyone to view and list the files in the bucket, but not modify or delete them. You can learn more about other roles in the [IAM roles for Cloud Storage](https://docs.cloud.google.com/storage/docs/access-control/iam-roles) documentation.

![](images/google_cloud_storage/public3.jpg)
{width="50%"}

4. Verify that *New principals* is **allUsers** and *Role* is **Storage Object Viewer**. Click *Save*.

![](images/google_cloud_storage/public4.jpg)
{width="50%"}

5. A confirmation dialog *Are you sure you want to make this resource public?* will appear. Click *Allow Public Access*. All files in your bucket are now publicly readable.

![](images/google_cloud_storage/public5.jpg)
{width="50%"}

{{< callout "warning" >}}
Warning: Anyone on the internet can read and download the files in a public bucket. Only upload data that you intend to share publicly.
{{< /callout >}}

### Setup a CORS configuration

Cross-Origin Resource Sharing (CORS) is a browser security mechanism that allows servers to allow or block reading of data from a different domain. If you plan to access the data from your cloud storage bucket via any browser-based application (i.e. GeoLibre), you must setup a CORS configuration. Without it, browsers block cross-domain requests due to the same-origin policy.

1. Click your bucket name and select the *Configuration* tab. Locate the *Cross-origin resource sharing* option and click *Edit*.

![](images/google_cloud_storage/cors1.png)

2. In the *Edit Cross-Origin Resource Sharing configuration* dialog, check the *Allow cross-origin resource sharing* box and click *Add a configuration*.

![](images/google_cloud_storage/cors2.png)
{width="50%"}

3. Enter **`*`** as the *List of allowed origins* and check the **Head** and **Get** methods. `*` indicates that any website or app can request data from this bucket. If you plan to use the data in a specific web-app, you should enter that URL instead. *Head* allows readers to fetch metadata (used by cloud-native files) and *Get* method allows fetching the data from the file. Click *Save*.

![](images/google_cloud_storage/cors3.png)
{width="50%"}

4. The CORS configuration is now complete. You can now upload data to your bucket which can be read by any app or website.

![](images/google_cloud_storage/cors4.png)

## Setup a Private Bucket

A private bucket can only be accessed by authorized users and applications. To create a private bucket, follow the same steps as in [Create a Public Bucket](#create-a-public-bucket), but keep the *Enforce public access prevention on this bucket* option checked in step 6. This ensures that the data in this bucket can never be made public, even by mistake. Once the bucket is created, follow the steps below to setup private access and CORS configuration.

### Setup Access for a Private Bucket

You may also create private buckets which can only be accessed by authorized users and applications. To access data from private buckets, you will need to supply the credentials with your request. For Google Cloud Storage, there are following methods available:

- **Using the .boto configuration file**: Simple method but it is tied to a specific machine.
- **Using OAuth2 authentication**: Easy to setup and is portable across different machines.
- **Using Service Account Credentials**: Most complex to setup but recommended for use by applications.

We have a detailed setup guide to configure these to use with GDAL/rasterio based tooling. See [GDAL and Google Cloud Storage (GCS)](https://spatialthoughts.com/2024/02/26/gdal-google-cloud-storage/)

In this section, we will outline the steps required for yet another access pattern using [HMAC keys](https://docs.cloud.google.com/storage/docs/authentication/hmackeys) - which offers S3-compatible [XML API](https://docs.cloud.google.com/storage/docs/interoperability) which is supported by many applications. We will specifically focus on the web application [GeoLibre](https://web.geolibre.app/) which is used in many of our courses.

### Configure HMAC Keys for a Private Bucket

In this section, we will create an HMAC key for a service account, give the service account read access to a private bucket, update the CORS configuration and connect to the bucket from GeoLibre.

{{< callout "info" >}}
Note: This section assumes you already have a bucket with *Public access prevention* enforced and a CORS configuration as described in the previous section.
{{< /callout >}}

1. In the Google Cloud Console, go to **Cloud Storage &rarr; Settings** and select the *Interoperability* tab.

![](images/google_cloud_storage/hmac1.jpg)

2. The *Request endpoint* section shows the *Storage URI* `https://storage.googleapis.com`. This is the endpoint that S3-compatible tools must use to reach Google Cloud Storage. Make a note of it. Scroll down to the *Service account HMAC* section and click *+ Create a key for a service account*. A service account is a special account used by applications instead of a person. It is recommended over using your own user account because you can limit its access to just the buckets it needs.

![](images/google_cloud_storage/hmac2.jpg)

3. In the *Create service account* panel, enter **GeoLibre HMAC Access** as the *Service account name*. The *Service account ID* is filled in automatically and the full email address of the service account is shown below it. Copy this email address as we will need it later. Enter **Access GCS private buckets in GeoLibre** as the *Service account description*. Click *Create and close*. We skip the *Permissions* step here, because we will grant access on the bucket itself instead of the whole project.

![](images/google_cloud_storage/hmac3.jpg)
{width="50%"}

4. A *New service account HMAC key* dialog will show the *Access key* and the *Secret*. Copy both and store them in a safe place. As the warning says, the secret cannot be recovered once you close this dialog. Click *Close*.

![](images/google_cloud_storage/hmac4.jpg)
{width="50%"}

{{< callout "warning" >}}
Warning: Anyone with the access key and secret can read your private data. Treat them like a password and never share them in code, notebooks or screenshots. If a key is exposed, deactivate and delete it from the *Interoperability* tab and create a new one. The keys shown in the screenshot here are already deleted.
{{< /callout >}}

### Grant Access to the Bucket

The new service account does not have access to any data yet. We will now give it read-only access to our private bucket.

1. Go to **Cloud Storage &rarr; Buckets** and click the name of your private bucket.

![](images/google_cloud_storage/access1.jpg)

2. In the *Bucket details* page, select the *Permissions* tab.

![](images/google_cloud_storage/access2.jpg)

3. The *Public access* panel confirms that the bucket is *Not public*. Under *Permissions*, click *Grant access*.

![](images/google_cloud_storage/access3.jpg)

4. In the *Grant access* dialog, paste the service account email address in the *New principals* field. Under *Assign roles*, select **Storage Object Viewer** as the *Role*. This role allows the service account to view and list objects in the bucket, but not modify or delete them. You can learn more about other roles in the [IAM roles for Cloud Storage](https://docs.cloud.google.com/storage/docs/access-control/iam-roles) documentation. Click *Save*.

![](images/google_cloud_storage/access4.jpg)
{width="50%"}

{{< callout "info" >}}
Note: Permission changes can take a minute or two to apply.
{{< /callout >}}

### Setup a CORS Configuration

Requests to a private bucket carry extra headers to prove who is making the request. The CORS configuration must allow these headers, otherwise the browser will block the requests.

1. Select the *Configuration* tab of your bucket. Locate *Cross-origin resource sharing* and click the *Edit* (pencil) button next to it.

![](images/google_cloud_storage/private_cors1.jpg)

2. In the *Edit Cross-Origin Resource Sharing configuration* dialog, expand the existing configuration. Keep **`*`** as the *List of allowed origins* and the **Head** and **Get** methods checked. Enter the following in the *List of allowed response headers* field. In Google Cloud Storage, this list controls both the headers the browser can send and the headers it can read. `Content-Range`, `Content-Length` and `ETag` let GeoLibre read parts of large cloud-optimized files, while `Authorization` and the `x-amz-*` headers carry the request signature. You can learn more in the [CORS configuration](https://docs.cloud.google.com/storage/docs/cors-configurations) documentation. Click *Done* and then *Save*.

```
"Content-Range","Content-Length","ETag","Range","Authorization","x-amz-date","x-amz-content-sha256","x-amz-security-token"
```

![](images/google_cloud_storage/private_cors2.jpg)
{width="50%"}

### Connect to the Private Bucket from GeoLibre

1. Open GeoLibre and go to **Settings &rarr; Cloud storage**.

![](images/google_cloud_storage/geolibre1.jpg)

2. In the *Settings* dialog, click *+ Add connection* to create a new S3 connection. Enter **GCS Private Bucket** as the *Name* and keep **Access keys** as the *Credentials*. Paste the HMAC access key in *Access key ID* and the secret in *Secret access key*. Leave *Session token*, *Role to assume* and *External ID* empty. These credentials are stored only in your browser and are never saved in GeoLibre projects.

![](images/google_cloud_storage/geolibre2.jpg)

3. Scroll down and enter your bucket name in *Buckets*. GeoLibre will use this connection only for the buckets listed here. Leave *Region* as **Auto-detect** and enter **`https://storage.googleapis.com`** as the *Endpoint*. Keep *Path-style addressing* unchecked. Click *Test connection*. You will see a *Connected: listed bucket ...* message once the connection works. Click *Save settings*.

![](images/google_cloud_storage/geolibre3.jpg)

4. We can now browse the bucket. Go to **Plugins &rarr; Web services &rarr; S3 browser**.

![](images/google_cloud_storage/geolibre4.jpg)

5. In the *S3 browser* panel, select the **GCS Private Bucket** connection. Enter the bucket path as **`s3://<your-bucket-name>/`** and click *Go*. Note that GeoLibre expects an `s3://` path and not a `gs://` path. The contents of the bucket will be listed. Click *Add* next to the file you want to load.

![](images/google_cloud_storage/geolibre5.jpg)

6. The file will be added as a new layer and displayed on the map. GeoLibre streams the data directly from your private bucket.

![](images/google_cloud_storage/geolibre6.jpg)

----
