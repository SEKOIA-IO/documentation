uuid: 07c556c0-0675-478c-9803-e7990afe78b6
name: SentinelOne
type: intake

## Overview

SentinelOne is an Endpoint Detection and Response (EDR) solution. By using the standard SentinelOne EDR logs collection by API, you will be provided with high-level information on the detection and investigation of your EDR.

- **Vendor**: SentinelOne
- **Supported environment**: Cloud
- **Detection based on**: Alert

Please find below a limited list of field types that are available with SentinelOne default EDR logs:

- Information about the Endpoint
- Information about the SentinelOne agent installed
- Activity type and its description (authentication access, user management, 2FA setup, etc.)

Depending on the context of the log, additional content could be available, such as:

- Process information
- Network information
- File information

!!! Tip
    For advanced log collection, we suggest you use the SentinelOne Cloud Funnel 2.0 option, as described in the [SentinelOne Cloud Funnel 2.0 integration](/integration/categories/endpoint/sentinelone_cloudfunnel2.0.md).

[![SentinelOne & Sekoia solution brief](/assets/integration/sekoia-cta-sentinelone-hero.png){: style="display: block; width: 100%; max-width: 100%; height: auto;"}](https://www.sekoia.com/sentinelone-solution-brief){: style="width: 100%; max-width: 100%"}

## Configure

This setup guide will show you how to pull events produced by SentinelOne EDR on [Sekoia.io](https://app.sekoia.io/). To collect the SentinelOne logs, you must generate an API token from the SentinelOne Management Console. We recommend creating a Service User to use a dedicated account for the integration.

**Important**: If you have multiple SentinelOne Management Consoles, you must generate an API Token for each one.

!!! note
    The API token you generate is time-limited. To generate a new token (and invalidate the old one), you will need to copy the Service User. Please refer to the SentinelOne documentation to obtain guidance on how to do this action.

1. In the SentinelOne management console, go to `Settings`, select `USERS`, and then select `Service Users`.
2. Create a new `Service User` by specifying a name and an expiration date.
3. Choose the `Scope` of the `Service User`: `Global`, `Account` or `Site`, select the appropriate `Account(s)` or `Site(s)` and the role to grant to the `Service User`
4. Select `Create User` and copy the generated API token.

!!! note
    A `Service User` with the `Site Admin` or `IR Team` role can mitigate threats from [Sekoia.io](https://app.sekoia.io/) using [SentinelOne playbook actions](/xdr/features/automate/library/sentinelone.md). A user with the `Site Viewer` role can view activity events and threats but cannot take action.

## Create a SentinelOne intake

In the [Sekoia.io Operation Center](https://app.sekoia.io/operations/intakes):

1. Go to the `Intakes` page.
2. Search for `SentinelOne` by navigating the page or using the search bar.
3. Click `Create` under the relevant object (SentinelOne EDR or SentinelOne Cloud Funnel).
4. Enter the `Name` of your intake that will be displayed, select the related `Entity` from the dropdown, and then select `Automatically`:

![SentinelOne EDR Intake creation](/assets/integration/endpoint/sentinelone/sentinelone-configure-intake.png){: style="max-width:60%"}

5. Enter the previously downloaded SentinelOne `API token` and the related `URL Domain`:

![SentinelOne EDR secret](/assets/integration/endpoint/sentinelone/sentinelone_edr_api.png){: style="max-width:60%"}

{!_shared_content/operations_center/integrations/generated/07c556c0-0675-478c-9803-e7990afe78b6_sample.md!}


## Get the results of scheduled rules

In SentinelOne, a scheduled rule runs a query at regular intervals and raises an alert when the result reaches a threshold. The event that Sekoia collects for this alert identifies the rule, but SentinelOne does not include the rows that the query returned.

To get these rows in Sekoia, create a detection rule that raises an alert for each alert of your scheduled rules. Then create a playbook that adds the rows to the alert with the **Get scheduled rule results** action.

### Prerequisites

- An intake that collects the events of your SentinelOne console. See [Create a SentinelOne intake](#create-a-sentinelone-intake).
- A [SentinelOne account for your playbooks](/xdr/features/automate/manage-accounts.md), with the API token of a `Service User`. The `Viewer` role is enough to get the rows.

### Create the detection rule

By default, Sekoia can group several alerts of your scheduled rules into one alert, and the playbook then runs for the first one only. The similarity strategy in this procedure creates one alert in Sekoia for each alert in SentinelOne.

!!! warning "Scheduled rules with one alert per row"
    When **Generate alert per row** is selected in a scheduled rule, SentinelOne raises one alert for each row. If this creates 30 alerts in Sekoia within 30 seconds, [Alert Storm Control](/xdr/FAQ/Alerts_qa.md#alert-storm-control) stops the new alerts of your detection rule for 30 minutes. If your query returns many rows, clear **Generate alert per row**: the action then returns all the rows for a single alert. [TO CONFIRM: result of a rule without one alert per row]

1. In the **Rules Catalog**, [create a custom rule](/xdr/features/detect/rules_catalog.md#create-custom-rules).
2. In the detection pattern, select **Sigma**.
3. Enter the following pattern:

    ```yaml
    detection:
      selection:
        sekoiaio.intake.dialect_uuid: 07c556c0-0675-478c-9803-e7990afe78b6
        action.type: "3757"
      condition: selection
    ```

    [TO CONFIRM: value of `action.type` for scheduled rules that query endpoint data. The built-in rule **SentinelOne EDR Custom Rule Alert** detects `3608`.]

4. In **Similarity strategy**, select `sentinelone.data.alertid`.
5. Fill in the other fields of the rule.
6. Save the rule, then enable it.

### Create the playbook

[TO CONFIRM: run of the whole playbook, from the event to the comment]

1. [Create a playbook](/xdr/features/automate/build_playbooks.md#build-a-playbook-from-scratch) with the following blocks, in this order:

    | Block | Parameter | Value |
    | --- | --- | --- |
    | **Alert created** | `rule_filter` | The name of your detection rule |
    | **Get Alert** | `uuid` | `{{ node.0['alert_uuid'] }}` |
    | **Get Events** | `query` | `alert_short_ids:"{{ node.1['short_id'] }}"` |
    | | `earliest_time` | `{{ node.1['first_seen_at'] }}` |
    | | `latest_time` | `{{ node.1['last_seen_at'] }}` |
    | **Get scheduled rule results** | `alert_id` | `{{ node.2['events'][0]['sentinelone.data.alertid'] }}` |
    | **Comment Alert** | `uuid` | `{{ node.0['alert_uuid'] }}` |
    | | `content` | `{{ node.3['rows'] }}` |

    In these expressions, the number after `node` is the ID of a block: `0` for **Alert created**, `1` for **Get Alert**, `2` for **Get Events**, and `3` for **Get scheduled rule results**. If your blocks have other IDs, replace the numbers.

2. In **Get scheduled rule results**, select your SentinelOne account.
3. Save the playbook, then set it to **On**.

For each new alert of a scheduled rule, the playbook adds a comment with the rows to the alert in Sekoia. The action returns the rows with the column names of your query, for example:

```json
[
  {"src_ip": "192.0.2.1", "logins": 3},
  {"src_ip": "192.0.2.2", "logins": 1}
]
```

If the output `is_truncated` is `true`, SentinelOne cut the table because it was too long. To see all the rows, run the query in SentinelOne. [TO CONFIRM: result with a long table]

!!! tip "Alerts that show Unknown Device in SentinelOne"
    By default, SentinelOne shows **Unknown Device** in the alerts of a scheduled rule. To show the device, add the column that identifies it to **Entities Mapping**, in the **Configurations** step of the scheduled rule.

### Fix "The alert was not found"

The action fails with `The alert <number> was not found` when your SentinelOne account cannot access the alert.

To fix the error, check that the API token of your SentinelOne account comes from the console of the scheduled rule, and that its scope includes the rule.

[TO CONFIRM: whether the alert can also be missing because SentinelOne sent the event before the alert was available. In this case, add a **Wait** block with a `duration` of `60` before **Get scheduled rule results**.]

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_07c556c0-0675-478c-9803-e7990afe78b6_do_not_edit_manually.md!}
{!_shared_content/operations_center/integrations/generated/07c556c0-0675-478c-9803-e7990afe78b6.md!}
