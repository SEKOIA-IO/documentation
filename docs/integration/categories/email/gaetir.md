uuid: 0a7d3eed-4f64-4223-99e3-c5b1ce763189
name: Gaetir Email Security
type: intake

## Overview

[Gaetir](https://gaetir.com/) provides email security analysis for Microsoft 365.
This integration receives email decisions and observed mailbox feedback over HTTPS.
It supports `gaetir.decision.v2` and `gaetir.feedback.v1` events.

- **Vendor**: Gaetir
- **Detection based on**: Email security decisions and observed mailbox activity
- **Type of integration**: Outbound HTTPS push
- **Data source**: Email gateway

## Prerequisites

- A Gaetir installation with the Sekoia HTTPS live-feed mode enabled, or an invitation to the Gaetir vendor demo.
- Permission to configure the feed and a Sekoia intake.
- An intake key for the FRA1 endpoint `https://intake.sekoia.io/jsons`.

No polling connector or Sekoia management API key is required.

## Sekoia configuration

1. Select **Gaetir Email Security** in the intake catalog and create an intake for the intended entity.
2. Copy its intake key into Gaetir's private feed settings.
3. Enable the detection rules appropriate for that entity. Threat events carry `event.kind: alert`; this field does not itself create or enable a detection rule.

During integration review, use the supplied parser, field definitions and Smart Descriptions as a custom format. Correlate source events using `organization.id` and `gaetir.email.event_id`.

## Gaetir configuration

1. Open **Live feed** settings and leave the feed disabled during setup.
2. Select **Connect Sekoia**, or **Sekoia HTTPS (FRA1)** in the Mode list.
3. Enter the **Sekoia intake key**. A blank key entry preserves an existing saved key.
4. Choose event coverage and disclosure controls for addresses, subject, explanation, indicators and attachment metadata; save the settings.
5. Enable the feed when ready. This sends newly produced events; it does not replay historical emails.
6. Inspect delivery diagnostics in Gaetir and the intake's **Valid**, **Warning** and **Invalid** results in Sekoia. Find a matching `gaetir.email.event_id` and check its normalized fields and Smart Description.
7. Disable the feed to stop further transmission.

The feed uses verified HTTPS without redirect following. Inspect receiver evidence before retrying an uncertain send.

## Invitation-only demo

Email **support@gaetir.com** with the Microsoft work/school address to invite.
Open the invitation link, sign in, and enter the Sekoia intake key in the dashboard.
Use the benign/phishing controls to send events, or start and stop the automatic loop.
The catalogue contains anonymised events derived from 60 real emails: 30 benign and 30 phishing.

## Event interpretation

- `gaetir.email.verdict` is the email classification; `event.action` is the intended mailbox or feedback action.
- `gaetir.email.action_status` records the action outcome. Failed processing, model analysis or mailbox actions produce `event.outcome: failure` and `error.*`.
- Threat decisions produce `event.kind: alert`. Incomplete attachment inspection has its own `gaetir.email.alert_class` and is not promoted to a confirmed threat.
- Feedback records an observed folder move. Its verification fields remain available separately from the original decision.
- The raw sender also maps to `email.sender.address`. All valid source IPs are retained in `gaetir.email.source_ips`; `source.ip` contains the first. Sekoia computes `related.*` after parsing.
- Sender and recipient use `email.from.address` and `email.to.address`; attachments use searchable `email.attachments.file.*` fields.
- `@timestamp` uses `utc`, falling back to `emitted_utc` when source time is absent. `email.delivery_timestamp` is the parsed delivery time. Emission time is retained in `gaetir.email.emitted_utc` because the validation service reserves `event.created`.

Gaetir applies disclosure settings before transmission. The parser normalizes the supplied fields; it does not use disclosure flags to discard them. Email bodies, MIME and attachment contents are not part of this event contract.

## Troubleshooting

Check the intake's parsing results and ensure its field definitions match the parser.
Keep intake keys out of screenshots and support exports. Contact **support@gaetir.com** for Gaetir integration assistance.

## References

- [Gaetir](https://gaetir.com/)
- [Sekoia API documentation](https://docs.sekoia.com/developer/api/)
- [Sekoia intake formats](https://github.com/SEKOIA-IO/intake-formats)
