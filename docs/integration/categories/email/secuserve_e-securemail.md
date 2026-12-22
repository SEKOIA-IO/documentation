uuid: b0325af0-b2db-40ca-a477-2b260435a565
name: SECUSERVE e-securemail
type: intake

## Overview

e-securemail is the email filtering service of SECUSERVE, a French publisher of SaaS services for email security, collaborative messaging and security awareness. Placed in front of the mail server of a protected domain through an MX redirection, it filters the inbound and outbound messages against spam, phishing, malware and content policies, then delivers them. This integration collects the filtering events of a domain from the e-securemail SIEM API.

- **Vendor**: SECUSERVE
- **Supported environment**: SaaS
- **Detection based on**: Telemetry
- **Supported application or feature**: Email gateway, Anti-virus

## How the collection works

The connector pulls the events of one protected domain from the e-securemail SIEM API.

- An event describes one message **for one recipient**: a message sent to three recipients produces three events, sharing the message fields and carrying their own verdict, score and delivery status.
- The API serves an event about two minutes after the message has been filtered, and the connector forwards it within one collection cycle (60 seconds by default), so events reach Sekoia about three minutes after the filtering.
- On its first start, the connector collects the last five minutes. After an interruption, it catches up on the missed period one hour at a time, up to seven days back.

## Configure

### Retrieve the SIEM API key of the domain

1. Log in to the [e-securemail administration console](https://www.security-mail.net).
2. Select the protected domain to collect.
3. In the **Tracking** menu, open **SIEM integration**.
4. In the **Endpoint & authentication** section, copy the **Domain API key**.

!!! note
    The API key is specific to a domain. To collect several domains, create one account and one intake per domain, each with the API key of its domain.

### Create your intake

1. Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the `e-securemail` format.
2. Create the account of the domain:
    - `api_host`: the URL of the e-securemail administration console, as shown in the **Endpoint** of the **SIEM integration** page without the `/siem/suivi` path. Keep the default `https://www.security-mail.net` unless your console has another address. Only `https://` URLs are accepted.
    - `api_key`: the Domain API key retrieved in the previous step.

    The account is validated against the e-securemail API: a wrong key or a disabled domain is reported when the account is saved.

### Enjoy your events on the [Events page](https://app.sekoia.io/operations/events)

## Interpret the events

| e-securemail value | Sekoia field | Meaning |
| --- | --- | --- |
| `stamp_filter` | `@timestamp` | Time the message was filtered. |
| `stamp_queued` | `event.start` | Time the message entered the e-securemail queue. |
| `action` | `event.action`, `event.type` | Action taken on the message: `pass`, `blocked` (stopped by the filter, then held in quarantine or destroyed), `rejected` (refused during the SMTP session with a temporary `4xx` reply) or `bounced` (refused during the SMTP session with a permanent `5xx` reply). `pass` becomes the `allowed` event type, the other actions `denied`. |
| `verdict` | `event.reason` | Filtering verdict: `valid`, `tagged`, `spam`, `phishing`, `bec` (business email compromise), `virus`, `content`, `oversize`, `malformed`, `advertising`, `newsletter`, `social`, `refused`, `rejected` or `unchecked`. |
| `antispam_score` | `event.risk_score` | Antispam score of the message. |
| `filter_info` | `secuserve.e_securemail.filter.info`, `secuserve.e_securemail.filter.rules`, `threat.software.name` | Filtering details: either the rules triggered by the message as `RULE=score`, separated by commas (content filter) or by spaces (SMTP policy), whose names go to `secuserve.e_securemail.filter.rules`, or a plain note. With a `virus` verdict, this note is the name of the detected virus, copied to `threat.software.name`. |
| `delivery_status` | `secuserve.e_securemail.delivery.status`, `event.outcome` | Delivery towards the recipient server: `sent` becomes `success`; `bounced`, `rejected` and `disconnected` become `failure`; `deferred`, `quarantine`, `destroyed` and `unknown` stay `unknown`. `disconnected` means that the sending server left the SMTP session before transmitting the message. |
| `delivery_info` | `secuserve.e_securemail.delivery.info`, `error.message`, `error.code` | SMTP reply of the recipient server, or of e-securemail when it refused the message, or a note such as `queued` or the trace of a disconnected session. On a failure (`bounced`, `rejected` or `disconnected` delivery status), it is copied to `error.message`, and its SMTP reply code, when it has one, to `error.code`. |
| `message_id` | `email.message_id`, `email.local_id` | Identifier of the message: the `Message-ID` header when e-securemail could collect it, which goes to `email.message_id` without its angle brackets, otherwise the internal e-securemail identifier, which goes to `email.local_id`. |
| `message_parts` | `email.attachments`, `secuserve.e_securemail.qrcode` | Named parts of the message, with their name, MIME type, size and SHA-1. `secuserve.e_securemail.qrcode` flags a message holding at least one part that carries a QR code. |
| `sender` | `email.sender.address` | Envelope sender (`MAIL FROM`) of the message. |
| `header_from` | `email.from.address` | Address of the `From` header, shown to the recipient. It can differ from the envelope sender. |
| `recipient` | `email.to.address` | Recipient this event is about. |
| `client_ip`, `client_name`, `client_country` | `source.ip`, `source.domain`, `source.geo.country_iso_code` | Server that sent the message to e-securemail. |
| `delivery_to_ip`, `delivery_to_name` | `destination.ip`, `destination.domain` | Server that e-securemail delivered the message to. |
| `stamp_delivery` | `event.end`, `email.delivery_timestamp` | Time of the last delivery attempt. It is copied to `email.delivery_timestamp` only when the recipient server accepted the message (`sent` delivery status). |

## Event samples

{!_shared_content/operations_center/integrations/generated/b0325af0-b2db-40ca-a477-2b260435a565_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_b0325af0-b2db-40ca-a477-2b260435a565_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/b0325af0-b2db-40ca-a477-2b260435a565.md!}

## Further readings

- [e-securemail - Product page](https://e-securemail.com/en/)
