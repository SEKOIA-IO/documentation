# Integrations

Use this section to connect external sources and services to the Sekoia SOC platform. Find the documentation you need to ingest data, configure intakes, run actions on third-party services, develop custom integrations, and use the Sekoia MCP Server with AI assistants.

Start with the section that matches your use case.

## Ingestion methods

[Ingestion methods](/integration/ingestion_methods/index.md) explain how to send or collect data for the Sekoia SOC platform.

Depending on the source, you can use:

- [HTTPS](/integration/ingestion_methods/https/overview.md)
- [Syslog](/integration/ingestion_methods/syslog/overview.md)
- [NetFlow](/integration/ingestion_methods/netflow/sekoiaio_netflow_concentrator.md)
- [Cloud and SaaS storage](/integration/ingestion_methods/cloud_saas/overview.md)

Each method includes the required configuration, setup steps, and examples.

## Intake categories

[Intake categories](/integration/categories/overview.md) organize the formats used to collect and process logs.

Browse the available categories by source type, including endpoint, network, email, and other technologies. Each category provides the configuration details required to collect and parse data.

## Automation categories

[Automation actions](/integration/action_library/overview.md) let you interact with third-party services from the Sekoia SOC platform.

Use this section to find available actions, review their parameters, and configure them in your workflows.

## Asset categories

[Asset categories](/integration/assets_categories/overview.md) document asset connectors that synchronize devices, users, vulnerabilities, and software from external sources into the Sekoia SOC platform.

Browse the categories to find asset connectors and their configuration requirements. Each page includes the permissions and integration-specific setup steps required to synchronize asset data.

## Develop an integration

[Developing an integration](/integration/develop_integration/overview.md) explains how to extend the capabilities of the Sekoia SOC platform.

The guide covers the integration framework, development workflow, and contribution requirements.

## MCP Server

The [Sekoia MCP Server](/integration/mcp/overview.md) gives AI assistants such as Claude Code read-only access to your Sekoia data through the Model Context Protocol.

The Sekoia MCP Server is currently in Early Access and is available only to Beta testers.

Use the Sekoia plugins to:

- query threat intelligence;
- generate intelligence reports;
- inspect telemetry;
- work with alerts and cases;
- run SOL queries using natural language.


## FAQ

The [Integrations FAQ](/integration/faq/overview.md) is under construction and covers common questions about integration setup, configuration, and troubleshooting.

Use it when you need a quick answer or when a configuration does not behave as expected.

## External resources

- [Integration roadmap](https://roadmap-integrations.sekoia.io/tabs/18-coming-next/tabs/5-under-consideration): See planned and proposed integrations.
- [Integrations changelog](https://changelog.sekoia.com/?type=t650d50f380b21): Track new integrations, updates, and bug fixes.
- [Intake Catalog on GitHub](https://github.com/SEKOIA-IO/intake-formats): Review intake formats, parsers, metadata, and tests, or contribute to the project.
- [Automation Library on GitHub](https://github.com/SEKOIA-IO/automation-library): Browse automation modules or contribute a new one.

## Related articles

[Ingestion methods](/integration/ingestion_methods/index.md): Overview of the methods used to send or collect data.

[Intake categories](/integration/categories/overview.md): Overview of the categories used to collect and process logs.

[Automation actions](/integration/action_library/overview.md): Reference for actions available for third-party services.

[Asset categories](/integration/assets_categories/overview.md): Overview of asset connectors and their configuration requirements.

[Develop an integration](/integration/develop_integration/overview.md): How to create and contribute a custom integration.

[Integrations FAQ](/integration/faq/overview.md): Overview of common integration questions and troubleshooting topics.

[Sekoia MCP Server](/integration/mcp/overview.md): How to connect AI assistants to Sekoia data and workflows.
