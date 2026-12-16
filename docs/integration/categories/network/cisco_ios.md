---
uuid: 700f332f-d515-4bc5-8a62-49fa5f2c9206
name: Cisco IOS
type: intake
---

## Overview

Cisco IOS is a network operating system for Cisco ASR routers and Cisco Catalyst switches.

- **Vendor**: Cisco
- **Supported environment**: On Premise
- **Version compatibility**: 15.5 (Latest version as of now)
- **Detection based on**: Telemetry
- **Supported application or feature**: Network management and operation

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![cisco_ios_architecture](../../assets/integration/cisco_ios_architecture.png)

## Specification

### Prerequisites


- **Resource**:
    - Self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed
- **Permissions**:
    - Administrator or Root access to the Cisco IOS device
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: Plain text
- **Supported verbosity level**: Informational

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward Cisco IOS Logs to Sekoia.io

This setup guide will show you how to provide an integration between Cisco IOS events and Sekoia.io.

**Enable Syslog Forwarding:**
- Log on your Cisco appliance.
- Follow [this guide](https://www.cisco.com/c/en/us/td/docs/routers/access/wireless/software/guide/SysMsgLogging.html#wp1055038) to enable syslog forwarding to a managed syslog forwarder.

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

{% include "../../.gitbook/includes/intakes/700f332f-d515-4bc5-8a62-49fa5f2c9206_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_700f332f-d515-4bc5-8a62-49fa5f2c9206.md" %}

{% include "../../.gitbook/includes/intakes/700f332f-d515-4bc5-8a62-49fa5f2c9206.md" %}

## Related articles

- [Cisco System Message Logging](https://www.cisco.com/c/en/us/td/docs/routers/access/wireless/software/guide/SysMsgLogging.html)