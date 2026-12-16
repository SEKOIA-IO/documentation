---
uuid: 838ed6e5-6d5e-4a5b-b079-ab35ac6b2ab9
name: Vade Cloud
type: intake
---

## Overview

Vade Cloud offers all protections against threats for any email inbox.

In this documentation we will explain how to collect and send Vade Cloud logs to SEKOIA.IO.

- **Vendor**: Vade
- **Supported environment**: Cloud
- **Detection based on**: Telemetry
- **Supported application or feature**: Email gateway, Anti-virus


## Configure

### Create the intake in Sekoia.io

1. Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format `Vade Cloud`.
2. Set up the intake configuration with the:

     - Vade Cloud API hostname: the URL of your admin interface of Vade Cloud. Most of the time this is `https://cloud.vadesecure.com`; TO BE ADAPTED depending on your context.
     - The email of the user: the login you use to connect to the admin interface of Vade Cloud. The account type **MUST** be "Admin".
     - The user password: the password you use to connect to the admin interface of Vade Cloud.

{% hint style="info" %}
Please make sure that the login is your account email.
{% endhint %}

{% hint style="info" %}
The events collection will not take events older than 7 days into account.
{% endhint %}

{% include "../../.gitbook/includes/intakes/838ed6e5-6d5e-4a5b-b079-ab35ac6b2ab9_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_838ed6e5-6d5e-4a5b-b079-ab35ac6b2ab9.md" %}

{% include "../../.gitbook/includes/intakes/838ed6e5-6d5e-4a5b-b079-ab35ac6b2ab9.md" %}