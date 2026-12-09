# Secure Microsoft Entra ID and Hybrid Identity with Sekoia

Microsoft Entra ID generates identity signals across cloud and on-premises environments. This use case shows how to collect those signals, add identity context, and connect detections to containment actions in Sekoia.

## When identity activity needs context

Your organization relies on Microsoft Entra ID for authentication while some users, servers, and domain controllers remain connected to on-premises Active Directory. A suspicious sign-in may be visible in the cloud, but analysts need the related user, group, device, and authentication context before they can decide whether to contain the account.

## Do it in Sekoia

Combine Entra ID telemetry, identity asset synchronization, Active Directory coverage, detection rules, investigation context, and response playbooks. Choose Event Hubs for broad, near-real-time coverage or Microsoft Graph API for smaller environments where polling is acceptable.

## Before you start

* You can create intakes, asset connectors, and playbooks in your Sekoia workspace.
* For Event Hubs collection, you can create a Resource Group, an Event Hubs Namespace, an Event Hub, and a Storage Account in Azure, and configure diagnostic settings in the Microsoft Entra admin center.
* For Graph API collection and the Microsoft Entra ID Asset Connector, you can register an application in the Microsoft Entra admin center and grant admin consent for the required API permissions.
* For on-premises coverage, you have a supported method to forward Windows Security Event Logs from your Domain Controllers, such as the Sekoia Endpoint Agent or Windows log collection.
* Optionally, you have the Reveal module for Points of Interest and asset risk scores, and Elevate for automated alert investigations.

## How the workflow works

Use Sekoia to secure your **Microsoft Entra ID** environment by combining three capabilities:

* **Combine telemetry with identity context:** Stream Entra ID telemetry through Azure Event Hubs, or poll it through Microsoft Graph API for smaller environments. Use the **Microsoft Entra ID Asset Connector** to synchronize user and group context, and collect on-premises Active Directory telemetry to reduce visibility gaps.
* **Manage alert fatigue and false positives:** Combine sign-in and audit logs, Entra ID risk telemetry, detection rules, Points of Interest, Alert Filters and Elevate investigations to improve triage quality.
* **Contain compromised accounts:** Correlate activity across the systems associated with a user asset, then use Sekoia playbooks to revoke sign-in sessions, disable the account, reset the password or remove a malicious application.

Use this guide to design and deploy a Microsoft Entra ID monitoring architecture on the **Sekoia SOC platform**. Cover log ingestion, identity context synchronization, hybrid Active Directory correlation, Reveal investigation context, Elevate investigations and automated containment.

## Reference architecture

Combine event and alert ingestion with identity context synchronization and on-premises Active Directory telemetry:

![Microsoft Entra ID integration](../.gitbook/assets/entra_id_integration_architecture.png)

## Implementation approaches

### Stream logs through Azure Event Hubs

Use Azure Event Hubs when you need near-real-time event streaming and broad coverage of Microsoft Entra ID log categories.

