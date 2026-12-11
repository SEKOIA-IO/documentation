---
uuid: 2259adc3-9d93-4150-9c1c-46804e636084
name: FortiWeb
type: intake
---

## Overview

This documentation details one way to collect and send FortiWeb logs to Sekoia.io: from the FortiWeb machine to an internal syslog concentrator, then forwarded to Sekoia.io.

- **Vendor**: Fortinet
- **Supported environment**: On Premise
- **Version compatibility, if applicable**:
- **Detection based on**: Network Telemetry
- **Supported application or feature**: WAF

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![fortinet_fortiweb_architecture](../../assets/integration/fortinet_fortiweb_architecture.png)

{% hint style="info" %}
This will not be detailed in this documentation, but logs can also be sent directly to Sekoia.io over HTTPS using the Sekoia.io Endpoint Agent and the "Collect logs in files" method. This provides an alternative to the specified syslog collection method and may be preferable in certain environments.
{% endhint %}

## Specification

### Prerequisites

- **Resource**:
    - Self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed
- **Permissions**:
    - Administrator rights on the FortiWeb (read & write permission)
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: Key-Value
- **Supported verbosity level**: Informational

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward FortiWeb Logs to Sekoia.io

This setup guide will show you how to forward your FortiWeb logs to Sekoia.io by means of a syslog transport channel.

#### Detailed Procedure:

1. **FortiWeb Logs:**
    - On FortiWeb appliances, most of the important hardware and software activities that are relevant for security detection and analysis are logged into three files:
      - Traffic: Displays traffic flow information, such as HTTP/HTTPS requests and responses.
      - Event: Displays administrative events, such as downloading a backup copy of the configuration, and hardware failures.
      - Attack: Displays attack and intrusion attempt events.

2. **Transport to the Concentrator:**

    - **Prerequisites:**
      - Administrator rights on the FortiWeb (read & write permission)
      - Traffic towards the syslog concentrator must be open on `UDP 514`

    - **Configure FortiWeb:**

      **Enable logging via trigger mechanism:**

      1. Go to `Log&Report > Log Config > Other Log Settings`.
      2. Tick the boxes: Enable Attack Log / Enable Traffic Log / Enable Event Log.

      **Configure Syslog Policies:**

      1. Go to `Log&Report > Log Policy > Syslog Policy`.
      2. Click `Create New`.
      3. In `IP Address`, enter the address of the remote Syslog server.
      4. In `Port`, enter the listening port number of the Syslog server. The default is 514.
      5. Click `OK`.

      **Configure Log Destinations:**

      1. Go to `Log&Report > Log Config > Global Log Settings`.
      2. Tick the syslog box.
      3. Select the relevant Syslog Policy, Log Level, and Facility.
      4. Click `Apply`.

      For more information, please refer to the official documentation of [FortiWeb](https://docs.fortinet.com/document/fortiweb/6.1.1/administration-guide/303842/logging).

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{!_shared_content/operations_center/integrations/generated/2259adc3-9d93-4150-9c1c-46804e636084_sample.md!}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/detection/generated/suggested_rules_2259adc3-9d93-4150-9c1c-46804e636084_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/2259adc3-9d93-4150-9c1c-46804e636084.md!}

## Related articles

- [Configuring a remote Syslog server for FortiWeb](https://docs.fortinet.com/document/fortiweb/6.1.1/administration-guide/303842/logging)