uuid: c10307ea-5dd1-45c6-85aa-2a6a900df99b
name: Winlogbeat
type: intake

# Winlogbeat

## Overview

Winlogbeat is an open-source log collector from Elastic that reads Windows Event Logs and sends them as JSON events to a Logstash log concentrator. Logstash then forwards the events to Sekoia.io over HTTPS.

- **Vendor**: Elastic
- **Supported environment**: On-premise
- **Detection based on**: Telemetry
- **Supported application or feature**: System monitoring and security

## High-level architecture diagram

- **Type of integration**: Outbound, with Winlogbeat sending events to Logstash and Logstash forwarding them to Sekoia.io
- **Schema**: JSON

![Winlogbeat architecture](/assets/integration/winlogbeat_architecture.png){: style="max-width:100%"}

## Specification

### Prerequisites

- A self-managed Logstash server.
- Outbound HTTPS traffic from the Logstash server to Sekoia.io.
- Administrator access to the Windows server running Winlogbeat.
- Root access to the Linux server running Logstash, if Logstash is hosted on Linux.

### Transport protocol and method

Winlogbeat sends events to Logstash through the Beats input. Logstash forwards the complete JSON events to Sekoia.io through the Sekoia.io HTTP intake endpoint.

### Log details

- **Supported functionalities**: Windows application, system, security, forwarded events, and PowerShell event collection. See [Overview](#overview).
- **Supported structure**: JSON.
- **Supported verbosity level**: Informational.

!!! note "Log levels"

```
Log levels follow the taxonomy defined in [RFC 5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt this description if the source uses different terminology.
```

## Configure Winlogbeat

### Install and configure Winlogbeat

1. Download the Winlogbeat archive from the [Elastic download page](https://www.elastic.co/downloads/beats/winlogbeat).
2. Extract the archive to `C:\Program Files\winlogbeat`.
3. Open PowerShell as an administrator.
4. Change to the Winlogbeat installation directory.

    ```powershell
    cd 'C:\Program Files\winlogbeat'
    ```

5. Install the Winlogbeat service.

    ```powershell
    .\install-service-winlogbeat.ps1
    ```

6. Replace `C:\Program Files\winlogbeat\winlogbeat.yml` with the following configuration:

    ```yaml
    winlogbeat.event_logs:
      - name: Application
        ignore_older: 72h

      - name: System

      - name: Security

      - name: ForwardedEvents
        tags: [forwarded]

      - name: Windows PowerShell
        event_id: 400, 403, 600, 800

      - name: Microsoft-Windows-PowerShell/Operational
        event_id: 4103, 4104, 4105, 4106

    setup.template.settings:
      index.number_of_shards: 1

    output.elasticsearch:
      enabled: false

    output.logstash:
      # The Logstash hosts
      hosts: ["logstash_concentrator:5044"]

      # Optional SSL. By default is off.
      # List of root certificates for HTTPS server verifications
      # ssl.certificate_authorities: ["/etc/pki/root/ca.pem"]
      # Certificate for SSL client authentication
      # ssl.certificate: "/etc/pki/client/cert.pem"
      # Client Certificate Key
      # ssl.key: "/etc/pki/client/cert.key"

    processors:
      - add_host_metadata:
          when.not.contains.tags: forwarded
      - add_cloud_metadata: ~

    logging.level: info
    ```

    Replace `logstash_concentrator` with the hostname or IP address of your Logstash server. Keep the `:5044` port unless you configure the Logstash Beats input to use another port.

    !!! warning "Use the correct Logstash address"
        The value of `output.logstash.hosts` must resolve from the Windows server running Winlogbeat. If the Logstash server uses a different port, update the value to match the Beats input configuration.

7. Validate the configuration.

    ```powershell
    .\winlogbeat.exe test config -c .\winlogbeat.yml -e
    ```

8. Set up the Winlogbeat assets.

    ```powershell
    .\winlogbeat.exe setup -e
    ```

9. Start the Winlogbeat service.

    ```powershell
    Start-Service winlogbeat
    ```

!!! note
    If you encounter any issues while configuring Winlogbeat, contact the vendor. We also welcome any suggestions for improving this documentation.

### Configure your intake

{!_shared_content/integration/intake_configuration.md!}

## Forward logs to Sekoia.io
!!! note "Log levels"
    Log levels follow the taxonomy defined in [RFC 5424](https://datatracker.ietf.org/doc/html/rfc5424). Adapt this description if the source uses different terminology.

Configure Logstash to accept Winlogbeat events and forward the complete JSON payload to Sekoia.io. Follow the [Logstash forwarding guide](/integration/ingestion_methods/logstash.md) and replace its intake key placeholder with the key from the Winlogbeat intake.

{!\_shared\_content/operations\_center/integrations/generated/c10307ea-5dd1-45c6-85aa-2a6a900df99b\_sample.md!}

## Detection section

!!! tip

```
The list of related built-in rules below is generated automatically. To check whether a specific rule applies to Winlogbeat events, search for it in the [built-in detection rule catalog](/xdr/features/detect/rules_catalog.md) before creating a custom rule.
```

{!\_shared\_content/integration/detection\_section.md!}

{!\_shared\_content/operations\_center/detection/generated/suggested\_rules\_c10307ea-5dd1-45c6-85aa-2a6a900df99b\_do\_not\_edit\_manually.md!}

{!\_shared\_content/operations\_center/integrations/generated/c10307ea-5dd1-45c6-85aa-2a6a900df99b.md!}

## Related articles

- [Winlogbeat overview](https://www.elastic.co/docs/reference/beats/winlogbeat): Overview of Winlogbeat and its capabilities.
- [Winlogbeat configuration example](https://github.com/elastic/beats/blob/main/winlogbeat/winlogbeat.yml): Example configuration file with the most common options.
- [Configure the Logstash output](https://www.elastic.co/docs/reference/beats/winlogbeat/logstash-output): Reference for the `output.logstash` options, including TLS.