1. **Provision Azure infrastructure:** Create a Resource Group, an **Event Hubs Namespace**, an **Event Hub** and a dedicated **Storage Account** for checkpoint tracking. Use the automated templates in the [Microsoft Entra ID integration guide](https://docs.sekoia.com/integrations/categories/iam/entra_id) when appropriate.
2. **Configure Entra ID diagnostic settings:** In the Microsoft Entra admin center, route the log categories that match your detection scope to your Event Hub. Include sign-in, audit, provisioning, risk, service principal, managed identity and Microsoft Graph activity logs when they are available and relevant to your environment.
3. **Create the intake in Sekoia:** Create a Microsoft Entra ID intake and provide the Event Hub name, connection string, consumer group and the Storage Account and container parameters required for checkpoint tracking.

Use the exact diagnostic category names shown in your Azure tenant. For example, Microsoft Entra risk events can appear under the `UserRiskEvents` category.

### Poll logs through Microsoft Graph API

Use Microsoft Graph API when you want a simpler setup for a smaller environment and can accept polling latency and narrower event coverage.

1. **Register an application in Entra ID:** Create an App Registration in the Microsoft Entra admin center and generate a client secret.
2. **Grant API permissions:** Grant the permissions required by the integration and provide admin consent. The Graph API log collector currently requires `AuditLog.Read.All`.
3. **Configure the Sekoia intake:** Create a [Microsoft Entra ID via Graph API intake](https://docs.sekoia.com/integrations/categories/iam/entra_id_graph_api) using your Tenant ID, Client ID and Client Secret.

The Graph API integration is intended for smaller environments. It collects a narrower set of event types than the Event Hubs integration, including interactive and federated sign-ins, provisioning events and audit logs.

### Synchronize identity context with the Microsoft Entra ID Asset Connector

Use the [Microsoft Entra ID Asset Connector](https://docs.sekoia.com/integrations/assets_categories/user/microsoft_entra_id) to periodically synchronize directory context alongside your log ingestion.

1. **Configure directory read permissions:** Grant the permissions required to read user profiles, groups, group memberships, directory data and authentication methods:
   * `User.Read.All`
   * `Group.Read.All`
   * `GroupMember.Read.All`
   * `Directory.Read.All`
   * `UserAuthenticationMethod.Read.All`
   * `AuditLog.Read.All`
2. **Enable the Asset Connector in Sekoia:** Create a Microsoft Entra ID user asset connector and provide your Tenant ID, Client ID and Client Secret.
3. **Use the identity context during investigations:** Review attributes such as department, job title, group membership, account status and authentication methods in your asset context.
4. **Use Reveal where appropriate:** Reveal can display behavioral Points of Interest and asset-level risk scores when you have the Reveal module, relevant authentication telemetry and sufficient history. Do not interpret the asset risk score as a breach probability or as a user risk score.

### Extend coverage to on-premises Active Directory

Collect on-premises Active Directory telemetry to reduce the visibility gap between cloud authentication and domain activity.

1. **Collect Domain Controller telemetry:** Forward Windows Security Event Logs and, where deployed, Sysmon logs from your Domain Controllers to Sekoia using the Sekoia Endpoint Agent, Windows log collection or another supported forwarding method.
2. **Normalize cloud and on-premises events:** Use the relevant Sekoia intake and parser to normalize Entra ID and Windows events. Cross-environment identity correlation depends on consistent detection properties such as UPN, email address, username or SID.
3. **Synchronize user assets:** Use the [Microsoft Active Directory user asset connector](https://docs.sekoia.com/integrations/assets_categories/user/microsoft_ad_user) or the [Synchronize Assets with an Active Directory workflow](synchronize_asset_with_ad.md). Map reliable detection properties so Sekoia can merge records that represent the same user.

## Sizing and cost considerations

Microsoft Entra ID logs generally generate a more predictable volume than endpoint or firewall telemetry. Size your Azure Event Hubs deployment using your peak event rate, event size, partition count, retention requirements and expected egress.

* **Estimate throughput units:** One throughput unit provides up to 1 MB/s or 1,000 events/s, whichever comes first, for Event Hubs ingress.
* **Configure partitions and limits:** Match the partition count and throughput capacity to your expected peak volume, and set a maximum for automatic scaling.
* **Enable Auto-inflate when needed:** Auto-inflate can increase throughput units during traffic peaks. Set a maximum and monitor the resulting Azure cost.
* **Select relevant diagnostic categories:** Enable the categories that match your detection scope, such as `SignInLogs`, `AuditLogs`, `NonInteractiveUserSignInLogs`, `ServicePrincipalSignInLogs`, provisioning logs and risk events.

## Detection, false-positive management, and automated response

### Combine Entra telemetry, detection rules, and Reveal context

Use several layers of detection and investigation:

1. **Ingest Entra risk and audit telemetry:** Collect the Entra risk and audit events available through your selected integration and license level.
2. **Use built-in detection rules:** Use the Sekoia detection catalog to identify activity such as impossible travel, suspicious OAuth consent, MFA method changes and anomalous privilege assignments when the required telemetry is available.
3. **Use Points of Interest:** Reveal surfaces behavioral signals such as unusual login times and rare login locations. PoIs support investigation and prioritization; they do not confirm malicious activity on their own.
4. **Query Reveal data with SOL:** Use the `asset_poi` data source to query Points of Interest. Use `asset_risk_scores` to query the current risk score of an asset. Use `asset_risk_score_history` when you need to analyze the events that changed the score.

For example, you can create a custom detection that identifies several Points of Interest affecting the same user asset within a defined time window:

```sol
asset_poi
| where created_at >= ago(24h)
| aggregate nb_poi=count_distinct(poi_name) by asset_uuid
| where nb_poi >= 3
```

### Reduce false positives with alert filters and Elevate

Use [Alert Filters](https://docs.sekoia.com/sekoia-solutions/defend/detect/rules_catalog) to exclude known benign event patterns from alert generation while retaining the underlying telemetry for hunting and forensic investigations. Apply filters carefully, review their scope and monitor their expiration.

Use [Elevate](https://docs.sekoia.com/sekoia-solutions/elevate/elevate_overview) to investigate alerts automatically. Elevate can:

* assess the relevance of an alert and the likelihood of a false positive;
* collect and correlate evidence across the available data sources;
* enrich findings with threat intelligence and asset context;
* produce an AI-generated verdict, confidence score and investigation report.

The investigation depth depends on the telemetry you ingest, the assets Sekoia can resolve and the runbook associated with the detection. Review and validate the verdict before taking a destructive response action.

### Automate containment and enrichment playbooks

Use the verified actions in the [Microsoft Entra ID Action Library](https://docs.sekoia.com/integrations/action_library/iam/microsoft-entra-id) to build enrichment and containment playbooks.

**Containment and remediation actions:**

* `Revoke Sign in`: Invalidates the refresh tokens issued to applications for a user. Pair this action with account disablement or a password reset when you need stronger containment.
* `Disable User`: Prevents new Entra ID sign-ins for the user. Pair it with `Revoke Sign in` to reduce the lifetime of existing sessions and refresh tokens.
* `Reset User Password`: Resets the password and can force a password change at the next sign-in, depending on the action parameters.
* `Delete app`: Deletes the specified Microsoft Entra application object. Validate the object ID and associated service principal before executing this action.
* `Enable User`: Restore access only after you complete remediation and validate the account.

**Investigation and context enrichment actions:**

* `Get User`: Retrieve user profile metadata, department, job title and account status.
* `Get SignIns`: Retrieve recent sign-in history for the user.
* `Get User Authentication Methods`: Review registered authentication methods and MFA-related information.

Use separate Entra ID applications for read-only collection and write-capable response actions where possible. Grant only the permissions required by each intake, connector or action. Add an approval step before destructive actions such as disabling a user, resetting a password or deleting an application.

For custom workflows, use generic HTTP actions or the Sekoia Automation SDK when you need to call an Entra ID API endpoint that is not available in the action library. Validate the required permissions and governance controls before enabling the workflow.

## Result

Sekoia now collects Microsoft Entra ID and on-premises Active Directory telemetry, enriches it with identity context, and connects detections to investigation and containment playbooks. Analysts can review a suspicious sign-in with the related user, group, and authentication context before they decide whether to contain the account.

## Related articles

* [Microsoft Entra ID via Azure Event Hubs](https://docs.sekoia.com/integrations/categories/iam/entra_id): Configure Event Hubs to collect Microsoft Entra ID telemetry.
* [Microsoft Entra ID via Graph API](https://docs.sekoia.com/integrations/categories/iam/entra_id_graph_api): Configure polling-based collection for smaller environments.
* [Microsoft Entra ID Asset Connector](https://docs.sekoia.com/integrations/assets_categories/user/microsoft_entra_id): Synchronize Entra ID users, groups and authentication context.
* [Microsoft Active Directory user asset connector](https://docs.sekoia.com/integrations/assets_categories/user/microsoft_ad_user): Synchronize on-premises Active Directory user assets.
* [Synchronize Assets with an Active Directory](synchronize_asset_with_ad.md): Merge and enrich user assets using your Active Directory data.
* [Discover Points of Interest](https://docs.sekoia.com/sekoia-solutions/reveal/investigate-assets/points_of_interest): Investigate behavioral signals surfaced by Reveal.
* [Asset risk scoring](https://docs.sekoia.com/sekoia-solutions/reveal/investigate-assets/asset_risk_scoring): Understand how Reveal calculates and displays asset priority.
* [Reference: `asset_poi` and `asset_risk_scores` data sources](https://docs.sekoia.com/sekoia-solutions/defend/investigate/sol_ref_datasources): Query Points of Interest and current asset risk scores with SOL.
* [Elevate overview](https://docs.sekoia.com/sekoia-solutions/elevate/elevate_overview): Investigate alerts with AI-generated findings, verdicts and confidence scores.
* [Microsoft Entra ID Action Library](https://docs.sekoia.com/integrations/action_library/iam/microsoft-entra-id): Automate Entra ID enrichment, containment and remediation actions.
