uuid: d6f69e04-6ab7-40c0-9723-84060aeb5529
name: Rubycat PROVE IT
type: intake

## Overview
PROVE IT by Rubycat is a privileged access management solution.

- **Vendor**: Rubycat
- **Supported environment**: On prem
- **Version compatibility**: 5.x, 6.x and 7.x
- **Detection based on**: Telemetry
- **Supported application or feature**: Authentication logs

## Specification

### Prerequisites

- **Resource**:
    - Self-managed syslog forwarder

- **Network**:
    - **On Premise**: Outbound traffic allowed
    - **SaaS**: Customer Inbound and Outbound traffic possible opening

- **Permissions**:
    - Administrator access to the Rubycat PROVE IT instance
    - Root access to the Linux server with the syslog forwarder

### Transport Protocol/Method

- **Indirect Syslog** for On Premise

## Instruction on Sekoia

{% include "../../.gitbook/includes/integration-intake_configuration.md" %}

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}

## Step-by-Step Configuration Procedure

### To enable Syslog server in Rubycat PROVE IT:

1. Log in to the PROVE IT administration console.
2. Go to `System` > `External servers` > `Syslog servers`.
3. Click `Add new server` to create a new Syslog server configuration.
4. Fill in the required fields:

    - **Name**: Choose a name for your syslog server configuration.
    - **Description**: Enter a description (optional).

5. Click `Next`.
6. Fill in the Syslog server details:

    - **Hostname or IP address**: Enter the hostname or IP address of your syslog forwarder.
    - **Port**: Set the port you have configured for your intake.
    - **Protocol**: Select the protocol (UDP or TCP) matching the syslog forwarder configuration (recommended: TCP).

7. Click `Next`.
8. Click `Submit`.

### To notify events through Syslog in Rubycat PROVE IT:

1. Log in to the PROVE IT administration console.
2. Go to `Audit` > `Parameters` > `Notifications`.
3. Create a new rule by filling the details:

    - **Type**: select `All`
    - **Name**: Choose a name for the rule (ex: `All`)
    - **Description**: Enter a description (optional)
    - **target**: click on `add a target +`, select the Syslog server defined previously

4. Click `Save`
5. Go to the tab `Administrator` in the same menu
6. Create a new rule by filling the details:

    - **Type**: select `All`
    - **Name**: Choose a name for the rule (ex: `All`)
    - **Description**: Enter a description (optional)
    - **target**: click on `add a target +`, select the Syslog server defined previously

7. Click `Save`
8. Go to the tab `System` in the same menu
9. Create a new rule by filling the details:

    - **Type**: select `All`
    - **Name**: Choose a name for the rule (ex: `All`)
    - **Description**: Enter a description (optional)
    - **target**: click on `add a target +`, select the Syslog server defined previously

10. Click `Save`

## Events

{!_shared_content/operations_center/integrations/generated/d6f69e04-6ab7-40c0-9723-84060aeb5529_sample.md!}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/detection/generated/suggested_rules_d6f69e04-6ab7-40c0-9723-84060aeb5529_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/d6f69e04-6ab7-40c0-9723-84060aeb5529.md!}
