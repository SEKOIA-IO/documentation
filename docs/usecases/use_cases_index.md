# Use cases

Sekoia use cases show how security teams solve concrete operational problems with the platform. Each tutorial starts with a situation you may recognize, shows how to achieve the outcome in Sekoia, and links to detailed product documentation for configuration and reference information.

## Collect and enrich

Choose how to collect endpoint and identity telemetry, then add the context analysts need during an investigation.

* [Choose the right endpoint telemetry strategy for your SOC](collect-enrich/choose_endpoint_telemetry_strategy.md): Combine full telemetry ingestion, on-demand EDR queries, Endpoint Agent collection, and forwarders across a mixed infrastructure.
* [Secure Microsoft Entra ID and Hybrid Identity with Sekoia](collect-enrich/securing-microsoft-entra-id-and-hybrid-identity.md): Collect Entra ID and Active Directory telemetry, synchronize identity context, and prepare response actions for compromised accounts.
* [Synchronize assets with Active Directory](collect-enrich/synchronize_asset_with_ad.md): Consolidate asset identities with data from Active Directory.

## Detect and prioritize

Use organization-specific intelligence and automated alert analysis to improve detection quality and direct analyst attention.

* [Detect threats with your own CTI](detect-prioritize/use_your_own_cti.md): Import indicators into an IOC Collection and use them in detection rules.
* [Reduce alert fatigue with Sekoia Elevate](detect-prioritize/reduce_alert_fatigue_with_elevate.md): Analyze relevant alerts automatically, review the evidence, and keep the final decision with analysts.

## Investigate and respond

Move from individual alerts to coordinated investigations, then apply the response action that fits the incident.

* [Investigate related alerts with cases and playbooks](investigate-respond/investigate_an_incident_from_alert_to_verdict.md): Group alerts, events, tasks, decisions, and case playbooks in one investigation workspace.
* [Export large volumes of events for investigation or compliance](investigate-respond/massive_export.md): Extract a completed event search and send the result to local storage or your own data lake.
* [Implement a blocklist in Sekoia](investigate-respond/implement_blocklist.md): Publish observable values to a firewall or proxy through an IOC Collection feed.

## Connect and automate

Send investigation information to external tools and notify the teams that need to act.

* [Synchronize alerts with an external tool](connect-automate/synchronize_alerts.md): Send alert metadata to an external security or workflow platform.
* [Send notifications to a webhook using a playbook](connect-automate/notifications_using_playbooks.md): Forward alert information to Slack, Microsoft Teams, or another webhook endpoint.

## Operate and optimize

Understand the source of collection volume and choose the right place to reduce unnecessary events.

* [Investigate fair use overusage](operate-optimize/investigate_overusage.md): Identify the community, intake, dialect, or event source responsible for a usage increase.
* [Reduce log volume without losing the signal you need](operate-optimize/log_volume_reduction_strategies.md): Choose the right filtering level for noisy event sources.

## Deploy and validate

Deploy Sekoia in infrastructure that you control and validate the platform before users access it.

* [Deploy and validate Sekoia Self-Hosted in your environment](deploy-validate/deploy_and_validate_self_hosted_restricted_environment.md): Prepare a connected, private, restricted, or air-gapped deployment and validate its platform services.

## Find product details

Use cases explain how to reach an outcome. The product sections contain the configuration steps, field references, permissions, and troubleshooting information behind each workflow.

* [Alerts overview](https://docs.sekoia.com/sekoia-solutions/defend/investigate/alerts): Investigate alerts, events, and cases.
* [Automate](https://docs.sekoia.com/sekoia-solutions/defend/automate): Build and run playbooks.
* [IOC Collections](https://docs.sekoia.com/sekoia-solutions/intelligence/consume/ioccollections): Create collections, import indicators, and expose feeds.
* [Sekoia Elevate](https://docs.sekoia.com/sekoia-solutions/elevate/elevate_overview): Understand Elevate investigations, runbooks, findings, and verdicts.
* [Sekoia Self-Hosted](https://docs.sekoia.com/self-hosted): Overview of the self-hosted deployment model.

## Related articles

* [Alerts overview](https://docs.sekoia.com/sekoia-solutions/defend/investigate/alerts): Overview of investigation workflows.
* [Automate](https://docs.sekoia.com/sekoia-solutions/defend/automate): Overview of playbook automation.
* [IOC Collections](https://docs.sekoia.com/sekoia-solutions/intelligence/consume/ioccollections): Reference for managing indicators and feeds.
* [Sekoia Self-Hosted](https://docs.sekoia.com/self-hosted): Overview of the self-hosted deployment model.
