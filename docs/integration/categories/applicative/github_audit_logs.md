---
uuid: 80de6ccb-7246-40de-bcbb-bc830118c1f9
name: Github Audit Logs
type: intake
---

## Overview
- **Vendor**: Microsoft
- **Supported environment**: SaaS
- **Detection based on**: Audit
- **Supported application or feature**: Application Logs

Github audit logs represents activities on your Github organization.

This setup guide describes how to forward audit logs from Github to Sekoia.io.



## Configure

### Prerequisites

- Your organization must use GitHub Enterprise Cloud to [get access to audit log API](https://docs.github.com/en/enterprise-cloud@latest/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization#using-the-audit-log-api)
- You must be Administrator of the organization. There are two options on how to configure connector:
    * [With Github API Key](#creating-the-github-api-key)
    * [With Github PEM file](#create-the-github-pem-file)

### Creating the Github API key

To create an API key on [Github](https://github.com/):

1. On the top right corner, click on your profile picture then on `Settings`.

    ![Personal settings](../../assets/instructions/github_audit_logs/personal_settings.png)

2. On the Developer Settings, create a Personal access token (classic) with read access to the audit_logs.

    ![Developer settings](../../assets/instructions/github_audit_logs/developer_settings.png)

    ![Personal tokens](../../assets/instructions/github_audit_logs/personal_tokens.png)

    ![Generate new token](../../assets/instructions/github_audit_logs/generate_new_token.png)

    ![Generate new token](../../assets/instructions/github_audit_logs/generate_new_token.png)

3. Validate the configuration and save the token for the configuration of the connector.


### Create the Github PEM file

1. On the top right corner, click on your profile picture then on `Organizations`.

    ![Users organizations](../../assets/instructions/github_audit_logs/users_organizations.png)

2. Select organization you want to create PEM file for:

    ![Select organization](../../assets/instructions/github_audit_logs/select_organization.png)

3. Scroll to `Developer settings` and select `Github apps`:

    ![Org developer settings](../../assets/instructions/github_audit_logs/github_apps.png)

4. Click on edit `Github app`:

    ![Edit Github app](../../assets/instructions/github_audit_logs/edit_github_app.png)

    * Make sure you have all necessary rights (#1)
    * After that click on edit (#2)

5. Go to `Credentials` section:

    ![Credentials](../../assets/instructions/github_audit_logs/credentials_section.png)

6. Select the `Key pairs` tab and click on `New key`:

    ![Private keys](../../assets/instructions/github_audit_logs/generate_private_key.png)

7. Follow all necessary instructions and save PEM file for the configuration of the connector.

8. Go to the `General` section and copy `App ID` for the configuration of the connector.

    ![App ID](../../assets/instructions/github_audit_logs/app_id.png)

9. As a result you should have `App ID` and `PEM file` for the configuration of the connector.

### Create the intake in Sekoia.io

1. Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format `Github  audit logs`.
2. Edit the intake configuration with the Github organization and the APIkey.

{% include "../../.gitbook/includes/intakes/80de6ccb-7246-40de-bcbb-bc830118c1f9_sample.md" %}


{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_80de6ccb-7246-40de-bcbb-bc830118c1f9.md" %}
{% include "../../.gitbook/includes/intakes/80de6ccb-7246-40de-bcbb-bc830118c1f9.md" %}
