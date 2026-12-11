---
uuid: c6a43439-7b9d-4678-804b-ebda6756db60
name: Cyberwatch Detection
type: intake
---

## Overview

Cyberwatch is a vulnerability detection and monitoring solution.

This integration encompasses the detection logs from Cyberwatch Vulnerability Manager.

- **Vendor**: Cyberwatch
- **Supported environment**: On Premise
- **Detection based on**: Alert
- **Supported application or feature**: Vulnerability report

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![cyberwatch_detection_architecture](../../assets/integration/cyberwatch_detection_architecture.png)

## Specification

### Prerequisites

- **Resource**:
    - Self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed
- **Permissions**:
    - Administrator or Root access to the Cyberwatch Vulnerability Manager
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported verbosity level**: Alert / Informational
- **Supported type(s) of structure**: Key-Value

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward Cyberwatch Detection Logs to Sekoia.io

This setup guide will show you how to forward your Cyberwatch logs to Sekoia.io by means of a syslog transport channel.

#### Detailed Procedure:

1. **Prerequisites:**
   - Have an internal log concentrator.

2. **Enable Syslog Forwarding for Cyberwatch:**
   - Once configured, Cyberwatch will send hourly the latest CVEs detected to the remote Syslog server:
     1. Click `Administration`.
     2. Click `External tools`.
     3. Click `Remote Syslog server`.

   - In the Remote Syslog server configuration, provide the address, the port, and the transport to the syslog concentrator.

   <video controls width="100%">
     <source src="../../assets/integration/application/cyberwatch/Cyberwatch.webm" type="video/webm">
   </video>

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

{!_shared_content/operations_center/integrations/generated/c6a43439-7b9d-4678-804b-ebda6756db60_sample.md!}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/detection/generated/suggested_rules_c6a43439-7b9d-4678-804b-ebda6756db60_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/c6a43439-7b9d-4678-804b-ebda6756db60.md!}

## Related articles

- [Configure a remote Syslog server](https://docs.cyberwatch.fr/help/en/administration/remote_syslog_configuration/)