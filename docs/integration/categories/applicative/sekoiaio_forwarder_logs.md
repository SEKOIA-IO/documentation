---
uuid: 915a119c-2ec8-4482-a3c6-4d4cae62b671
name: Sekoia.io forwarder logs
type: intake
---

## Overview
- **Vendor**: Sekoia
- **Plan**: Defend Core & Defend Prime
- **Detection based on**: Audit
- **Supported application or feature**:
Sekoia.io forwarder logs collect all statistics coming from Sekoia forwarder instances. It helps to monitor the forwarder health:

    - resource usage
    - queue size
    - number of messages received by the forwarder
    - number of messages sent by the forwarder

## Configure

To monitor forwarder health, create a new intake `Sekoia.io forwarder logs` in your community. Once the intake is enabled, please follow [this documentation](../../ingestion_methods/syslog/monitor_the_sekoiaio_forwarder.md) in order to activate metrics on the forwarder side. You can find also details about the generated metrics

{% include "../../.gitbook/includes/intakes/915a119c-2ec8-4482-a3c6-4d4cae62b671_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_915a119c-2ec8-4482-a3c6-4d4cae62b671.md" %}
{% include "../../.gitbook/includes/intakes/915a119c-2ec8-4482-a3c6-4d4cae62b671.md" %}
