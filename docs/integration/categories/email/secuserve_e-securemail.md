uuid: b0325af0-b2db-40ca-a477-2b260435a565
name: SECUSERVE e-securemail
type: intake

## Overview

e-securemail is the email filtering service of SECUSERVE, a French managed service provider dedicated to email security. It filters the inbound and outbound messages of a protected domain against spam, phishing, malware and content policies, then delivers them. This integration collects the filtering events of a domain from the e-securemail SIEM API.

- **Vendor**: SECUSERVE
- **Supported environment**: SaaS
- **Detection based on**: Telemetry
- **Supported application or feature**: Email gateway, Anti-virus

## How the collection works

The connector pulls the events of one protected domain from the e-securemail SIEM API.

- An event describes one message **for one recipient**: a message sent to three recipients produces three events, sharing the message fields and carrying their own verdict, score and delivery status.
- The API serves an event about two minutes after the message has been filtered, so events reach Sekoia with that delay.
- On its first start, the connector collects the last five minutes. After an interruption, it catches up on the missed period, up to seven days back.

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
    - `api_host`: the URL of the e-securemail administration console, `https://www.security-mail.net` by default. Only `https://` URLs are accepted.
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
| `filter_info` | `secuserve.e_securemail.filter.info`, `secuserve.e_securemail.filter.rules` | Filtering rules triggered by the message, with their score. |
| `delivery_status` | `secuserve.e_securemail.delivery.status`, `event.outcome` | Delivery towards the recipient server: `sent` becomes `success`; `bounced`, `rejected` and `disconnected` become `failure`; `deferred`, `quarantine`, `destroyed` and `unknown` stay `unknown`. `disconnected` means that the sending server left the SMTP session before transmitting the message. |
| `delivery_info` | `secuserve.e_securemail.delivery.info`, `error.message`, `error.code` | SMTP response of the recipient server, or of e-securemail when it refused the message. On a failure, it is copied to `error.message` and its SMTP reply code to `error.code`. |
| `message_id` | `email.local_id`, `email.message_id` | Identifier of the message: the e-securemail identifier goes to `email.local_id`, the `Message-ID` header of the message to `email.message_id`. |
| `message_parts` | `email.attachments`, `secuserve.e_securemail.qrcode` | Named parts of the message, with their name, MIME type, size and SHA-1. `secuserve.e_securemail.qrcode` flags a message holding at least one part that carries a QR code. |

## Event samples and extracted fields

{!_shared_content/operations_center/integrations/generated/b0325af0-b2db-40ca-a477-2b260435a565_sample.md!}

{!_shared_content/operations_center/integrations/generated/b0325af0-b2db-40ca-a477-2b260435a565.md!}
