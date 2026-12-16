---
uuid: bf8867ee-43b7-444c-9475-a7f43754ab6d
name: Vectra Cognito Detect
type: intake
---

## Overview
Vectra provides AI-powered incident detection and resolution support for native and hybrid clouds.


- **Vendor**: Vectra
- **Supported environment**: On Premise
- **Detection based on**: Telemetry
- **Supported application or feature**: Authentication logs


## Configure
This setup guide will show you how to forward logs produced by your Vectra Appliance server to Sekoia.io by means of an rsyslog transport channel.

### Configure the Rsyslog server
Please consult the [Rsyslog Transport](../../ingestion_methods/syslog/overview.md) documentation to forward these logs to Sekoia.io.

{% include "../../.gitbook/includes/intakes/bf8867ee-43b7-444c-9475-a7f43754ab6d_sample.md" %}


{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_bf8867ee-43b7-444c-9475-a7f43754ab6d.md" %}
{% include "../../.gitbook/includes/intakes/bf8867ee-43b7-444c-9475-a7f43754ab6d.md" %}

