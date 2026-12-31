---
uuid: 016fda46-6c98-4c2d-855e-d3fd74d86cb4
name: Wiz Threat Detections
type: intake
---

## Overview

Wiz Threat Detections delivers real-time, agentless threat monitoring across cloud workloads, containers, and Kubernetes.
It fuses vulnerability scanning, behavioral analytics, and exposure context to pinpoint and prioritize risks.
As a SaaS platform, Wiz integrates with CI/CD pipelines and cloud services for continuous, automated defense.

- **Supported environment**: SaaS
- **Detection based on**: Alerts
- **Supported application or feature**:
    - Threat Detection

## Configure

### Pre-requisite

To setup the integration, you need to have access to `Wiz Console`.

!!! warning "Sensitive data in Wiz events"
    Wiz events can contain sensitive data from your environment. For example, if a password is written in plain text in a Kubernetes manifest, Wiz can include it in the details of a detection. Sekoia collects these details unchanged and stores them with the event.

    - Store passwords, tokens, and keys in a secret manager or in [Kubernetes Secrets](https://kubernetes.io/docs/concepts/configuration/secret/), and reference them in your manifests.
    - Review who can access these events in Sekoia.

### Create Client ID and Client Secret

- Log in the Wiz console
- Go to `Settings` > `Service Accounts`
- Type a name for the new service account. e.g: [Sekoia.io](http://Sekoia.io) Integration
- Select next permissions:
    - `read:detection`
    - `read:cloud_events_cloud`
    - `read:cloud_events_sensor`
    - `read:security_scans`
- Click `Add Service Account`
- Copy the Client ID and the Client Secret

### Create the intake

Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format **Wiz Threat Detections**.

{!_shared_content/operations_center/integrations/generated/016fda46-6c98-4c2d-855e-d3fd74d86cb4_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_016fda46-6c98-4c2d-855e-d3fd74d86cb4_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/016fda46-6c98-4c2d-855e-d3fd74d86cb4.md!}
