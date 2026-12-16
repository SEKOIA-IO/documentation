---
uuid: ab25af2e-4916-40ba-955c-34d2301c1f51
name: NGINX
type: intake
---

## Overview

NGINX is an HTTP and reverse proxy server, a mail proxy server, and a generic TCP/UDP proxy server. It has a lot of features and because it is located between your application and your clients, it can give you a lot of information about either of them.

- **Vendor**: F5
- **Supported environment**: On Premise
- **Version compatibility, if applicable**:
- **Detection based on**: Network Telemetry
- **Supported application or feature**: Access and Error logs

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![nginx_architecture](../../assets/integration/nginx_architecture.png)

## Specification

### Prerequisites

- **Resource**:
    - Self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed
- **Permissions**:
    - Administrator or Root access to the NGINX server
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

- **Default Log Location**:
    - Access: `/var/log/nginx/access.log`
    - Error: `/var/log/nginx/error.log`

## Step-by-Step Configuration Procedure

This setup guide will show you how to forward your NGINX logs to Sekoia.io by means of a syslog transport channel.

### Instructions on the 3rd Party Solution

#### Forward NGINX Logs to a syslog forwarder

To configure NGINX to forward logs to an IP with syslog and the UDP protocol, please add these lines in `/etc/nginx/nginx.conf`:

```
access_log syslog:server=REMOTE_SERVER_IP:LISTENING_PORT_UDP,tag=nginx;
error_log syslog:server=REMOTE_SERVER_IP:LISTENING_PORT_UDP,tag=nginx;
```

{% hint style="info" %}
Please replace `REMOTE_SERVER_IP` by you syslog forwarder IP and `LISTENING_PORT_UDP` by the relevant value.
{% endhint %}


### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

{% include "../../.gitbook/includes/intakes/ab25af2e-4916-40ba-955c-34d2301c1f51_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_ab25af2e-4916-40ba-955c-34d2301c1f51.md" %}

{% include "../../.gitbook/includes/intakes/ab25af2e-4916-40ba-955c-34d2301c1f51.md" %}

## Related articles

- [Nginx Wiki](https://www.nginx.com/resources/wiki/start/)
- [Rsyslog IMFile module](https://www.rsyslog.com/doc/v8-stable/configuration/modules/imfile.html)