---
uuid: 13159f29-0a58-49bb-98ae-78e02852e1b3
name: EasyVista Devices
type: asset
---

_**[Reveal module](https://docs.sekoia.com/reveal/overview)**  — This feature requires the Reveal add-on module._

## Overview

EasyVista Service Manager is an IT service management (ITSM) platform. Its asset inventory (configuration management) lists the hardware managed by the organization, such as servers and workstations, with their owner, department, location and catalog model. This setup guide shows how to forward the devices of the EasyVista asset inventory to Sekoia.io.

- **Vendor**: EasyVista
- **Product**: EasyVista Service Manager
- **Supported environment**: Cloud, On Premise

The asset connector calls `GET /api/v1/{account}/assets` on the EasyVista REST API, paginates through the inventory, and transforms each asset into an OCSF Device Inventory Info object.

{% hint style="info" %}
- The inventory also holds assets that are not devices, such as licenses and contracts: only the assets with a network identifier usable as a hostname are collected.
- Removed or recycled assets are skipped.
- Each cycle lists the whole inventory and sends only the devices that are new or changed since the previous cycle.
{% endhint %}

## Configure

### Prerequisites

- An EasyVista Service Manager server reachable over HTTPS from Sekoia.io.
- An EasyVista user dedicated to Sekoia.io, with a user profile allowed to call the `GET /assets` route of the REST API.
- EV Service Manager 2023.1 or later to use an access token (recommended). Older versions can use Basic authentication.

### Create a REST API profile

Follow the EasyVista [user profile procedure](https://docs.easyvista.com/docs/profile) to create a profile that can only read the assets:

1. Sign in with an account allowed to manage user profiles.
2. Open `Administration` > `Access Management` > `User Profiles`.
3. Create a dedicated profile, or duplicate an existing one, and open its form.
4. Enable the `REST API` option.
5. Click the tools icon next to `REST API` to open the API permissions screen.
6. Select the `assets` route and enable the `GET` method.
7. Save the permissions and the profile.

{% hint style="info" %}
If you also use the EasyVista Service Manager playbook actions with the same account, add the routes and methods these actions need to the profile.
{% endhint %}

### Assign the profile to a dedicated user

Follow the EasyVista [employee access management procedure](https://docs.easyvista.com/docs/employee):

1. Open `Administration` > `Access Management` > `Employees`.
2. Select the user dedicated to Sekoia.io. To create a user that is not managed by LDAP or SSO, click `+ New`.
3. Run the `Update Profile` wizard and assign the REST API profile created above.
4. Save the changes.
5. To use Basic authentication, check the login of the user and set its password with the `Change Password` wizard.

### Generate an access token

Follow the EasyVista [access token procedure](https://docs.easyvista.com/docs/access-tokens). The user who generates the token must have access to the token management menu.

1. Open `Administration` > `Access Management` > `Access Tokens`.
2. Click `+ New`.
3. Enter a name, such as `Sekoia.io asset connector`, and select the user dedicated to Sekoia.io.
4. Click `Generate` and store the value in a safe place: it is copied to the clipboard.

{% hint style="warning" %}
- The token is displayed only once upon creation. If it is lost, generate a new one.
- If the token has an expiry date, replace it in Sekoia.io before it expires. A revoked token must also be replaced.
{% endhint %}

### Find the server URL and the account number

The EasyVista REST API URLs follow the format `https://{server}/api/v1/{account}/{resource}`. Ask your EasyVista administrator for:

- the **server**: the HTTPS protocol and host of the EasyVista server, without any path (e.g., `https://easyvista.example.com`);
- the **account**: the EasyVista account number (e.g., `50004`), with its leading zeros. It is neither the login of the user nor a Microsoft Entra tenant ID.

### Create your asset connector

To start getting your EasyVista devices into Sekoia.io, you need to create an asset connector on the [Assets page](https://app.sekoia.io/assets). To do so, follow these steps:

1. Click the **Asset connectors** button to create a new connector.

    ![Asset connectors button highlighted](../../assets/operation_center/asset_connectors/device/common/create_asset_connector_button.png)

2. Click the **+ New connector** button.

    ![New connector button highlighted](../../assets/operation_center/asset_connectors/device/common/create_asset_connector_1.png)

3. Choose **EasyVista Devices**, give it a name, and fill the fields of the account:

    - `base_url`: the URL of the EasyVista server, without `/api/v1` or any other path (e.g., `https://easyvista.example.com`).
    - `tenant_id`: the EasyVista account number, including any leading zeros.
    - `use_token`: keep it enabled to use an access token (recommended), disable it to use Basic authentication.
    - `token`: the access token generated above, without the `Bearer` prefix. Required when `use_token` is enabled.
    - `username` and `password`: the credentials of the user dedicated to Sekoia.io. Required when `use_token` is disabled.
    - `verify_ssl`: keep it enabled to verify the TLS certificate of the server. HTTPS is mandatory even when it is disabled.

4. Optionally, fill the `search` field of the connector with an EasyVista search expression to restrict the collected assets (e.g., `CATALOG_ID:3544,3545`).

5. Test the connection by clicking the **Test connector** button. The test reads one asset with `GET /assets`.

6. Click the **Create asset connector** button.

{% include "../../.gitbook/includes/asset_connectors/easyvista-service-manager_device.md" %}

## Related articles

- [EasyVista REST API documentation](https://docs.easyvista.com/docs/webservice-rest)
- [EasyVista Service Manager playbook actions](../../action_library/collaboration_tools/easyvista-service-manager.md)
