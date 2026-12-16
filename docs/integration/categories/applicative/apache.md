---
uuid: 6c2a44e3-a86a-4d98-97a6-d575ffcb29f7
name: Apache HTTP Server
type: intake
---

## Overview

The Apache HTTP Server, colloquially called Apache, is free and open-source cross-platform web server software, released under the terms of Apache License 2.0. Apache is developed and maintained by an open community of developers under the auspices of the Apache Software Foundation.

{% hint style="info" %}
Access logs from Tomcat are compatible with the existing format Apache HTTP server. Catalina logs are not supported.
{% endhint %}

- **Vendor**: Apache Software Foundation
- **Supported environment**: On Premise
- **Version compatibility, if applicable**: 2.4.51 and newer
- **Detection based on**: Telemetry
- **Supported application or feature**: Access and Error log monitoring

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)
- **Schema**

![apache_http_server_architecture](../../assets/integration/apache_http_server_architecture.png)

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
    - Administrator or Root access to the Apache HTTP Server host
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: Common Log Format (CLF), Combined Log Format (combined)
- **Supported verbosity level**: Notice, Error

{% hint style="info" %}
Log levels are based on the taxonomy of [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt according to the terminology used by the editor.
{% endhint %}

- **Default Log Location**:
    - Access: `/var/log/apache2/access.log`
    - Error: `/var/log/apache2/error.log`

## Step-by-Step Configuration Procedure

### Instructions on the 3rd Party Solution

#### Forward Apache Logs to Sekoia.io

This setup guide will show you how to forward both your access and error logs to Sekoia.io by means of a syslog transport channel.

#### Detailed Procedure:

1. **Install Rsyslog:**
    - Ensure that the `rsyslog` package is installed on your server.

2. **Create a dedicated configuration**
    - Add a dedicated configuration file for Apache logs in `/etc/rsyslog.d/17-apache.conf`:

     ```text
        module(load="imfile" PollingInterval="5")
        module(load="omfwd")

        input(
            type="imfile"
            File="/var/log/apache2/error.log"
            Tag="apache-error:"
            Facility="local5"
            Severity="error"
            StateFile="stat-apache-error"
            PersistStateInterval="200"
            Ruleset="apache-logs"
        )

        input(
            type="imfile"
            File="/var/log/apache2/access.log"
            Tag="apache-access:"
            Facility="local5"
            Severity="notice"
            StateFile="stat-apache-access"
            PersistStateInterval="200"
            Ruleset="apache-logs"
        )

        ruleset(name="apache-logs") {
            # Forward to remote concentrator
            action(
                type="omfwd"
                target="<Concentrator_FQDN_or_IP>"
                port="<Remote_Port>"
                protocol="tcp"
                TCP_Framing="octet-counted"
            )
            # Prevent further processing of these messages
            stop
        }
     ```

{% hint style="info" %}
If you encounter any issues during the configuration specified in this section "Instructions on the 3rd Party Solution," please do not hesitate to contact your editor. We also welcome any suggestions for improving our documentation to better serve your needs.
{% endhint %}

### Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

{% include "../../.gitbook/includes/intakes/6c2a44e3-a86a-4d98-97a6-d575ffcb29f7_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_6c2a44e3-a86a-4d98-97a6-d575ffcb29f7.md" %}

{% include "../../.gitbook/includes/intakes/6c2a44e3-a86a-4d98-97a6-d575ffcb29f7.md" %}

## Related articles

- The code of the Intake format is available [here](https://github.com/SEKOIA-IO/intake-formats/tree/main/Apache).
- [Apache documentation](http://httpd.apache.org/docs/).
