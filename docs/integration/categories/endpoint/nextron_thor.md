---
uuid: 3960e1fc-1b9b-435e-bc5d-7a3c888a6b03
name: Nextron THOR v2
type: intake
---

## Overview

THOR is the APT scanner of Nextron Systems. It hunts for hacking activity, malware and other threats on endpoints with thousands of YARA and Sigma rules, anomaly checks and IOC matching, and reports its findings as structured JSON scan logs.

This integration collects the scan logs of THOR 10.7 in the JSON v2 layout (`log_version` v2.x), sent over syslog.

- **Vendor**: Nextron Systems
- **Supported environment**: On Premise, THOR Cloud
- **Version compatibility**: THOR 10.7 with the `--jsonv2` output, THOR Cloud (which runs THOR 10.7 and writes JSON v2 logs)
- **Detection based on**: Alert, Telemetry
- **Supported application or feature**: File monitoring, Process monitoring, Process command-line parameters, Process use of network, Windows Registry, Services, Windows event logs, Windows Error Reporting, WMI Objects, DNS records, Disk forensics, Binary file metadata, Environment variable, Malware reverse engineering

!!! Note
    THOR 11 writes its logs in the `log_version` v3.x layout, which this format does not parse. On the command line, use THOR 10.7 with the `--jsonv2` option. THOR Cloud needs no extra setting.

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)

THOR runs on each scanned endpoint, launched by hand or by the THOR Cloud launcher, and sends its scan logs over syslog to a log concentrator. The concentrator adds the intake key and forwards the logs to Sekoia.io.

## Specification

### Prerequisites

- **Resource**:
    - A THOR 10.7 license and the THOR binaries on the scanned endpoints, or a THOR Cloud account
    - A self-managed syslog forwarder
- **Network**:
    - Outbound traffic allowed from the scanned endpoints to the syslog forwarder
    - Outbound traffic allowed from the syslog forwarder to Sekoia.io
- **Permissions**:
    - Administrator (Windows) or root (Linux, macOS) access on the scanned endpoints, to run THOR
    - With THOR Cloud: the right to manage the output profiles and the campaigns of the account
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: JSON (`log_version` v2.x)
- **Supported verbosity level**: Alert, Warning, Notice, Informational, Error

!!! Note
    This is a description of the log level based on the taxonomy of the [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424) for standardization purpose. Please adapt to the wording used by the editor.

## Step-by-Step Configuration Procedure

### Instruction on Sekoia

{!_shared_content/integration/intake_configuration.md!}

{!_shared_content/integration/forwarder_configuration.md!}

### Instruction on THOR

THOR needs no API key or token: each scan sends its logs itself to the syslog forwarder. Follow the procedure that matches the way you run THOR:

- [With THOR Cloud](#with-thor-cloud): the scans are started by the THOR Cloud launcher of a campaign.
- [With the THOR command line](#with-the-thor-command-line): you run THOR yourself on the endpoints.

In both cases, the scanned endpoints themselves connect to the syslog forwarder: open the port of the forwarder to all the endpoints you scan.

#### With THOR Cloud

In THOR Cloud, the syslog outputs are set in an **output profile**, which is attached to a campaign.

1. Log in to [THOR Cloud](https://thor-cloud.nextron-services.com/ui/campaign) with an account allowed to manage the output profiles.
2. Create the output profile:
    1. Go to `Campaigns`, click `Create new campaign`, then click `Manage Output Profiles` in the `Output Profile` section.
    2. Create a new output profile and type a name, for example `Sekoia.io`.
    3. Add a syslog output with the following settings:
        - **Server**: the IP address or the hostname of your syslog forwarder
        - **Port**: the port of your syslog forwarder
        - **Socket type**: `TCP`, or `TCPTLS` if your forwarder accepts TLS. In that case, add the certificate of its Certificate Authority to the profile.
        - **Syslog type**: `SYSLOGJSON`
    4. Save the output profile.

    !!! Note
        Keep the upload of the THOR logs to THOR Cloud enabled, unless you no longer want to see the scan results in the THOR Cloud console.

3. Attach the output profile to a campaign:
    - For a new campaign: in `Campaigns` > `Create new campaign`, select the output profile in the `Output Profile` section, set the other settings, then click `Create Campaign`.
    - For an existing campaign: open the campaign, click `Edit`, select the output profile in the `Output Profile` section, then save.
4. Run the campaign on the endpoints: open the campaign, click `Launcher`, select the operating system, then run the launcher on each endpoint, for example with the `OneLiner` command.

#### With the THOR command line

1. Get the IP address and the port of your syslog forwarder, and the protocol it listens on: `UDP`, `TCP` or `TCPTLS`.

    !!! Tip
        Prefer `TCP` or `TCPTLS` to `UDP`: some THOR log lines, such as the file findings with all their reasons, are long and may be lost over UDP.

2. On the scanned endpoint, open a terminal as administrator (Windows) or root (Linux, macOS) and go to the THOR folder.
3. Run THOR with the JSON v2 output and the syslog target `<FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:<PROTOCOL>`:

    - On Windows:

        ```
        thor64.exe --jsonv2 --syslog <FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:TCP
        ```

    - On Linux:

        ```
        ./thor-linux-64 --jsonv2 --syslog <FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:TCP
        ```

    !!! Warning
        - Keep the `--jsonv2` option: without it, THOR writes its logs in the v1 layout, which this format does not parse.
        - Keep the `SYSLOGJSON` type, which sends each log line as a single-line JSON message. The `DEFAULT`, `CEF` and `SYSLOGKV` types are not parsed.

4. (Optional) To apply the same settings to every scan without typing them:
    1. Open the `config/thor.yml` file of the THOR folder. THOR applies this file on every scan.
    2. Add the following lines:

        ```yaml
        jsonv2: true
        syslog:
          - <FORWARDER_IP>:<FORWARDER_PORT>:SYSLOGJSON:TCP
        ```

    3. Save the file, then run THOR without the `--jsonv2` and `--syslog` options.

    You can also put these lines in a custom file and give it to THOR with the `-t` / `--template` option.

### Check the collection

1. Run a THOR scan on an endpoint, from a THOR Cloud campaign or from the command line.
2. In Sekoia.io, go to the [Events](/xdr/features/investigate/events.md) page of your workspace and search for `sekoiaio.intake.uuid:"<intake UUID>"`, using the UUID of your Nextron THOR intake.
3. Check that the `Startup` and `Report` events of the scan are listed. The findings of THOR are set with `event.kind: alert` when their level is `Alert`, and their THOR score is set in `event.risk_score`.

{!_shared_content/operations_center/integrations/generated/3960e1fc-1b9b-435e-bc5d-7a3c888a6b03_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_3960e1fc-1b9b-435e-bc5d-7a3c888a6b03_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/3960e1fc-1b9b-435e-bc5d-7a3c888a6b03.md!}

## Further Readings

- [THOR manual](https://thor-manual.nextron-systems.com/en/latest/)
- [THOR output options: syslog and JSON output](https://thor-manual.nextron-systems.com/en/latest/usage/output-options.html)
- [THOR command line flags](https://thor-manual.nextron-systems.com/en/latest/usage/flags.html)
- [THOR configuration files](https://thor-manual.nextron-systems.com/en/latest/usage/configuration.html)
