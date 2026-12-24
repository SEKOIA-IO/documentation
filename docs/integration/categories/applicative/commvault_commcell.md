uuid: 6313c7ec-846c-4036-8cc1-c4388e28e13f
name: Commvault CommCell
type: intake

## Overview

Commvault CommCell is the self-hosted Commvault data protection platform, managed by a CommServe and the Command Center. This format parses the audit trail, the events and the triggered alerts sent by the Commvault SIEM connector, through syslog or webhook.

- **Vendor**: Commvault
- **Supported environment**: On-premise
- **Version compatibility**: 11.40 and later
- **Detection based on**: Telemetry, Alert
- **Supported application or feature**: Audit trail, Events, Alerts

## Configure

Commvault pushes its data to Sekoia.io through a SIEM connector. No Sekoia.io connector is required. Choose one of the two transport options:

- [Option 1 - Syslog](#option-1-syslog): for environments with a Sekoia.io Forwarder.
- [Option 2 - Webhook](#option-2-webhook): for a CommServe that can reach the Sekoia.io HTTPS intake directly.

!!! warning
    Commvault sends each type of data (Alerts, Audit, Events) to **one** SIEM connector only. If the Audit data is already sent to another SIEM, you must choose which connector receives it.

### Create an intake

{!_shared_content/integration/intake_configuration.md!}

Select the **Commvault CommCell** format, then copy the **intake key**: you need it for the next steps.

### Option 1 - Syslog

Use this option if you have a [Sekoia.io Forwarder](/integration/ingestion_methods/syslog/sekoiaio_forwarder.md).

#### Prepare the forwarder

1. In the `intakes.yaml` file of the forwarder, add an entry for the Commvault intake key on a dedicated port, with the protocol `udp` or `tls`. See [Add an intake](/integration/ingestion_methods/syslog/sekoiaio_forwarder.md#add-an-intake).

    ````yaml
    - name: Commvault
      protocol: tls
      port: 20520
      intake_key: YOUR_INTAKE_KEY
    ````

2. Expose the port in `docker-compose.yml`, then recreate the container. See [Expose the input ports](/integration/ingestion_methods/syslog/sekoiaio_forwarder.md#expose-the-input-ports).
3. For TLS, configure the certificate of the forwarder input. See [Secure forwarder inputs with TLS](/integration/ingestion_methods/syslog/secure_forwarder_inputs_with_tls.md).

!!! tip
    Prefer TLS over UDP: the stream between the CommServe and the forwarder is encrypted, and the records are cleanly separated.

#### Configure the syslog server in Commvault

1. In the Command Center, go to **Manage** > **System** > **Syslog server**.

    !!! note
        In recent v11 versions, the **Syslog server** tile has moved to **Manage** > **Settings** > **Diagnostics**.

2. Enter the hostname or IP address of the forwarder and the port configured for the Commvault intake.
3. For TLS, enable **Enable secure messaging** and upload the **root CA** certificate (`.pem`) of the forwarder certificate.

    !!! warning
        Commvault does not support intermediate CAs. Upload the root CA that signed the forwarder certificate. If you use a self-signed certificate, upload the certificate itself.

4. Enable the syslog server.
5. In **Forward to Syslog**, select **Alerts**, **Audit** and **Events**.
6. Click **Submit**.

For more details, see the Commvault documentation: [Configuring a syslog server](https://documentation.commvault.com/11.40/software/configuring_syslog_server.html).

!!! warning
    Do **not** set the additional setting `bUseRFC5424FormatInSyslog` to `true`. In RFC 5424 mode, Commvault puts all the fields in the structured data, which the Sekoia.io Forwarder does not forward.

#### Add the SIEM connector for syslog

1. In the Command Center, go to **Manage** > **System** > **SIEM connector**.
2. Click **Add connector**.
3. Enter a name, select the type **Syslog**, then select the data **Alerts**, **Audit** and **Events**.
4. In **Connector Definition**, select the syslog server configured above.
5. Save the connector.

For more details, see the Commvault documentation: [Adding a SIEM connector for a syslog server](https://documentation.commvault.com/11.40/software/adding_siem_connector_for_syslog_server.html).

### Option 2 - Webhook

Use this option if the CommServe has outbound HTTPS access to Sekoia.io.

!!! note "Prerequisite"
    Only tenant administrators and MSP administrators can add a webhook.

#### Add the webhook

1. In the Command Center, go to **Manage** > **System** > **Webhooks**.
2. Click **Add**.
3. Enter a name.
4. In the URL field, enter the Sekoia.io HTTPS intake endpoint `plain` for your [region](/getting_started/regions.md):
    - FRA1: `https://intake.sekoia.io/plain`
    - Other regions: `https://intake.<region>.sekoia.io/api/v1/intake-http/plain`
5. Add the header `X-SEKOIAIO-INTAKE-KEY` with your intake key as value.
6. Save the webhook.

!!! note
    If the header is not accepted, pass the intake key in the query string instead, for example `https://intake.sekoia.io/plain?intake_key=YOUR_INTAKE_KEY`. See [Formatting options](/integration/ingestion_methods/https/format.md).

For more details, see the Commvault documentation: [Adding a webhook](https://documentation.commvault.com/11.40/software/adding_webhook.html).

#### Add the SIEM connector for webhook

1. In the Command Center, go to **Manage** > **System** > **SIEM connector**.
2. Click **Add connector**.
3. Enter a name, select the type **Webhook**, then select the data **Alerts**, **Audit** and **Events**.
4. Select the webhook created above.
5. Keep the **default** templates for Alerts, Audit and Events.
6. Save the connector.

For more details, see the Commvault documentation: [Adding a SIEM connector for a webhook](https://documentation.commvault.com/11.40/software/adding_siem_connector_for_webhook.html).

### Check the event delivery

Commvault sends the data in batches every 8 minutes. Events can take up to 16 minutes to appear in Sekoia.io.

On the [Events page](https://app.sekoia.io/operations/events), filter on the Commvault CommCell intake to check that the events are received.

{!_shared_content/operations_center/integrations/generated/6313c7ec-846c-4036-8cc1-c4388e28e13f_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_6313c7ec-846c-4036-8cc1-c4388e28e13f_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/6313c7ec-846c-4036-8cc1-c4388e28e13f.md!}
