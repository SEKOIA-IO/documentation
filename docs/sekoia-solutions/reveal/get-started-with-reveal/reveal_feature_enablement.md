# Reveal enablement matrix

This reference describes which data sources are required or optional for each Reveal capability. Use it to identify which sources to configure based on the features you need.

Each column represents a data source. Each row represents a Reveal capability.

| Capability                                      | Passive Asset Discovery                                                 | Event data                                         | Asset Connectors                                                                                             | Sekoia Endpoint Agent                                                                |
| ----------------------------------------------- | ----------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| **Asset context panel**                         | Displays lightly enriched assets                                        | Adds activity, alerts, cases, and timeline context | Creates, merges, and enriches assets with identity, inventory, vulnerability, posture, and ownership context | Creates, merges, and enriches endpoint assets with endpoint context and hygiene data |
| **Asset timeline**                              | Provides assets and lightweight activity-derived context                | Required                                           | Adds source-specific context when available                                                                  | Adds endpoint-specific context when available                                        |
| **Points of Interest**                          | Not applicable                                                          | Required                                           | Not applicable                                                                                               | Adds endpoint context where relevant                                                 |
| **Attack Path Visualization**                   | Enriches assets shown in the graph                                      | Required                                           | Enriches assets shown in the graph                                                                           | Enriches assets shown in the graph                                                   |
| **Endpoint Hygiene**                            | Not applicable                                                          | Not applicable                                     | Possible when supported by the source                                                                        | Primary source when supported                                                        |
| **Vulnerability enrichment**                    | Not applicable                                                          | Not applicable                                     | Primary source when supported                                                                                | Possible depending on enabled capabilities                                           |
| **Asset creation, enrichment, and unification** | Lightweight creation, merging, and enrichment from observed identifiers | Required for Passive Asset Discovery               | Deep creation, merging, and enrichment from external systems                                                 | Deep creation, merging, and enrichment from external systems                         |
| **Defense Coverage**                            | Populates "Seen by"                                                     | Not applicable                                     | Populates "Asset Connectors"                                                                                 | Populates "Seen by"                                                                  |

## Related links

* [Reveal](../reveal_index.md): Reveal overview and full list of capabilities.
* [Getting started with Reveal](reveal_getting_started.md): Recommended setup order for all Reveal data sources.
* [Troubleshoot Reveal](https://docs.sekoia.com/faq-and-troubleshooting/reveal_troubleshoot): General troubleshooting for missing Reveal data.
* [Create an asset connector](../asset-connectors/reveal_asset_connectors_create.md): How to configure a connector from the integration catalog.
* [Understand passive asset discovery](reveal_asset_discovery.md): Overview of the asset records created from supported telemetry.
* [Map asset connector data to asset categories](../asset-connectors/reveal_asset_connector_category_mapping.md): Reference for the categories and properties assigned by asset connectors.
* [Asset context panel](../../defend/investigate/asset_context_panel.md): Core investigation surface for all clients.
* [Points of Interest](../investigate-assets/points_of_interest.md): How Reveal surfaces behavioral anomalies on assets.
* [Endpoint Hygiene](../investigate-assets/reveal_hygiene.md): How to read and interpret hygiene signals.
* [Vulnerability enrichment](../investigate-assets/reveal_vulnerabilities.md): How CVE exposure data is aggregated and scored.
* [Attack Path Visualization](../investigate-assets/attack_path_visualization.md): How to navigate the attack path graph.
