uuid: 23813540-b658-48dd-b030-e9b92168bbf4
name: Daspren Parad
type: intake

## Overview

Daspren is a French cybersecurity software vendor providing a unified Data Security Posture Management (DSPM) and Data Loss Prevention (DLP) platform designed to deliver real-time visibility, governance and protection of data in the AI era.

Daspren continuously maps and classifies data, monitors interactions between users, applications and AI agents, and enforces data access and usage policies in real time. The platform enables organizations to maintain control over their sensitive data, detect and block data leakage, and secure the adoption of AI technologies while supporting regulatory compliance and digital sovereignty.

- **Vendor**: Daspren
- **Supported environment**: On Premise
- **Detection based on**: Real-time data telemetry, contextual analysis and behavioral monitoring.
- **Supported application or feature**: Parad, Daspren's data security platform, provides the following capabilities and use cases:
  - Dynamic Data Mapping: Continuous visibility into data location, movement and usage;
  - Data Classification: Automated and continuous identification and classification of sensitive data;
  - Shadow IT, Shadow AI and Shadow Data: Identification of unauthorized applications, AI tools and unmanaged data;
  - AI & Agentic AI Security: Control of data access and usage by generative AI applications and autonomous AI agents, preventing unauthorized access and sensitive data leakage;
  - Data Activity Monitoring: Real-time monitoring of file creation, access, modification, movement and deletion;
  - Data Access & Usage Control: Enforcement of data security policies across users, applications and AI agents;
  - Real-Time Data Blocking: Detection and blocking of data leakage from both internal and external threats;
  - Regulatory Compliance: Actionable evidence to support security audits and regulatory requirements, including NIS2, DORA and GDPR.

## High-Level Architecture Diagram

- **Type of integration**: Outbound (PUSH to Sekoia.io)

## Specification

### Prerequisites

- **Permissions**: Administrator or Root access to the Parad Dashboard

### Transport Protocol/Method

- **Direct HTTP**

### Logs details

- **Supported functionalities**: See section [Overview](#overview)
- **Supported type(s) of structure**: JSON
- **Supported verbosity level**: Informational

!!! Note
This is a description of the log level based on the taxonomy of the [RFC5424](https://datatracker.ietf.org/doc/html/rfc5424) for standardization purpose. Please adapt to the wording used by the editor.

## Step-by-Step Configuration Procedure

### Instruction on Sekoia

{!\_shared_content/integration/intake_configuration.md!}

### Instructions on the 3rd Party Solution

1. **Open the Parad Dashboard**.

2. **Access the Sinks administration page**.

3. **Add a new Sink**:
   - Click on `Add a new Sink`.
   - Select the `Sekoia Sink Variant`.
   - Enter a `Name` and paste the `Intake key` copied from the previous step.

{!\_shared_content/operations_center/integrations/generated/23813540-b658-48dd-b030-e9b92168bbf4_sample.md!}

{!\_shared_content/integration/detection_section.md!}

{!\_shared_content/operations_center/detection/generated/suggested_rules_23813540-b658-48dd-b030-e9b92168bbf4_do_not_edit_manually.md!}

{!\_shared_content/operations_center/integrations/generated/23813540-b658-48dd-b030-e9b92168bbf4.md!}
