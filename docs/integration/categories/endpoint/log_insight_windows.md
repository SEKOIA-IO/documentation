---
uuid: ee54dd8e-4bd4-4fe8-9d9d-1a018cd8c4bb
name: Log Insight Windows
type: intake
---

## Overview
- **Vendor**:
- **Supported environment**:
- **Version compatibility**:
- **Detection based on**: Telemetry
- **Supported application or feature**:
Microsoft Windows is a popular operating system developed by Microsoft since 1985.

It's available in three variants:

- Windows for desktop/laptop computers, tablets and smartphones
- Windows Server for servers
- Windows PE as a lightweight version.




## Configure

As of now, the main solution to collect Windows logs with Log Insight leverages the Rsyslog recipe. Please share your experiences with other recipes by editing this documentation.

### Rsyslog

Please refer to the documentation of Linux to forward events to your rsyslog server. The reader can consult the [Rsyslog Transport](../../ingestion_methods/syslog/overview.md) documentation to forward these logs to Sekoia.io.

{% include "../../.gitbook/includes/intakes/ee54dd8e-4bd4-4fe8-9d9d-1a018cd8c4bb_sample.md" %}


{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_ee54dd8e-4bd4-4fe8-9d9d-1a018cd8c4bb.md" %}
{% include "../../.gitbook/includes/intakes/ee54dd8e-4bd4-4fe8-9d9d-1a018cd8c4bb.md" %}

