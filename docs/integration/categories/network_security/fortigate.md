---
uuid: 5702ae4e-7d8a-455f-a47b-ef64dd87c981
name: Fortigate
type: intake
---

## Overview

The range of Fortigate firewalls is a complete appliance solution whose security functions are highly developed. The firewalls run on the FortiOS operating system.

- **Vendor**: Fortinet
- **Supported environment**: On Premise, Cloud
- **Version compatibility, if applicable**:
- **Detection based on**: Security Alerts / Network Telemetry
- **Supported application or feature**: Traffic, Web, URL Filtering, VPN

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![fortinet_fortigate_architecture](../../assets/integration/fortinet_fortigate_architecture.png)

## Specification

### Prerequisites

- **Resource**:
    - Self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed
- **Permissions**:
    - Administrator rights on the Fortigate
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: Standard, CSV, CEF (Common Event Format)
- **Supported verbosity level**: Alert

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward Fortigate Logs to Sekoia.io

This setup guide will show you how to forward your Fortigate logs to Sekoia.io by means of a syslog transport channel.

#### Detailed Procedure:

1. **Fortigate Logs:**
    - On Fortigate appliances, most of the important hardware and software activities that are relevant for security detection and analysis are logged into three files:
      - Traffic: Local out traffic, Denied traffic, Allowed traffic
      - Web
      - URL Filtering
      - VPN

2. **Transport to the Concentrator:**

    - **Prerequisites:**
      - Administrator rights on the Fortigate
      - Traffic towards the syslog concentrator must be open on `TCP/514`

    - **Configure Fortigate:**
      - The first step is to configure Fortigate to log the awaited traffic.
      - You can configure FortiOS to send log messages to remote syslog servers in standard, CSV, or CEF (Common Event Format) format. These three formats are accepted by the Sekoia.io intake.
      - To enable syslog, log into the CLI and enter the following commands. Replace the IP address and port with your syslog forwarder values:

        ```bash
        config log syslogd setting
        set status enable
        set port [syslog forwarder port]
        set mode reliable
        set server [IP address of syslog forwarder]
        set facility user
        set format rfc5424
        end
        ```

      - Most FortiGate features are enabled for logging by default. Ensure they are enabled by executing the following command:

        ```bash
        show full-configuration
        ```

      - Make sure the Traffic, Web, and URL Filtering features are enabled for logging with the following commands:

        ```bash
        config log syslogd filter
        set forward-traffic enable
        set local-traffic enable
        set multicast-traffic enable
        set vpn enable
        set web enable
        set url-filter enable
        end
        ```

      {% hint style="warning" %}
      With some Fortigate appliances, it may not be possible to do the above configuration through the command line. An alternative method is to use the graphical interface and go to the `Log Settings` menu. From there you can choose every logging option within `Event Logging` and `Local Traffic Log` except for the `Denied` options.

      To open the CLI console from the GUI, click the `>_` icon in the top-right corner, then run the CLI commands from this guide.
      {% endhint %}

      - To use the CEF format, use the following commands:

        ```bash
        config log syslogd setting
        set format cef
        end
        ```

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{!_shared_content/operations_center/integrations/generated/5702ae4e-7d8a-455f-a47b-ef64dd87c981_sample.md!}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/detection/generated/suggested_rules_5702ae4e-7d8a-455f-a47b-ef64dd87c981_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/5702ae4e-7d8a-455f-a47b-ef64dd87c981.md!}

## Related articles

- [Configuring a remote Syslog server for Fortigate](https://support.fortinet.com/)