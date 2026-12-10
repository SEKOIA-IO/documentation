---
uuid: e54b4831-4d56-4270-962d-4943b16230d9
name: Wiz Cloud Configuration Findings
type: intake
---

## Overview

Wiz Cloud Configuration Findings detect insecure settings and policy violations across your cloud environments, mapping each issue to severity and compliance frameworks.

They deliver prioritized, actionable remediation guidance to ensure secure, standards-aligned configurations.

- **Supported environment**: SaaS
- **Detection based on**: Alerts
- **Supported application or feature**:
    - Cloud Configuration Findings

## Configure

### Pre-requisite

To setup the integration, you need to have access to `Wiz Console`.

### Create Client ID and Client Secret

- Log in the Wiz console
- Go to `Settings` > `Service Accounts`
- Type a name for the new service account. e.g: [Sekoia.io](http://Sekoia.io) Integration
- Select `read:cloud_configuration` permission
- Click `Add Service Account`
- Copy the Client ID and the Client Secret

### Create the intake

Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format **Wiz Cloud Configuration Findings**.

{!_shared_content/operations_center/integrations/generated/e54b4831-4d56-4270-962d-4943b16230d9_sample.md!}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/detection/generated/suggested_rules_e54b4831-4d56-4270-962d-4943b16230d9_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/e54b4831-4d56-4270-962d-4943b16230d9.md!}
