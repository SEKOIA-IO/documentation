---
uuid: 7a12aa3b-ec73-4ebb-8fb3-f7c543fd84a5
name: Pulse Connect Secure
type: intake
---

## Overview

Pulse Connect Secure is an SSL VPN solution for remote and mobile users.

- **Vendor**: Pulse Secure
- **Supported environment**: On Premise
- **Version compatibility, if applicable**:
- **Detection based on**: VPN Logs
- **Supported application or feature**: SSL VPN

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)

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
    - Administrator rights on the Pulse Connect Secure system
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: WELF log format
- **Supported verbosity level**: Emergency / Alert / Critical / Error / Warning / Notice / Informational / Debug

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward Pulse Connect Secure Logs to Sekoia.io

This setup guide will show you how to forward your Pulse Connect Secure logs to Sekoia.io by means of a syslog transport channel.

#### Detailed Procedure:

1. **Rsyslog Configuration:**
   - As of now, the main solution to collect Pulse Secure Connect logs leverages the Rsyslog recipe along with the WELF log format offered by Pulse Secure.

2. **Pulse Connect Secure Configuration:**
   - Please refer to the documentation of Pulse Secure Connect to forward events to your syslog concentrator.

3. **Forward Logs to Sekoia.io:**
   - The reader can consult the [Syslog Forwarding](../../ingestion_methods/syslog/sekoiaio_forwarder.md) documentation to forward these logs to Sekoia.io.

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

{% include "../../.gitbook/includes/intakes/7a12aa3b-ec73-4ebb-8fb3-f7c543fd84a5_sample.md" %}

## Detection section

{% include "../../.gitbook/includes/intakes/7a12aa3b-ec73-4ebb-8fb3-f7c543fd84a5.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_7a12aa3b-ec73-4ebb-8fb3-f7c543fd84a5.md" %}

## Related articles

- [Pulse Secure Documentation](https://www.pulsesecure.net/techpubs/)