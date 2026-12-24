uuid: 2b13307b-7439-4973-900a-2b58303cac90
name: VMWare ESXi
type: intake

## Overview
- **Vendor**:
- **Supported environment**:
- **Version compatibility**:
- **Detection based on**: Telemetry
- **Supported application or feature**:

VMware ESXi is a hypervisor and an operation system. It serves virtual computers while running directly on the server hardware



## Configure

### Prerequisites

An internal log concentrator is required to collect and forward events to Sekoia.io.

### Enable Syslog forwarding

In the vSphere Client inventory, browse to the ESXi host and follow the Broadcom guide [Configure Syslog on ESX Hosts](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-0/esx-installation-and-setup/setting-up-esxi/configuring-system-logging/configure-syslog-on--hosts%281%29.html) (vSphere 9.0) to enable log forwarding.

The only required parameter is `Syslog.global.logHost`. Set it to the address of your Sekoia Forwarder (log concentrator), for example `udp://<forwarder_ip>:<port>`.

The `Syslog.global.logHost` parameter and the configuration steps are the same for ESXi 7.0, 8.0 and 9.0.

## Create the intake

Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format `VMWare ESXi`.

## Forward logs to Sekoia.io

Please consult the [Syslog Forwarding](/integration/ingestion_methods/syslog/sekoiaio_forwarder.md) documentation to forward these logs to Sekoia.io.

{!_shared_content/operations_center/integrations/generated/2b13307b-7439-4973-900a-2b58303cac90_sample.md!}


{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_2b13307b-7439-4973-900a-2b58303cac90_do_not_edit_manually.md!}
{!_shared_content/operations_center/integrations/generated/2b13307b-7439-4973-900a-2b58303cac90.md!}

