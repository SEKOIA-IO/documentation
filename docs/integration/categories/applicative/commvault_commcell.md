---
uuid: 6313c7ec-846c-4036-8cc1-c4388e28e13f
name: Commvault CommCell
type: intake
---

## Overview

Commvault CommCell is the self-hosted Commvault data protection platform, managed by a CommServe and the Command Center. This format parses the audit trail, the events and the triggered alerts sent by the Commvault SIEM connector, through syslog or webhook.

- **Vendor**: Commvault
- **Supported environment**: On-premise
- **Version compatibility**: 11.40 and later
- **Detection based on**: Telemetry, Alert
- **Supported application or feature**: Audit trail, Events, Alerts

## Configure

Commvault pushes its data to Sekoia through a SIEM (Security Information and Event Management) connector. No Sekoia connector is required. Choose one of the two transport options:

- [Option 1 - Syslog](#option-1-syslog): for environments with a Sekoia.io Forwarder.
- [Option 2 - Webhook](#option-2-webhook): for a CommServe that can reach the Sekoia HTTPS intake directly.

The Command Center paths and screenshots on this page come from Commvault 11.46. Labels can differ in other versions.

{% hint style="warning" %}
**One SIEM connector per data type**

Commvault sends each type of data (Alerts, Audit, Events) to **one** SIEM connector only. If the Audit data is already sent to another SIEM, you must choose which connector receives it.

The syslog connector that Commvault creates automatically counts too. Before you create a webhook connector for the same data, delete the syslog connector or clear its items on the **Syslog server** page.
{% endhint %}

{% hint style="info" %}
**Data sent by Commvault**

- Commvault only sends **triggered** alerts, including built-in ones such as *Commserv Anomaly Alert*. With a webhook, the alert type must also be selected in the SIEM connector.
- A SIEM connector created at company level, or on Commvault SaaS, only sends audits and alerts, not events. To collect the events, create the connector at CommCell level.
{% endhint %}

### Create an intake

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

Select the **Commvault CommCell** format, then copy the **intake key**: you need it for the next steps.

### Option 1 - Syslog

Use this option if you have a [Sekoia.io Forwarder](../../ingestion_methods/syslog/sekoiaio_forwarder.md). The CommServe must be able to reach the forwarder on the port configured for the Commvault intake.

#### Prepare the forwarder

{% hint style="success" %}
Prefer TLS over UDP: the stream between the CommServe and the forwarder is encrypted, and the records are cleanly separated.
{% endhint %}

1. In the `intakes.yaml` file of the forwarder, add an entry for the Commvault intake key on a dedicated port, with the protocol `udp` or `tls`. See [Add an intake](../../ingestion_methods/syslog/sekoiaio_forwarder.md#add-an-intake).

    ````yaml
    - name: Commvault
      protocol: tls
      port: 20520
      intake_key: YOUR_INTAKE_KEY
    ````

2. Expose the port in `docker-compose.yml`, then recreate the container. See [Expose the input ports](../../ingestion_methods/syslog/sekoiaio_forwarder.md#expose-the-input-ports).
3. For TLS, configure the certificate of the forwarder input. See [Secure forwarder inputs with TLS](../../ingestion_methods/syslog/secure_forwarder_inputs_with_tls.md).

#### Configure the syslog server in Commvault

{% hint style="warning" %}
**Single syslog destination**

The syslog server is a single setting for the whole CommCell. If it already points to another destination, your changes replace it.
{% endhint %}

{% hint style="info" %}
**Syslog format**

Keep the default Commvault syslog format. Do not set the additional setting `bUseRFC5424FormatInSyslog`, which switches the syslog output to RFC 5424: this format has not been validated with the Sekoia parser. See [Configuring a syslog server](https://documentation.commvault.com/11.46/software/configuring_syslog_server.html) in the Commvault documentation.
{% endhint %}

1. In the Command Center, go to **Manage > Settings > Diagnostics**.

    {% hint style="info" %}
    In older versions, the **Syslog server** tile is in **Manage > System**. See the [Commvault 2024e documentation](https://documentation.commvault.com/2024e/software/configuring_syslog_server.html). You can also enter `syslog` in the Command Center search bar to find the page.
    {% endhint %}

2. Click the **Syslog server** tile.

    ![Diagnostics tab of the Command Center settings, with the SIEM Connector and Syslog server tiles](../../assets/integration/application/commvault-commcell/diagnostics_tiles.png)

3. In **Hostname**, enter the hostname or IP address of the forwarder.
4. In **Port**, enter the port configured for the Commvault intake on the forwarder.
5. To activate the forwarding, turn on **Enabled**.
6. For TLS, turn on **Enable secure messaging**.
7. For TLS, upload the **root CA** certificate (`.pem`) of the forwarder certificate.

    {% hint style="warning" %}
    Commvault does not support intermediate CAs. Upload the root CA that signed the forwarder certificate. If you use a self-signed certificate, upload the certificate itself.
    {% endhint %}

8. In **Select items to forward to syslog** (*Forward to Syslog* in the Commvault documentation), select **Audit trails**, **Alerts** and **Events**. **Submit** stays unavailable until you select at least one item.

    ![Syslog server form with forwarding enabled and the Audit trails, Alerts and Events items selected](../../assets/integration/application/commvault-commcell/syslog_server_form.png)

9. Click **Submit**.

#### Check the SIEM connector for syslog

When you submit the **Syslog server** page, Commvault 11.46 automatically creates a SIEM connector named `Syslog_Connector_<hostname>`, where `<hostname>` is the forwarder.

{% hint style="warning" %}
Do not add a second syslog connector.
{% endhint %}

1. In the Command Center, go to **Manage > Settings > Diagnostics**.
2. Click the **SIEM Connector** tile.
3. Check that the list contains a syslog connector and that it is enabled.

    ![SIEM Connector list with the enabled syslog connector created by Commvault](../../assets/integration/application/commvault-commcell/syslog_connector_created.png)

4. Check that the connector includes the data types to forward.

If the list contains no syslog connector, add one as described in [Adding a SIEM connector for a syslog server](https://documentation.commvault.com/11.46/software/adding_siem_connector_for_syslog_server.html) in the Commvault documentation.

### Option 2 - Webhook

Use this option if the CommServe has outbound HTTPS access to Sekoia.

#### Prerequisites for the webhook

- You are a tenant administrator or an MSP administrator: other users can't add a webhook.
- The CommServe can reach the Sekoia intake over HTTPS.
- The webhook URL is public. Commvault refuses loopback, private and link-local addresses, so you can't use an internal relay with a private IP address.
- The certificate of the HTTPS endpoint is signed by a public CA. This is the case for the Sekoia intake.

#### Add the webhook

1. In the Command Center, go to **Manage > Integration > Third Party Integration**.
2. Click the **Webhooks** tile.

    ![Third Party Integration tab of the Command Center, with the Webhooks tile](../../assets/integration/application/commvault-commcell/webhooks_tile.png)

3. Click **Add**.
4. In **Name**, enter a name for the webhook.
5. In **URL**, enter the Sekoia HTTPS intake endpoint `plain` for your [region](https://docs.sekoia.com/settings/advanced-configuration/reference/regions):
    - FRA1: `https://intake.sekoia.io/plain`
    - Other regions: `https://intake.<region>.sekoia.io/api/v1/intake-http/plain`
6. In **Headers**, enter `X-SEKOIAIO-INTAKE-KEY` as the name and your intake key as the value.

    ![Add webhook form with a name, a URL and the X-SEKOIAIO-INTAKE-KEY header](../../assets/integration/application/commvault-commcell/add_webhook_form.png)

    {% hint style="warning" %}
    Commvault only saves the header after you click **+** at the end of its row. Saved header values are not displayed again.
    {% endhint %}

7. To add the header, click **+** at the end of the row. The header is added when a delete icon and a new empty row appear.

    ![Headers section with the added X-SEKOIAIO-INTAKE-KEY header and a new empty row](../../assets/integration/application/commvault-commcell/webhook_header_added.png)

8. Leave the authentication options, **Secret HMAC** and **OAuth Authentication**, turned off. Sekoia does not use them.
9. To save the webhook, click **Add**.

The status of the webhook is **Not available** (*Not applicable* in the Commvault documentation) until the first delivery.

#### Add the SIEM connector for webhook

1. In the Command Center, go to **Manage > Settings > Diagnostics**.
2. Click the **SIEM Connector** tile.
3. Click **Add connector**.
4. In **Connector name**, enter a name for the connector.
5. In **Connector type**, select **Webhook**.
6. In **Streaming data**, select **Alerts**, **Audit** and **Events**. The **Alert type** list appears when **Alerts** is selected.

    ![General step of the SIEM connector, with the Webhook type, the three data types and the Alert type list](../../assets/integration/application/commvault-commcell/siem_connector_general.png)

    {% hint style="warning" %}
    If you don't select any alert type, Commvault forwards no alert.
    {% endhint %}

7. Open the **Alert type** list.
8. To forward all the alerts, click **Select All**.

    ![Alert type list with the Select All, Reset and OK buttons](../../assets/integration/application/commvault-commcell/siem_connector_alert_type.png)

9. To confirm the selection, click **OK**.
10. Click **Next**.
11. In **Webhook**, select the webhook created above.

    {% hint style="warning" %}
    Keep the **default** templates in the **Alerts**, **Audit** and **Events** tabs. The Sekoia parser expects them.
    {% endhint %}

    ![Connector Definition step with the selected webhook and the default Alerts template](../../assets/integration/application/commvault-commcell/siem_connector_definition.png)

12. Click **Submit**.

### Check the event delivery

Commvault sends the data in batches every 8 minutes. Events can take up to 16 minutes to appear in Sekoia.

On the [Events page](https://app.sekoia.io/operations/events), filter on the Commvault CommCell intake to check that the events are received.

With the webhook option, you can also check the last delivery in the Command Center:

1. Go to **Manage > Integration > Third Party Integration**.
2. Click the **Webhooks** tile.
3. Open the webhook.
4. In **Overview**, check the **Status** field:

    | Status | Meaning |
    |---|---|
    | **Not available** | Commvault has not sent any data yet. |
    | **Online** | The last delivery succeeded (HTTP 200) at the displayed date. |
    | **Offline** | The last delivery failed. The HTTP status and the message returned by the endpoint are displayed. |

    ![Webhook overview with the Online status and the date of the last delivery](../../assets/integration/application/commvault-commcell/webhook_online.png)

## Troubleshooting

### The webhook is offline with a 422 status

The webhook status is **Offline**, with `422 Unprocessable Entity` and the message `{"detail":"No intake key found in headers"}`.

![Webhook overview with the Offline status and the 422 No intake key found in headers message](../../assets/integration/application/commvault-commcell/webhook_offline.png)

Sekoia received the request without the intake key, because the header row was not added with **+**. To add the header:

1. On the webhook page, click the edit icon of **Overview**.
2. In **Headers**, enter `X-SEKOIAIO-INTAKE-KEY` as the name and your intake key as the value.
3. To add the header, click **+** at the end of the row.
4. Click **Save**.

The status changes to **Online** after the next successful delivery. Events that Commvault tried to send while the webhook was offline may not be sent again.

### The webhook URL is refused

Commvault displays `Invalid url specified` when you add the webhook. The URL points to a loopback, private or link-local address, which Commvault refuses. Enter the public URL of the Sekoia intake for your [region](https://docs.sekoia.com/settings/advanced-configuration/reference/regions).

### No event is received

No event appears in Sekoia after the configuration. The next batch may not have been sent yet, or the SIEM connector may be disabled or incomplete.

1. Wait at least 16 minutes after an activity in Commvault, such as a login. Commvault sends nothing when there is no new data.
2. In **Manage > Settings > Diagnostics > SIEM Connector**, check that the connector is enabled.
3. Check that the connector lists the expected data types and, for a webhook, the alert types.
4. For syslog, check that the CommServe can reach the forwarder on the configured port.
5. For a webhook, check its [status](#check-the-event-delivery).

If the problem persists, contact Sekoia support or see the [Commvault knowledge base](https://kb.commvault.com/).

{% include "../../.gitbook/includes/intakes/6313c7ec-846c-4036-8cc1-c4388e28e13f_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/intakes/6313c7ec-846c-4036-8cc1-c4388e28e13f.md" %}

## Related articles

- [Configure the Sekoia.io Forwarder](../../ingestion_methods/syslog/sekoiaio_forwarder.md): How to deploy and configure the forwarder.
- [Secure forwarder inputs with TLS](../../ingestion_methods/syslog/secure_forwarder_inputs_with_tls.md): How to encrypt the traffic between a log source and the forwarder.
- [Configuring a syslog server](https://documentation.commvault.com/11.46/software/configuring_syslog_server.html): How to configure the syslog server in Commvault.
- [SIEM connector](https://documentation.commvault.com/11.46/software/siem_connector.html): Overview of the Commvault SIEM connector.
- [Adding a SIEM connector for a syslog server](https://documentation.commvault.com/11.46/software/adding_siem_connector_for_syslog_server.html): How to add a syslog connector in Commvault.
- [Adding a webhook](https://documentation.commvault.com/11.46/software/adding_webhook.html): How to add a webhook in Commvault.
- [Adding a SIEM connector for a webhook](https://documentation.commvault.com/11.46/software/adding_siem_connector_for_webhook.html): How to add a webhook connector in Commvault.
- [Audit trail](https://documentation.commvault.com/11.46/software/audit_trail.html): Reference for the audit severity levels (Low, Medium, High, Critical) and their retention.
