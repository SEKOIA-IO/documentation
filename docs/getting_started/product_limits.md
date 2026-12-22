---
title: "Product limits"
description: "Sizes, rates, quotas and durations that apply to a Sekoia community, and what happens when one is reached."
keywords: [limits, quotas, rate limit, maximum, size, retention, export, SOL, playbooks, Elevate]
audience: all
module: all
type: reference
---

# Product limits

This article lists the limits that apply to your community, from event collection to AI agents, and what happens when one is reached. Use it to design your integrations, queries and playbooks within these limits.

Some limits depend on your subscription. Others are the same for every community. Sekoia can change these limits at any time to keep the platform reliable for all customers; this page shows the current values.

## Event collection

Your subscription sets a monthly volume allowance, described in [Log volume and fair use](/getting_started/log_volume_and_fair_use.md).

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| HTTP request size | 100 MB, measured after decompression | HTTP request | The request is rejected with HTTP 413. |
| Event size | 250 KB | Event | The event is rejected. In a batch request, only that event is rejected and the other events are accepted. |
| Syslog message size | 250 KB | Syslog message | The message is truncated. The end of the message is lost. |
| Optimization rules | 50 | Intake | The rule cannot be created. |

!!! tip "Events that fail parsing are kept"
    An event that its format cannot parse is still stored, and remains searchable, with `sekoiaio.intake.parsing_status` set to `failure`.

## Data retention

| Data | Retention | Notes |
|---|---|---|
| Events | Set by your subscription (hot storage and archiving duration) | See [Data storage and retention](/xdr/FAQ/data_storage_retention.md). |
| Event search results | 30 minutes by default, up to 24 hours through the API | After that, run the search again. |
| SOL query results | 24 hours, for queries run outside a notebook | After that, run the query again. |
| Export download link | 24 hours | Start a new export to get a new link. |
| Risk score history, points of interest and risk signals | 90 days | Older entries are deleted. The asset timeline goes back 90 days at most. |

## Search and investigation

### Events page and exports

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Events retrieved by a search | 1,000 | Search | Only the first 1,000 events are listed. Refine the search, or use a massive export. |
| Events per massive export | 100 million | Export | The export cannot start. Split it into smaller time ranges. |
| Exports per search | 10 | Search | A new export of the same search is refused with HTTP 429. |
| Exports running at the same time | 5 | Community | A new export is refused with HTTP 429 until one ends. |
| Exported volume | 50 GB per calendar month, compressed | Community | A new export is refused with HTTP 429 until the next month. |

See [Export technical reference](/xdr/features/investigate/export_reference.md) for the export formats and API.

### SOL queries

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Query runs | 50 per minute | Community | The run is refused with HTTP 429. Wait a few seconds and run it again. |
| Rows read from a datasource | 10,000 by default. A query can raise it up to 1,000,000 with `set internal_fetch_limit`. | Query | The query returns partial results with a warning. |
| Distinct values of an aggregation | 10,000 | Aggregation | Some values are missing from the result, with a warning. |
| Memory of `summarize`, `sort` and `join` | 3 GB | Query | The query fails. |
| Run time of a query on `asset_vulnerabilities` | 60 seconds | Query | The query fails with a timeout. Add filters on the community or the asset to read fewer rows. |
| Datasets | 5 on Defend Core, 20 on Defend Advanced, 100 on Defend Prime | Community | The dataset cannot be imported. |
| Dataset file size | 100 MB | File | The file cannot be imported. |

See [Understand SOL performance](/xdr/features/investigate/sol_best_practices.md) to write queries that stay within these limits.

