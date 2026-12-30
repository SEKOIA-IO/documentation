---
uuid: 3960e1fc-1b9b-435e-bc5d-7a3c888a6b03
name: Nextron THOR v2
type: intake
---

## Overview

[THOR](https://www.nextron-systems.com/thor/) is the APT scanner of Nextron Systems. It hunts for hacking activity, malware and other threats on endpoints with thousands of YARA and Sigma rules, anomaly checks and IOC matching, and writes its findings as structured JSON scan logs.

This integration collects the THOR scan logs in the JSON v2 layout (`log_version` v2.x), from THOR Cloud, THOR Cloud Lite or the THOR command line.

- **Vendor**: Nextron Systems
- **Supported environment**: SaaS (THOR Cloud, THOR Cloud Lite), On Premise (THOR command line)
- **Version compatibility**: THOR 10.7 with the `--jsonv2` output. THOR Cloud and THOR Cloud Lite run THOR 10.7 and write JSON v2 logs.
- **Detection based on**: Alert, Telemetry
- **Supported application or feature**: File monitoring, Process monitoring, Process command-line parameters, Process use of network, Windows Registry, Services, Windows event logs, Windows Error Reporting, WMI Objects, DNS records, Disk forensics, Binary file metadata, Environment variable, Malware reverse engineering

!!! note
    THOR 11 writes its logs in the `log_version` v3.x layout, which this format doesn't parse.

## Choose a collection method

| Method | How it works | Use it when |
| --- | --- | --- |
| [THOR Cloud connector](#collect-with-the-thor-cloud-connector) | Sekoia polls the THOR Cloud API and downloads the log of every finished scan. No syslog forwarder is needed. | You run your scans from THOR Cloud or THOR Cloud Lite. |
| [THOR command line](#forward-the-logs-from-the-thor-command-line) | THOR sends its logs over syslog to your forwarder during the scan. | You run THOR yourself on the endpoints. |

!!! warning "Use one collection path per campaign"
    If a THOR Cloud campaign also forwards its logs over syslog to the same intake, the connector collects the same scans again, and every event arrives twice.

## Specification

### Prerequisites

- **Resource**:
    - **THOR Cloud connector**: a THOR Cloud or THOR Cloud Lite account
    - **THOR command line**: a THOR 10.7 license and a self-managed syslog forwarder
- **Network**:
    - **THOR Cloud connector**: none, the connector runs on Sekoia's infrastructure
    - **THOR command line**: outbound traffic allowed from the scanned endpoints to the syslog forwarder, and from the forwarder to Sekoia
- **Permissions**:
    - **THOR Cloud connector**: the right to create account API keys in THOR Cloud
    - **THOR command line**: administrator (Windows) or root (Linux, macOS) access on the scanned endpoints
    - **THOR command line**: root access to the Linux server with the syslog forwarder

### Transport protocol/method

- **THOR Cloud connector**: API (pull)
- **THOR command line**: indirect syslog

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: JSON (`log_version` v2.x)
- **Supported verbosity level**: Alert, Warning, Notice, Informational, Error

!!! note
    This is a description of the log level based on the taxonomy of the [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424) for standardization purpose. Please adapt to the wording used by the editor.

## Collect with the THOR Cloud connector

The connector polls the THOR Cloud API, downloads the JSON log of every finished scan once, and sends each log line to the intake.

### Create an account API key in THOR Cloud

Use an account API key: it isn't tied to a person, it can be created without an expiration date, and it only gets the permissions you give it.

1. Log in to THOR Cloud or THOR Cloud Lite.
2. Go to **Settings > Account API Keys**.
3. Click **+ Create**.
4. Enter a name for the key. Leave **Allow CIDRs**, **Deny CIDRs** and **Roles** empty: the connector runs on Sekoia's infrastructure, so an IP allow list would block it.

    ![Create an account API key](/assets/instructions/nextron_thor/step01-create-account-api-key.png)

5. Leave **Administrator** unchecked, and give the key the **List Scans** and **Read Logs** permissions:
    - To collect the scans of every campaign, including the campaigns created later, select both permissions under **Access to all campaigns**.

        ![Permissions on all campaigns](/assets/instructions/nextron_thor/step02-api-key-all-campaigns.png)

    - To collect the scans of some campaigns only, add each campaign under **Per-campaign Permissions** and select both permissions in its row. Enter the same campaign UUIDs in the **Campaigns** setting of the connector.

        ![Permissions on a single campaign](/assets/instructions/nextron_thor/step03-api-key-single-campaign.png)

6. Click **Create**.
7. Copy the key.

!!! note
    The playbook action **Generate THOR Cloud launcher** of the THOR Cloud integration needs more permissions: **Run Scans**, and **Create Campaigns** under **Administrative** to create campaigns.

### Connect the account in Sekoia

1. In Sekoia, go to **Configure > Integrations**.
2. Search for **THOR Cloud** and open it.
3. Click **Connect an account**.
4. Enter a name for the account and paste the API key in **Api Key**.
5. Click **Save**. Sekoia checks the key against THOR Cloud and THOR Cloud Lite.

    ![Connect the THOR Cloud account](/assets/instructions/nextron_thor/step04-connect-account.png)

For more information, see [Manage accounts](/xdr/features/automate/manage-accounts.md).

### Create the intake

1. Go to the **Intakes** page.
2. Create a new intake from the format **Nextron THOR v2**.
3. Select the community and the entity.
4. Select the account you connected.
5. Set the connector settings:

    | Setting | Default | Description |
    | --- | --- | --- |
    | **Product** | `thor_cloud_lite` | `thor_cloud` for THOR Cloud, `thor_cloud_lite` for THOR Cloud Lite. It must match the service of the API key. |
    | **Campaigns** | empty | Comma-separated campaign UUIDs to collect. Leave it empty to collect all the campaigns the key can access. |
    | **Days Back** | `7` | Only the scans created within this number of days are collected. Use a larger value once to import older scans. Keep it longer than your longest scans: a scan that runs longer than this window is never collected. |
    | **Polling Interval** | `60` | Minutes between two polls. |

    ![Connector configuration](/assets/instructions/nextron_thor/step05-connector-configuration.png)

6. Save the intake and check that it's switched on.

The connector only collects the finished scans (status `successful` or `failed`) and sends each scan only once, also across restarts and when **Days Back** is raised. It skips the scans whose logs are encrypted with the public key of the account, and writes a warning in the connector logs.

!!! note
    The connector forwards the whole scan log, including the `Info` and `Notice` lines that describe the scan, not only the findings. A single scan can produce thousands of events. To limit the volume, enter only the campaigns you need in **Campaigns**.

## Forward the logs from the THOR command line

### Create the intake and the forwarder

{!_shared_content/integration/intake_configuration.md!}

{!_shared_content/integration/forwarder_configuration.md!}

### Configure THOR

!!! tip
    Prefer `TCP` or `TCPTLS` to `UDP`: some THOR log lines, such as the file findings with all their reasons, are long and may be lost over UDP.

1. Get the IP address and the port of your syslog forwarder, and the protocol it listens on: `UDP`, `TCP` or `TCPTLS`.
2. On the scanned endpoint, open a terminal as administrator (Windows) or root (Linux, macOS) and go to the THOR folder.
3. Run THOR with the JSON v2 output and the syslog target `<FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:<PROTOCOL>`.

    !!! warning
        - Keep the `--jsonv2` option: without it, THOR writes its logs in the v1 layout, which this format doesn't parse.
        - Keep the `SYSLOGJSON` type, which sends each log line as a single-line JSON message. The `DEFAULT`, `CEF` and `SYSLOGKV` types aren't parsed.

    - On Windows:

        ```powershell
        thor64.exe --jsonv2 --syslog <FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:TCP
        ```

    - On Linux:

        ```bash
        ./thor-linux-64 --jsonv2 --syslog <FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:TCP
        ```

4. (Optional) To apply the same settings to every scan:
    1. Open the `config/thor.yml` file of the THOR folder. THOR applies this file on every scan.
    2. Add the following lines:

        ```yaml
        jsonv2: true
        syslog:
          - <FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:TCP
        ```

    3. Save the file, then run THOR without the `--jsonv2` and `--syslog` options.

    You can also put these lines in a custom file and give it to THOR with the `-t` / `--template` option.

## Check the collection

1. Run a THOR scan on an endpoint.
2. In Sekoia, go to the [Events](/xdr/features/investigate/events.md) page of your workspace.
3. Search for `sekoiaio.intake.uuid:"<intake UUID>"`, using the UUID of your Nextron THOR intake.
4. Check that the `Startup` and `Report` events of the scan are listed. The THOR findings have `event.kind: alert` when their level is `Alert`, and their THOR score is in `event.risk_score`.

With the connector, the events of a scan arrive at the first poll after the end of the scan.

{!_shared_content/operations_center/integrations/generated/3960e1fc-1b9b-435e-bc5d-7a3c888a6b03_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_3960e1fc-1b9b-435e-bc5d-7a3c888a6b03_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/3960e1fc-1b9b-435e-bc5d-7a3c888a6b03.md!}

## Related articles

- [Manage accounts](/xdr/features/automate/manage-accounts.md): How to connect the accounts used by the integrations
- [THOR manual](https://thor-manual.nextron-systems.com/en/latest/): Reference for THOR 10.7
- [THOR output options](https://thor-manual.nextron-systems.com/en/latest/usage/output-options.html): Reference for the syslog and JSON outputs of THOR
- [THOR command line flags](https://thor-manual.nextron-systems.com/en/latest/usage/flags.html): Reference for the THOR command line options
- [THOR configuration files](https://thor-manual.nextron-systems.com/en/latest/usage/configuration.html): Reference for the `thor.yml` configuration file
