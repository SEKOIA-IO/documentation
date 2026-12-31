---
uuid: 629e2397-dfc0-403a-a5a9-cbe5b1fb3824
name: Google Workspace Device
type: asset
---

_**[Reveal module](https://docs.sekoia.com/reveal/overview)**  — This feature requires the Reveal add-on module._

## Overview

Google Workspace is Google's suite of productivity and collaboration applications. It keeps an inventory of the devices its users sign in from, with their operating system, owner and security state.

This asset connector collects the devices of a Google Workspace domain, and the users of each device, with the Cloud Identity API.

- **Vendor**: Google
- **Product**: Google Workspace
- **Supported environment**: Cloud

### Collection

The connector runs once a day. Each run lists the devices assigned to users of the domain and sends to Sekoia.io only the devices that are new or changed since the previous run. A device that synced with Google since the previous run is sent again, as its last seen date changed.

{% hint style="info" %}
- Company-owned devices that were imported in the Google Workspace inventory but are not assigned to a user are not collected.
- Only devices with a hostname are collected. Google may not report one, for mobile devices in particular.
- Devices removed from Google Workspace are not removed from Sekoia.io.
{% endhint %}

## Configure

### Prerequisites

- Administrator access to the Google Cloud console and to the Google Workspace Admin console
- A Google Workspace administrator account allowed to read devices

### Create a dedicated service account

1. In the Google Cloud console, create or select a project.
2. Under *APIs & Services* > *Library*, select the *Cloud Identity API* and click *Enable*.
3. Under *IAM & Admin* > *Service Accounts*, click *Create Service Account*, specify its details and click *Done*.
4. Select the service account, open the **Keys** tab, click **Add key** > **Create new key**, select **JSON** and click **Create**. Keep the downloaded file: its content is the credentials of the connector.

{% hint style="success" %}
The service account used by the [Google Workspace Users asset connector](../user/google_workspace_user.md) can be reused. In that case, enable the *Cloud Identity API* in its project and add the scope below to its existing domain-wide delegation.
{% endhint %}

### Grant domain-wide delegation

1. In the Google Cloud console, open the service account, expand *Advanced settings* and copy its *Client ID*.
2. Sign in to the Google Workspace Admin console with a **super administrator** account.
3. Go to *Security* > *Access and data control* > *API controls* and click *Manage Domain Wide Delegation*.
4. Click *Add new* (or edit the existing entry of the service account), paste the client ID and enter the following OAuth scope:
    - `https://www.googleapis.com/auth/cloud-identity.devices.readonly`: read devices and their users
5. Click *Authorize*.

{% hint style="warning" %}
The OAuth scopes of a domain-wide delegation entry replace the previous ones. When you edit an existing entry, keep the scopes it already has.
{% endhint %}

For more details, read [Create a service account](https://developers.google.com/workspace/guides/create-credentials#service-account) and [Set up the Devices API](https://cloud.google.com/identity/docs/how-to/setup-devices).

### Create your asset

To start getting your Google Workspace devices into Sekoia.io, you need to create an asset connector on the [Assets page](https://app.sekoia.io/assets). To do so, follow these steps:

1. Click the **Asset connectors** button to create a new connector.

    ![Asset connectors button highlighted](../../assets/operation_center/asset_connectors/user/common/create_asset_connector_button.png)

2. Click the **+ New connector** button.

    ![New connector button highlighted](../../assets/operation_center/asset_connectors/user/common/create_asset_connector_1.png)

3. Choose **Google Workspace Devices**, give it a name, and fill the required fields:
   - **Credentials**: the content of the JSON key file of the service account
   - **Admin mail**: the email of the Google Workspace administrator the service account acts as

4. Test the connection by clicking the **Test connector** button.

    {% hint style="info" %}
    The test checks the service account key only. Domain-wide delegation, the OAuth scope and the admin mail are checked at the first collection: failures are reported in the connector logs.
    {% endhint %}

5. Click the **Create asset connector** button.

{% include "../../.gitbook/includes/asset_connectors/google_device.md" %}

## Further Reading
- [Cloud Identity API: Devices](https://cloud.google.com/identity/docs/reference/rest/v1/devices)
- [Cloud Identity API: Device users](https://cloud.google.com/identity/docs/reference/rest/v1/devices.deviceUsers)
