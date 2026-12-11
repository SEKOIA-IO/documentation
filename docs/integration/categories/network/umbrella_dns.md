---
uuid: 90179796-f949-490c-8729-8cbc9c65be55
name: Umbrella DNS Logs
type: intake
---

## Overview
Cisco Umbrella offers flexible, cloud-delivered security. It combines multiple security functions into one solution, so that protection can be extended to devices, remote users, and distributed locations anywhere.

- **Vendor**: Cisco
- **Supported environment**: SaaS
- **Detection based on**: Telemetry
- **Supported application or feature**: DNS records, Network device logs


## Configure

{% include "../../.gitbook/includes/operations_center-integrations-cisco_umbrella_set_aws_forwarding.md" %}

### Create a S3 Event notification


Use the [following guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/enable-event-notifications.html) to create S3 Event Notification.
Once created:

1. In the General configuration, type `dnslogs/` as the Prefix
2. Select the notification for object creation in the Event type section
3. As the destination, choose the SQS service
4. Select the queue you created in the previous section

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-connector_configuration.md" %}

{% hint style="info" %}
Refer to the **AWS Authentication Setup** section above for instructions on configuring either OIDC (recommended) or static access keys.
{% endhint %}

{% include "../../.gitbook/includes/intakes/90179796-f949-490c-8729-8cbc9c65be55_sample.md" %}


{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_90179796-f949-490c-8729-8cbc9c65be55.md" %}

{% include "../../.gitbook/includes/intakes/90179796-f949-490c-8729-8cbc9c65be55.md" %}

## Related articles
- [CISCO Umbrella User Guide - Manage your logs](https://docs.umbrella.com/deployment-umbrella/docs/setting-up-an-amazon-s3-bucket)
