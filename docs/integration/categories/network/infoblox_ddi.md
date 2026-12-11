---
uuid: 864ade96-a96d-4a0e-ab3d-b7cb7b7db618
name: Infoblox DDI
type: intake
---

## Overview

Infoblox DNS, DHCP, and IP address management (DDI) enables customers to control and automate their network. It performs both of the main DNS server roles, acting as an authoritative name server for domains, and acting as a recursive resolver in the network.

- **Vendor**: Infoblox
- **Supported environment**: On Premise
- **Version compatibility, if applicable**:
- **Detection based on**: Network Telemetry
- **Supported application or feature**: DNS, DHCP, IP Address Management

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![infoblox_ddi_architecture](../../assets/integration/infoblox_ddi_architecture.png)

## Specification

### Prerequisites

- **Resource**:
    - Self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed
- **Permissions**:
    - Administrator rights on the Infoblox NIOS appliance
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: Plain Text
- **Supported verbosity level**: Informational

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward Infoblox DDI Logs to Sekoia.io

This setup guide will show you how to forward your Infoblox DDI logs to Sekoia.io by means of a syslog transport channel.

#### Detailed Procedure:

1. **Prerequisites:**
   - An internal syslog concentrator is required to collect and forward events to Sekoia.io.

2. **Enable Syslog Forwarding:**
   - Log on your NIOS appliance and follow [this guide](https://docs.infoblox.com/space/nios90/1380844672/Specifying+Syslog+Servers) to enable syslog forwarding.

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

{% include "../../.gitbook/includes/intakes/864ade96-a96d-4a0e-ab3d-b7cb7b7db618_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_864ade96-a96d-4a0e-ab3d-b7cb7b7db618.md" %}

{% include "../../.gitbook/includes/intakes/864ade96-a96d-4a0e-ab3d-b7cb7b7db618.md" %}

## Related articles

- [Using a Syslog Server with Infoblox](https://docs.infoblox.com/space/nios90/1380844672/Specifying+Syslog+Servers)
