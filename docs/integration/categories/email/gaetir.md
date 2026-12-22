uuid: 0a7d3eed-4f64-4223-99e3-c5b1ce763189
name: Gaetir Email Security
type: intake

## Overview

[Gaetir](https://gaetir.com/) provides email security analysis for Microsoft 365. This integration collects the Gaetir decisions on analyzed emails and the mailbox actions observed after delivery, such as a message moved to another folder.

- **Vendor**: Gaetir
- **Supported environment**: Microsoft 365
- **Detection based on**: Telemetry / Alert
- **Supported application or feature**: Email gateway

## Specification

### Prerequisites

- A Gaetir installation with the Sekoia HTTPS live feed enabled
- Permissions to configure the live feed in Gaetir
- Permissions to create an intake in Sekoia.io

### Transport protocol/method

- HTTPS push / JSON

## Configure

### Create the intake in Sekoia.io

1. Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format `Gaetir Email Security`.
2. Copy the **intake key**.

### Configure the live feed in Gaetir

1. In Gaetir, open the **Live feed** settings.
2. Click **Connect Sekoia**, or select **Sekoia HTTPS (FRA1)** in the **Mode** list.
3. In **Sekoia intake key**, enter the intake key you copied.
4. Select the events to send and the information to include: addresses, subject, explanation, indicators and attachment metadata.
5. Save the settings.
6. Enable the feed.

!!! note
    Only new events are sent. Historical emails are not replayed.

To stop sending events, disable the feed.

### Enjoy your events on the [Events page](https://app.sekoia.io/operations/events)

Threat decisions are sent with `event.kind: alert`. This doesn't raise alerts by itself: enable the detection rules you need for this intake.

## Troubleshooting

- If events are missing or invalid, check the parsing results of the intake in Sekoia.io and the delivery diagnostics of the live feed in Gaetir.
- For help with the Gaetir side of the integration, contact **support@gaetir.com**.

{!_shared_content/operations_center/integrations/generated/0a7d3eed-4f64-4223-99e3-c5b1ce763189_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_0a7d3eed-4f64-4223-99e3-c5b1ce763189_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/0a7d3eed-4f64-4223-99e3-c5b1ce763189.md!}

## Further Readings

- [Gaetir](https://gaetir.com/)
