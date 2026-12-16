---
uuid: 5d9e261a-944c-4a76-8c61-6794fd44d9a8
name: Unbound
type: intake
---

## Overview
- **Vendor**:
- **Supported environment**:
- **Version compatibility**:
- **Detection based on**: Telemetry
- **Supported application or feature**:
Unbound is a validating, recursive, and caching DNS resolver product from NLnet Labs. It is distributed free of charge in open-source form under the BSD license.



## Configure
This setup guide will show you how to forward logs produced by your Unbound server to Sekoia.io by means of an rsyslog transport channel.

### Configure the Rsyslog server
Please consult the [Rsyslog Transport](../../ingestion_methods/syslog/overview.md) documentation to forward these logs to Sekoia.io.

{% include "../../.gitbook/includes/intakes/5d9e261a-944c-4a76-8c61-6794fd44d9a8_sample.md" %}


{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_5d9e261a-944c-4a76-8c61-6794fd44d9a8.md" %}
{% include "../../.gitbook/includes/intakes/5d9e261a-944c-4a76-8c61-6794fd44d9a8.md" %}

