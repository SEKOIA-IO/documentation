# Reveal overview

Reveal is a Sekoia add-on module that adds asset intelligence to your investigation workflows. It enriches the [asset context panel](https://docs.sekoia.com/xdr/features/investigate/asset_context_panel/) with vulnerability data, endpoint hygiene, behavioral signals, and attack path analysis.

Use Reveal to answer questions that alerts alone cannot answer:

* What is this asset, and is it vulnerable or poorly protected?
* What activity has occurred around it recently?
* Which other assets could it put at risk?

Security teams investigate in two directions. Reactive investigations start from an alert, case, or detection. Proactive investigations start from a risk or exposure question. Reveal supports both by giving analysts the context they need to understand what an asset is, how it is protected, and what it connects to.

### What Reveal provides

| Capability                                                                                      | Description                                                                                                                    |
| ----------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------ |
| [Asset context panel](investigate-assets/reveal-asset-context-panel.md)                         | Extends the core panel with hygiene, vulnerabilities, security controls, points of interest, and attack path visualization     |
| [Asset Connectors](asset-connectors/reveal-asset-connectors-create.md)                          | Connects external systems such as EDR tools, vulnerability scanners, and identity providers to create and enrich asset records |
| [Points of Interest](investigate-assets/points-of-interest.md)                                  | Surfaces behavioral anomalies on assets that may not trigger alerts, such as unusual authentication patterns or rare locations |
| [Endpoint Hygiene](investigate-assets/reveal-hygiene.md)                                        | Shows firewall and disk encryption status for host assets                                                                      |
| [Vulnerability enrichment](investigate-assets/reveal-vulnerabilities.md)                        | Lists known CVE exposures affecting an asset, aggregated from connected scanners                                               |
| [Security controls](investigate-assets/reveal-security-controls.md)                             | Shows which detection and protection technologies cover an asset and where gaps exist                                          |
| [Application discovery](investigate-assets/reveal-applications.md)                              | Lists software installed on an asset and maps each application to the CVEs that affect it                                      |
| [Attack Path Visualization](investigate-assets/attack-path-visualization.md)                    | Maps relationships between assets to help analysts assess lateral movement risk and blast radius                               |
| [Asset risk scoring](investigate-assets/asset-risk-scoring.md)                                  | Calculates an asset-level security priority from persistent exposure, recent activity, and configured asset criticality.       |
| [Passive Asset Discovery](get-started-with-reveal/reveal-asset-discovery.md)                    | Creates, merges, and lightly enriches assets from supported telemetry                                                          |
| [Asset connector category mapping](asset-connectors/reveal-asset-connector-category-mapping.md) | Reference for the categories and account properties assigned by asset connectors                                               |

## How Reveal fits into your workflows

Reveal is designed to enrich the workflows analysts already use.

During a **reactive investigation**, an analyst starts from an alert or case. Reveal adds context about the involved asset: its identity, posture, exposure, recent activity, and relationships, so the analyst can assess priority, scope, and impact without pivoting to external tools.

During a **proactive investigation**, an analyst looks for assets that may require attention before an incident occurs. Reveal surfaces vulnerable, poorly protected, or unusually active assets so teams can prioritize remediation early.

## Get started

To enable and configure Reveal, follow the [Getting started with Reveal](get-started-with-reveal/reveal-getting-started.md) guide. It describes the required data sources, the recommended setup order, and how to validate each capability.

## Related links

* [Assets](../defend/collect/assets.md): Overview of the asset model shared by all Sekoia SOC platform users, including asset types, categories, criticality, and asset properties.
* [Detection — IOC detection](../defend/detect/iocdetection.md): Overview of detection capabilities in Sekoia, including rule-based and analytics-driven approaches.
* [Integration — Asset categories](https://docs.sekoia.com/integrations/assets_categories/overview): Reference for asset connector categories and integration setup.
