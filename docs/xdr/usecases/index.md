# Use cases

Sekoia use cases show how security teams solve concrete operational problems with the platform. Each tutorial starts with a situation you may recognize, shows how to achieve the outcome in Sekoia, and links to detailed product documentation for configuration and reference information.

## Collect and enrich

Choose how to collect endpoint and identity telemetry, then add the context analysts need during an investigation.

- [Choose the right endpoint telemetry strategy for your SOC](/xdr/usecases/choose_endpoint_telemetry_strategy.md): Combine full telemetry ingestion, on-demand EDR queries, Endpoint Agent collection, and forwarders across a mixed infrastructure.
- [Secure Microsoft Entra ID and Hybrid Identity with Sekoia](/xdr/usecases/securing-microsoft-entra-id-and-hybrid-identity.md): Collect Entra ID and Active Directory telemetry, synchronize identity context, and prepare response actions for compromised accounts.
- [Synchronize assets with Active Directory](/xdr/usecases/playbook/synchronize_asset_with_ad.md): Consolidate asset identities with data from Active Directory.

## Detect and prioritize

Use organization-specific intelligence and automated alert analysis to improve detection quality and direct analyst attention.

- [Detect threats with your own CTI](/xdr/usecases/use_your_own_cti.md): Import indicators into an IOC Collection and use them in detection rules.
- [Reduce alert fatigue with Sekoia Elevate](/xdr/usecases/reduce_alert_fatigue_with_elevate.md): Analyze relevant alerts automatically, review the evidence, and keep the final decision with analysts.
- [Choose the right CTI source scope for your security workflow](/xdr/usecases/choose_cti_source_scope_for_an_operational_feed.md): Decide between the complete feed and a source-filtered feed, then match sources and formats to the consuming tool.

## Investigate and respond

Move from individual alerts to coordinated investigations, then apply the response action that fits the incident.

- [Investigate related alerts with cases and playbooks](/xdr/usecases/investigate_an_incident_from_alert_to_verdict.md): Group alerts, events, tasks, decisions, and case playbooks in one investigation workspace.
- [Export large volumes of events for investigation or compliance](/xdr/usecases/massive_export.md): Extract a completed event search and send the result to local storage or your own data lake.
- [Implement a blocklist in Sekoia](/xdr/usecases/playbook/implement_blocklist.md): Publish observable values to a firewall or proxy through an IOC Collection feed.

## Connect and automate

Send investigation information to external tools and notify the teams that need to act.

- [Synchronize alerts with an external tool](/xdr/usecases/playbook/synchronize_alerts.md): Send alert metadata to an external security or workflow platform.
- [Send notifications to a webhook using a playbook](/xdr/usecases/playbook/notifications_using_playbooks.md): Forward alert information to Slack, Microsoft Teams, or another webhook endpoint.

## Operate and optimize

Understand the source of collection volume and choose the right place to reduce unnecessary events.

- [Investigate fair use overusage](/xdr/usecases/playbook/investigate_overusage.md): Identify the community, intake, dialect, or event source responsible for a usage increase.
- [Reduce log volume without losing the signal you need](/xdr/usecases/playbook/log_volume_reduction_strategies.md): Choose the right filtering level for noisy event sources.

## Deploy and validate

Deploy Sekoia in infrastructure that you control and validate the platform before users access it.

- [Deploy and validate Sekoia Self-Hosted in your environment](/xdr/usecases/deploy_and_validate_self_hosted_restricted_environment.md): Prepare a connected, private, restricted, or air-gapped deployment and validate its platform services.

## Find product details

Use cases explain how to reach an outcome. The product sections contain the configuration steps, field references, permissions, and troubleshooting information behind each workflow.

- [Alerts overview](/xdr/features/investigate/alerts.md): Investigate alerts, events, and cases.
- [Orchestrate](/xdr/features/automate/index.md): Build and run playbooks.
- [IOC Collections](/cti/features/consume/ioccollections.md): Create collections, import indicators, and expose feeds.
- [Sekoia Elevate](/xdr/features/modules/elevate_overview.md): Understand Elevate investigations, runbooks, findings, and verdicts.
- [Sekoia Self-Hosted](/self_hosted/index.md): Overview of the self-hosted deployment model.

## Related articles

- [Alerts overview](/xdr/features/investigate/alerts.md): Overview of investigation workflows.
- [Orchestrate](/xdr/features/automate/index.md): Overview of playbook automation.
- [IOC Collections](/cti/features/consume/ioccollections.md): Reference for managing indicators and feeds.
- [Sekoia Self-Hosted](/self_hosted/index.md): Overview of the self-hosted deployment model.
