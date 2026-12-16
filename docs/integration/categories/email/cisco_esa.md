---
uuid: 2ee6048e-8322-4575-8e47-1574946412b6
name: Cisco Email Security Appliance
type: intake
---

## Overview

Cisco Email Security Appliance (ESA) is an email gateway appliance that provides protection against spam, malware, viruses, and other email threats.

- **Vendor**: Cisco
- **Supported environment**: On Premise
- **Version compatibility**: from 14.X to 16.X
- **Detection based on**: Telemetry
- **Supported application or feature**: Email threat protection

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![cisco_esa_architecture](../../assets/integration/cisco_esa_architecture.png)

## Specification

### Prerequisites

- **Resource**:
    - Self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed
- **Permissions**:
    - Administrator or Root access to the Cisco Email Security Appliance
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: CEF
- **Supported verbosity level**: Informational

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward Cisco Email Security Appliance Logs to Sekoia.io

This setup guide will show you how to provide an integration between Cisco Email Security Appliance events and Sekoia.io.

#### Detailed Procedure:

1. **Enable Syslog Forwarding:**
   - Log in to your Cisco appliance
   - Go to `System Administration > Log Subscriptions`
   - In `Add Log Subscription`, select `Consolidated Event Logs` as the log type
   - Select the fields that you want in the consolidated event logs
   - In `Retrieval Method`, check `Syslog Push` and fill the form with the IP address and the port of your log concentrator
   - Submit and commit your changes

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

{% include "../../.gitbook/includes/intakes/2ee6048e-8322-4575-8e47-1574946412b6_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_2ee6048e-8322-4575-8e47-1574946412b6.md" %}

{% include "../../.gitbook/includes/intakes/2ee6048e-8322-4575-8e47-1574946412b6.md" %}

## Related articles

- [Single Log Line (SLL)](https://docs.ces.cisco.com/docs/single-log-line-sll)