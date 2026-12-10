uuid: c20528c1-621e-4959-83ba-652eca2e8ed0
name: Microsoft Intune
type: intake

## Overview
- **Vendor**:
- **Supported environment**:
- **Version compatibility**:
- **Detection based on**: Telemetry
- **Supported application or feature**: AuditLogs, OperationalLogs, Devices, DeviceComplianceOrg

**Microsoft Intune** helps you protect your workforce's corporate data by managing devices and apps. **Intune** provides mobile device management (MDM) and mobile app management (MAM) from a secure cloud-based service that is administered using the Microsoft Endpoint Manager admin center. Using **Intune**, you ensure your workforce's corporate resources (data, devices, and apps) are correctly configured, accessed, and updated, meeting your company's compliance policies and requirements.

This setup guide describe how to forward events produced by **Microsoft Intune** to Sekoia.io.


## Configure

To forward **Microsoft Intune** events from Microsoft to Sekoia.io you need to send your event to an **Azure Event Hub** where Sekoia.io will collect the events.
<div style="text-align: center;">
    <img width="100%" alt="image" src="../../assets/integration/cloud_and_saas/event_hub/consume_azure_logs.png">
</div>

### Prerequisite

To send **Microsoft Intune** logs to Sekoia.io, there are some prerequisites:

- Have access to the Sekoia.io XDR Operations Center
- Be a Intune Service Administrator to perform the interconnection with **Azure Event Hub**
- Be a Contributor on Azure to setup an **Event Hub**.

{% include "../../.gitbook/includes/operations_center-integrations-event_hub.md" %}

### Send logs from Microsoft Intune to Azure Event Hub

When you have an **Event Hub** follow [this guide](https://learn.microsoft.com/en-us/mem/intune/fundamentals/review-logs-using-azure-monitor) to send your events from **Microsoft Intune** to the **Event Hub**.


### Create your intake

1. Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the `Microsoft Intune`.
2. Fill the intake configuration with the values collected while creating the **Event Hub**: `hub_name`, `hub_connection_string`, `hub_consumer_group`, `storage_container_name` and `storage_connection_string`. In `hub_consumer_group`, set the consumer group created in Azure: the default value of this field may not match it.
3. Save the intake. The intake collects the events directly from the Event Hub: no playbook is required.


#### Enjoy your events on the [Events page](https://app.sekoia.io/operations/events)

{!_shared_content/operations_center/integrations/generated/c20528c1-621e-4959-83ba-652eca2e8ed0_sample.md!}


{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/detection/generated/suggested_rules_c20528c1-621e-4959-83ba-652eca2e8ed0_do_not_edit_manually.md!}
{!_shared_content/operations_center/integrations/generated/c20528c1-621e-4959-83ba-652eca2e8ed0.md!}

