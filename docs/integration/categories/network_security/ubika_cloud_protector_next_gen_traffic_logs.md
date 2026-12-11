---
uuid: 19527522-2653-45dd-acea-49ae725bb435
name: Ubika Cloud Protector Next Generation Traffic Logs
type: intake
---

## Overview

Ubika Cloud Protector's Next Generation Traffic Logs feature gives organizations real-time visibility into every byte of network activity across their cloud environments. This detailed traffic intelligence empowers teams to optimize network operations and swiftly detect—and respond to—unusual behavior before it impacts their infrastructure.

{% hint style="warning" %}
Important note - This format is currently in beta. We highly value your feedback to improve its performance.
{% endhint %}

- **Vendor**: Ubika
- **Supported environment**: SaaS
- **Detection based on**: Telemetry
- **Supported application or feature**: Web application firewall logs

## Configure

### How to create refresh token

{% include "../../.gitbook/includes/operations_center-integrations-ubika_cloud_protector_next_gen_refresh_token.md" %}

### Create your intake

1. Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the `Ubika Cloud Protector Next Generation Traffic Logs`.
2. Set the intake account configuration with the `namespace` and `refresh token` from the `How to create refresh token` step

### Enjoy your events on the [Events page](https://app.sekoia.io/operations/events)

{!_shared_content/operations_center/integrations/generated/19527522-2653-45dd-acea-49ae725bb435_sample.md!}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/detection/generated/suggested_rules_19527522-2653-45dd-acea-49ae725bb435_do_not_edit_manually.md!}
{!_shared_content/operations_center/integrations/generated/19527522-2653-45dd-acea-49ae725bb435.md!}