## Detection

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Enabled SOL detection rules | 100 | Community | The rule cannot be enabled. |
| SOL detection rule query | 10,000 characters | Rule | The rule cannot be saved. |
| SOL detection rule schedule | 5 minutes to 24 hours | Rule | The rule cannot be saved. |
| SOL detection rule search window | 1 hour to 24 hours | Rule | The rule cannot be saved. |
| Rows per SOL detection rule run | 10,000 | Run | Only the first 10,000 rows are evaluated. |
| Alerts per SOL detection rule run | 150 | Run | Further alerts are not raised. |
| Failing SOL detection rule | 3 consecutive failed runs over at least 1 hour | Rule | The rule is disabled. |
| Correlation rule timespan | 24 hours | Rule | The rule cannot be saved. |
| Events attached to a correlation alert | 1,000 | Alert | Only the 1,000 earliest events by `@timestamp` are attached. See [Correlation alerts keep at most 1,000 events](/xdr/FAQ/Alerts_qa.md#correlation-alerts-keep-at-most-1000-events). |
| Late events in a correlation | Rule's timespan plus 3 hours, from the reception of the first event | Correlation | Events received later are not correlated with the previous ones. See [Late events are not correlated after 3 hours](/xdr/FAQ/Alerts_qa.md#late-events-are-not-correlated-after-3-hours). |
| CTI retrohunt | From 5 days before the indicator's validity start, at most 1,000 matching events | Community and indicator | Older events are not searched. Further matches do not raise alerts. |
| Alert storm | 30 distinct alerts in 30 seconds | Rule, or rule and indicator for CTI rules | No alert is raised for 30 minutes. See [Alert Storm Control](/xdr/FAQ/Alerts_qa.md#alert-storm-control). |

## Alerts and cases

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Occurrences | 10 per minute | Alert | Further occurrences in that minute are not added to the alert. The matching events remain searchable. |
| Occurrences with attached events | 100. Only the first occurrence for a correlation alert. | Alert | The **Occurrence** count keeps increasing, but no new event is attached to the alert. See [Events are attached to the first 100 occurrences only](/xdr/FAQ/Alerts_qa.md#events-are-attached-to-the-first-100-occurrences-only). |
| Alerts | 1,000 | Case | No more alerts can be added to the case. Automatic cases stop grouping new alerts. |
| Comments | 500 | Alert, case | No more comments can be added. Delete existing comments to make room. |
| Custom fields | 25 | Alert, case | No more custom fields can be added. |
| Assets displayed | 50 | Case | Further assets are not displayed. |
| Cases updated by a case template at once | 100 | Request | Select fewer cases. |

## Assets

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Detection properties of one type | 50, such as 50 IPv4 addresses | Asset | New detection properties of that type are ignored. |
| Detection properties per asset | 1000 | Asset | New detection properties are ignored |
| Assets created from events | 10,000 hosts and 20,000 accounts per day, after the community's first 90 days | Community | Further assets are not created that day. |
| Tags per asset | 100 | Asset | The change is refused with HTTP 400. |
| Asset properties added to events | 30 | Asset | Only the first 30 properties of the asset are added to its events. The others stay on the asset. |
| CVEs per vulnerability | 500 | Vulnerability | The 500 most severe CVEs, by CVSS score, are kept. |
| Applications reported by the agent | 10,000 per host | Host | Applications with a CPE are kept first. Further applications are not added. |
| Applications not reported by the agent | 14 days | Application | The application is removed from the asset. It comes back if the agent reports it again. |
| Alerts, cases and points of interest in the risk score | Alerts and points of interest: 14 days. Cases: 30 days. | Asset | Their weight in the score goes down over that time and reaches zero at the end. |

Asset connectors have their own rate limits and storage limits: see [Asset connector limits](/xdr/features/modules/reveal_asset_connectors_limits.md).

## Playbooks

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Action runs | 240 per minute | Playbook | The action is refused with HTTP 429. |
| Webhook trigger calls | 15 per minute | Webhook | The call is refused with HTTP 429 and a `Retry-After` header. |
| Steps | 2,000 | Playbook run | The run stops in error. |
| Action duration | 2 hours | Action | The action fails and the playbook follows its error path. |
| Action arguments | 750 KB | Action | The action is refused. |
| Logs | 100 per hour | Trigger, connector | Further non-critical logs are dropped. |
| Revisions kept | 30 | Playbook | Older revisions are deleted. |
| Custom integrations with an asset connector | 10 | Community | The integration cannot be added. |

## Intelligence

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Indicators in IoC Collections | Depends on your plan: see [Understand your subscription](/getting_started/understand_your_subscription.md#defend-plan-comparison) | Community | No more indicators can be added. |
| Objects per feed page | 10,000 in text format, 2,000 in other formats | Request | Above 10,000, the request is refused. In other formats, a page returns at most 2,000 objects. |
| Objects per TAXII page | 2,000 | Request | The request is refused. |

## Accounts, communities and API

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Failed logins | 5 per minute | Email address and IP address | Login is blocked for 30 minutes. |
| Failed two-factor authentication attempts | 5 in 2 minutes | User | Further attempts are refused. |
| Session duration | 15 minutes to 30 days, set by the community | Session | The user is logged out. See [Session duration](/getting_started/session_duration.md). |
| Invitation | Valid for 7 days | Invitation | The invitation expires. Send a new one. |
| API key expiration | Optional, at least 1 day | API key | Requests with the key are refused with HTTP 401. |
| Inactive users | Deactivated after 90 days, when enabled | Community | See [Deactivate inactive users](/getting_started/inactive_users.md). |

## Notifications

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Emails | 10 per hour | Recipient and notification rule | Further emails are not sent. |
| Report attachment | 7 MB | Email | The report is sent without its PDF. |
| Webhook delivery | 30 seconds | Delivery | The notification is not sent again. |

## Elevate

Elevate runs come with your Elevate subscription and are shared by your community and its sub-communities. See [Elevate quota](/xdr/features/modules/elevate_quota.md) to monitor them.

| Limit | Value | Applies to | When reached |
|---|---|---|---|
| Monthly runs | Set by your subscription, reset on the first day of each month (UTC) | Community and its sub-communities | New runs are not started, and alerts show **AI monthly quota limit reached**. |
| Runs allocated to a sub-community | Set by the parent community | Sub-community | Same as the monthly runs. |
| Concurrent runs | 5 alert or case investigations, and 5 triggered agent runs | Community | Further runs wait in the queue. |
| Run duration | 20 minutes for an alert or case investigation, 10 minutes for a notebook task, 30 minutes for a triggered agent | Run | The run ends in error. |
| Queued run | 24 hours | Run | The run expires without starting. |
| Agent instructions | 4,000 characters | Agent | The instructions cannot be saved. |

## Related articles

- [Understand your subscription](/getting_started/understand_your_subscription.md): What each plan includes.
- [Monitor your usage](/getting_started/monitor_your_usage.md): Track your volume, assets and runs.
- [Log volume and fair use](/getting_started/log_volume_and_fair_use.md): How the monthly volume allowance works.
- [Data storage and retention](/xdr/FAQ/data_storage_retention.md): How long Sekoia keeps your events.
