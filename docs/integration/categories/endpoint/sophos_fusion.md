uuid: c4ebb6b1-bd6d-4e8b-a191-cca754c03a95
name: Sophos Fusion [BETA]
type: intake

## Overview

Sophos Fusion is the security operations platform of Sophos XDR and Sophos MDR, and the successor of Sophos Central. Sophos is gradually upgrading its XDR and MDR tenants to Sophos Fusion, where the `Security Operations` interface replaces the Threat Analysis Center.

This integration collects the detections of `Security Operations` through the Sophos Detections GraphQL API. It replaces the deprecated [Sophos Threat Analysis Center](../network_security/sophos_threat_analysis_center.md) integration for the tenants upgraded to Sophos Fusion.

{% hint style="warning" %}
Important note - This format is currently in beta. We highly value your feedback to improve its performance. Please report any detection that is not parsed correctly.
{% endhint %}

- **Vendor**: Sophos
- **Supported environment**: SaaS
- **Detection based on**: Alert
- **Supported application or feature**: Process monitoring, File monitoring, Windows Registry, Network intrusion detection system, Authentication logs, Email gateway

## Which Sophos integration to use

| Your Sophos tenant | Integration to use |
| --- | --- |
| Upgraded to Sophos Fusion: the console shows `Security Operations` | **Sophos Fusion** (this page) |
| Not upgraded yet: the console shows `Threat Analysis Center` | [Sophos Threat Analysis Center](../network_security/sophos_threat_analysis_center.md) (deprecated), until the upgrade |
| Any | [Sophos EDR](sophos_edr.md), to collect the endpoint events and alerts. It is not affected by the upgrade. |

Sophos upgrades the tenants without notice on the API side, and tenants onboarded recently start directly on Sophos Fusion. Check your console before you create the intake.

## Configure

### Prerequisites

- A Sophos tenant upgraded to Sophos Fusion, with an active Sophos XDR or Sophos MDR license. An expired license stops the detections.
- Access to the Sophos console of the tenant (`https://fusion.sophos.com`) with the permission to create API credentials.

### Create an API credential

In the Sophos console of the tenant:

1. Go to `Global Settings` > `API Credentials Management`.
2. Click `Add Credential`.
3. Type a name, select the role `Service Principal ReadOnly`, then click `Add`.
4. In the `API Credential Summary`, copy the `Client ID` and the `Client Secret`. The secret is shown only once.

{% hint style="info" %}
- The credential must be created on the tenant itself: partner and organization credentials are not supported. If you manage several tenants, repeat this procedure on each tenant.
- No role is specific to Sophos Fusion. `Service Principal ReadOnly` is enough for this integration, the [Sophos EDR](sophos_edr.md) integration and the Sophos asset connectors.
{% endhint %}

### Create the intake

1. Go to the [intake page](https://app.sekoia.io/operations/intakes) and create a new intake from the format `Sophos Fusion`.
2. Set the intake account: type a name and paste the `client_id` and `client_secret` copied from the Sophos console.

    {% hint style="info" %}
    Keep the default values of the other settings:

    - `api_host`: `https://api.central.sophos.com`
    - `oauth2_authorization_url`: `https://id.sophos.com/api/v2/oauth2/token`
    - `graphql_api_url`: `https://api.taegis.sophos.com`, used for all the Sophos data regions
    {% endhint %}

3. Set the intake configuration:
    - `frequency`: interval between two collections, in seconds. Default is `60`.
    - `min_severity` (optional): only collect the detections with a severity greater than or equal to this value, from `0` to `1`. Leave it empty to collect all the detections.

On its first start, the connector collects the detections of the last 24 hours. It then searches each new time window with a 5-minute overlap, to catch late detections, and skips the detections it already forwarded.

### Switch from the Sophos Threat Analysis Center integration

When the Sophos console of a tenant shows the upgrade to Sophos Fusion:

1. Create a `Sophos Fusion` intake as described above. You can reuse the API credential, but its role must include `Service Principal ReadOnly`: a `Service Principal Forensics` credential is not enough.
2. Check that the detections arrive in the new intake.
3. Delete the `Sophos Analysis Threat Center` intake. On an upgraded tenant, it no longer receives new IoCs.

### Check the collection

1. In the Sophos console, open `Security Operations` > `Detections` to list the detections of the tenant, with their severity (`Critical`, `High`, `Medium`, `Low`, `Info`) and threat score (0–10).
2. In Sekoia.io, open the [events page](https://app.sekoia.io/operations/events) and search for `sekoiaio.intake.uuid:"<intake UUID>"` using the UUID of your Sophos Fusion intake.
3. Compare the collected events with the detections of the console. The Sophos severity, from `0` to `1`, is set in `event.severity` on a scale from `0` to `100`.

### Troubleshooting

| Symptom | Checks |
| --- | --- |
| `401` error | The `client_id` or the `client_secret` is wrong, or the credential was deleted. |
| `403` error | The role of the credential does not include `Service Principal ReadOnly`, or the XDR / MDR license has expired (`Licenses` page of the console). |
| `429` error | The Sophos API rate limit is reached, for example when several integrations share the same credential. The connector retries on the next cycle. |
| `5xx` error | Error on the Sophos side. The connector retries on the next cycle. |
| No event, no error | Check that the tenant is upgraded to Sophos Fusion and that `Security Operations` > `Detections` lists detections. If `min_severity` is set, check that the detections reach this severity. |

{!_shared_content/operations_center/integrations/generated/c4ebb6b1-bd6d-4e8b-a191-cca754c03a95_sample.md!}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{!_shared_content/operations_center/integrations/generated/c4ebb6b1-bd6d-4e8b-a191-cca754c03a95.md!}

## Further Readings

- [Migrating to Sophos Fusion APIs](https://developer.sophos.com/migrate-to-fusion/)
- [Sophos Detections GraphQL API](https://developer.sophos.com/detections-graphql/)
- [Sophos Detections search](https://developer.sophos.com/detections-graphql-search/)
- [Sophos API rate limits](https://developer.sophos.com/concepts/rate-limits/)
