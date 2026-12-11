---
uuid: 226573e7-3969-4e31-bb3a-0846760b35b9
name: Microsoft Active Directory User
type: asset
---

## Overview

Microsoft Active Directory (AD) is a directory service developed by Microsoft for Windows domain networks. It provides central authentication and authorization for users, computers, and other resources in an on-premise environment. Integrating Active Directory with Sekoia.io allows for the synchronization of users to enhance security analysis and alert context.

- **Vendor**: Microsoft
- **Product**: Microsoft Active Directory
- **Supported environment**: On-premise

## Configure

### Choose how the connector runs

This connector can run in two ways:

- **Cloud**: Sekoia.io connects to your Active Directory server over LDAPS. Your server must accept inbound connections from the Sekoia.io IP addresses of your region.
- **On premise**: a [local runner](https://docs.sekoia.com/sekoia-solutions/defend/automate/playbooks-on-premises) installed in your environment runs the connector and connects to your Active Directory server from inside your network. No inbound access from Sekoia.io is required. The local runner must belong to the same community as the asset connector, and that community must have a Reveal subscription.

### Prerequisites

To connect your on-premise Active Directory to Sekoia.io, ensure the following requirements are met:

1. `Service Account`: A dedicated service account with read-only permissions.

    {% hint style="success" %}
    **Recommended: Create a least-privilege account**

    Instead of using an admin account, create a dedicated service account with minimal permissions:

    1. Open **Active Directory Users and Computers**
    2. Create a new user account (e.g., `svc-sekoia-sync`)
    3. Right-click on the OU containing your users → **Delegate Control**
    4. Add the service account and select **Read all user information**
    5. Apply to the relevant OUs containing users

    This account only needs:

    - Read permissions on the Users container (or specific OUs)
    - Read All Properties on User objects
    - No write, delete, or modify permissions
    {% endhint %}

2. `Network Connectivity`: The connector reaches your Active Directory server over **LDAPS (port 636)**.

    - **On premise**: the host of the local runner must reach your Active Directory server on TCP/636. No inbound rule is needed for Sekoia.io.
    - **Cloud**: the connection comes **from Sekoia.io to your Active Directory server**. Allow inbound TCP/636 to your AD server from the Sekoia.io source IP addresses for your region:

    | Region                      | Source IP address list                                                             |
    |-----------------------------|------------------------------------------------------------------------------------|
    | FRA1 (France)               | [https://api.sekoia.io/outgoing-ips](https://api.sekoia.io/outgoing-ips)           |
    | FRA2 (France SecNumCloud)   | [https://api.fra2.sekoia.io/outgoing-ips](https://api.fra2.sekoia.io/outgoing-ips) |
    | MCO1 (Monaco)               | [https://api.mco1.sekoia.io/outgoing-ips](https://api.mco1.sekoia.io/outgoing-ips) |
    | UAE1 (United Arab Emirates) | [https://api.uae1.sekoia.io/outgoing-ips](https://api.uae1.sekoia.io/outgoing-ips) |
    | USA1 (United States)        | [https://api.usa1.sekoia.io/outgoing-ips](https://api.usa1.sekoia.io/outgoing-ips) |
    | SGP1 (Singapore)            | [https://api.sgp1.sekoia.io/outgoing-ips](https://api.sgp1.sekoia.io/outgoing-ips) |

    {% hint style="info" %}
    These IP addresses are published per region and may change. Sekoia.io provides at least two weeks' advance notice of any change. For details, see [Outgoing IP addresses](https://docs.sekoia.com/faq-and-troubleshooting#outgoing-ip-addresses-for-playbooks-runs-and-connectors).
    {% endhint %}


### Create connector configuration

This connector utilizes the LDAPS (LDAP over SSL/TLS) protocol to ensure that your credentials and directory data remain encrypted during transit.

A key requirement for this configuration is the Base DN, which defines the starting point for the directory search.

- `Base DN`: This identifies the specific container or domain level where the connector starts looking for users.
      
  Example: `OU=Users,DC=company,DC=com`

{% hint style="warning" %}
Ensure that the account used has a password that does not expire, or remember to update the connector settings in Sekoia.io whenever the password is changed, otherwise the synchronization will fail.
{% endhint %}

### Create your asset

To start getting your Microsoft Active Directory users into Sekoia.io, you need to create an asset connector on the [Assets page](https://app.sekoia.io/assets). To do so, follow these steps:

1. Click the **Asset connectors** button to create a new connector.

    ![Asset connectors button highlighted](../../assets/operation_center/asset_connectors/user/common/create_asset_connector_button.png)

2. Click the **+ New connector** button.
    
    ![New connector button highlighted](../../assets/operation_center/asset_connectors/user/common/create_asset_connector_1.png)

3. Choose **Fetch user assets from Microsoft Active Directory**, give it a name, and fill the required fields:

    ![Microsoft Active Directory User connector configuration form](../../assets/operation_center/asset_connectors/user/microsoft/active_directory/connector_in_catalogue.png)

4. Enter the following information:

      - **Servername**: The FQDN (Fully Qualified Domain Name) or static IP address of your Active Directory server
      - **Admin Username**: The username of the account used for the bind.
      - **Admin Password**: The password associated with the account.

5. In **How do you want to execute this action**, select **Cloud** or **On premise**. For **On premise**, select the local runner in **Using which local runner?**. This choice is displayed only when local runners are available for your community.

6. In **Cloud** mode, test the connection by clicking the **Test connector** button. An on premise connector cannot be tested from Sekoia.io.

    ![Connector test result and Create asset connector button highlighted](../../assets/operation_center/asset_connectors/user/microsoft/active_directory/test_connection.png)

7. Click the **Create asset connector** button.

{% hint style="info" %}
**On premise synchronization**

An on premise connector runs through the local runner once a day, on a schedule managed by Sekoia.io. Large directories may take several hours to sync; progress is visible on the connector page.
{% endhint %}

{% include "../../.gitbook/includes/asset_connectors/microsoft-ad_user.md" %}

## Related articles
- [Microsoft: What is Active Directory](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview)
- [LDAP Query Basics](https://learn.microsoft.com/en-us/previous-versions/windows/desktop/ldap/lightweight-directory-access-protocol-ldap-api)
