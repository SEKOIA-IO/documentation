---
uuid: d86194f1-3cb4-41e5-a07b-aafba309eccb
name: VirtualMetric DataStream
type: intake
---

## Overview

VirtualMetric DataStream is a telemetry pipeline. It collects logs from firewalls, Windows and Linux hosts, DNS servers and other sources. It converts each log to the Elastic Common Schema (ECS) and sends it to Sekoia over HTTPS. One Sekoia intake can therefore receive the events of every source that DataStream sends to it.

In this documentation, you will learn how to create the intake on Sekoia and how to configure DataStream to send events to it.

- **Vendor**: VirtualMetric
- **Supported environment**: SaaS and On-premises
- **Detection based on**: Telemetry
- **Supported application or feature**:
    - Windows event logs, including Sysmon
    - Linux logs
    - Firewall and network device logs, such as FortiGate, Palo Alto Networks, Check Point and Cisco
    - DNS server logs
    - Web proxy logs

## Configure

You configure DataStream in the VirtualMetric console. The events themselves are sent by a director, which is DataStream's collector. The director runs in your own environment, receives your logs and sends them to Sekoia.

### Create the intake on Sekoia

{!_shared_content/integration/intake_configuration.md!}

Search for the **VirtualMetric DataStream** format. When the intake is created, copy its intake key. You need it in the next step.

### Create a Sekoia target in DataStream

A target is a destination that DataStream sends events to.

1. In the VirtualMetric console, go to **Fleet Management** > **Targets** and create a new target. Choose **Sekoia** as its type.
2. Give the target a name that is easy to recognize, such as `sekoia`, and go to the next step.
3. In **Region**, choose the region of your Sekoia workspace. The address of your Sekoia console shows which one it is:

    | Address of your Sekoia console | Region to choose       |
    | ------------------------------ | ---------------------- |
    | `app.sekoia.io`                | Europe (France) FRA1   |
    | `app.fra2.sekoia.io`           | Europe (France) FRA2   |
    | `app.mco1.sekoia.io`           | Europe (Monaco) MCO1   |
    | `app.uae1.sekoia.io`           | Middle East (UAE) UAE1 |
    | `app.usa1.sekoia.io`           | United States USA1     |
    | `app.sgp1.sekoia.io`           | Asia (Singapore) SGP1  |

    Choose **Custom URL** only if the director sends its events through a proxy. Then enter the address of the proxy in **Intake URL**. The address must start with `https://`.

4. Paste the intake key into **Intake key**.
5. To check the intake key, click **Send test event**. VirtualMetric sends one test event to the intake and shows whether Sekoia accepted it. In Sekoia, the test event has `virtualmetric.test` in `event.dataset`.

    !!! note
        A new intake key can take a few minutes to start working. If Sekoia refuses a key you have just created, wait a few minutes and send the test event again.
6. Go to the next step, **Sekoia settings**. Keep **Format** set to **Events in ECS, for an intake with the VirtualMetric DataStream format**. This is the default.
7. Go on to the review and click **Create target**.

### Send your events to the target

The Content Hub of DataStream has a pack for Sekoia, the **Sekoia Automation and Normalization Pack**. It converts Windows, Linux and syslog events, including CEF and LEEF, to ECS and sends them to your Sekoia target. The pack contains a pipeline, which converts the events, and a route, which sends your events through the pipeline to the target.

1. In the VirtualMetric console, open **Content Hub**. Type `Sekoia` in **Search content packs** and open the **Sekoia Automation and Normalization Pack**.
2. Click **Install content pack**.
3. In **Select resources**, select the `ecs_sekoia` pipeline. The packs that it needs are selected with it.
4. Select the optional packs for the firewalls you have, such as the **Fortinet FortiGate Pack** or the **Palo Alto Networks PAN-OS Pack**.
5. Select the `any_to_sekoia` route, which sends every event through the pack. Click **Next step**, then click **Set up**.
6. Keep the name of the route, or type your own. Leave **Default target** set to `/dev/null`. The pack sends each event to the Sekoia targets you choose, so a default target would receive nothing.
7. In the **Sekoia (All)** row, choose the target you created in the previous section. Turn off **Sekoia (Security)** and **Azure Blob Storage**, unless you need them. Then click **Save**.
8. Click **Next step** to review the changes, and then click **Install pack resources**.

The pack can send events to two Sekoia destinations:

- **Sekoia (All)** receives every event that the pack handles. It is on by default.
- **Sekoia (Security)** receives only security events, such as logons, network sessions and DNS queries. It is off by default.

!!! warning
    Sekoia (All) already sends the security events. If you turn on both destinations and they send to the same intake, Sekoia receives each security event twice.

!!! note
    A Sekoia target can also send the original log line instead of an ECS event. This is for an intake that uses one of Sekoia's own product formats, such as FortiGate. To do this, set **Format** to **The original log line, for an intake with one of Sekoia's own product formats**. An intake reads one format, so you need a separate intake, target and route for each product.

#### Enjoy your events on the [Events page](https://app.sekoia.io/operations/events)

{!_shared_content/operations_center/integrations/generated/d86194f1-3cb4-41e5-a07b-aafba309eccb_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_d86194f1-3cb4-41e5-a07b-aafba309eccb_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/d86194f1-3cb4-41e5-a07b-aafba309eccb.md!}
