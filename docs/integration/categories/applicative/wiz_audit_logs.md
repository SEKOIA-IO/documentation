---
uuid: 7f89b1b9-de7f-4e2c-bcef-4d7ddfc91d31
name: Wiz Audit Logs
type: intake
---

## Overview

Wiz Audit Logs capture and centralize user activities, API calls, and resource changes across your cloud environments in real time.

They deliver immutable, context-rich log trails for forensic investigations, compliance reporting, and anomaly detection.

- **Supported environment**: SaaS
- **Detection based on**: Audit
- **Supported application or feature**:
    - Audit Logs

## Configure

### Pre-requisite

To setup the integration, you need to have access to `Wiz Console`.

### Create Client ID and Client Secret

- Log in the Wiz console
- Go to `Settings` > `Service Accounts`
- Type a name for the new service account. e.g: [Sekoia.io](http://Sekoia.io) Integration
- Select `admin:audit` permission
- Click `Add Service Account`
- Copy the Client ID and the Client Secret

### Create the intake

Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format **Wiz Audit Logs**.

{% include "../../.gitbook/includes/intakes/7f89b1b9-de7f-4e2c-bcef-4d7ddfc91d31_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_7f89b1b9-de7f-4e2c-bcef-4d7ddfc91d31.md" %}

{% include "../../.gitbook/includes/intakes/7f89b1b9-de7f-4e2c-bcef-4d7ddfc91d31.md" %}
