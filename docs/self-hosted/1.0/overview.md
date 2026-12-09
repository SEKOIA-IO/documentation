# Sekoia Self-Hosted 1.0

This is the documentation for Sekoia Self-Hosted **1.0**, up to its latest patch release, **1.0.2**. It describes the configuration keys, CLI commands, and behavior of this release only. For what each patch release changes, see the [release notes](release-notes.md).

For what Sekoia Self-Hosted is and who it is for, see the [section introduction](../overview.md). To check whether a more recent release is available, see [Documentation versions](../versions.md).

## Quick start path

If you are new to Sekoia Self-Hosted, follow this sequence:

1. Read the [Reference architecture](architecture/architecture.md) to understand the platform topology.
2. Validate your infrastructure against the [Technical requirements](deployment/deployment-prerequisites.md) and [Network requirements](deployment/network-requirements.md).
3. Prepare your `config.yml` with [Configure the deployment](deployment/deployment-configuration.md).
4. Follow the [Deploy the platform](deployment/deployment-guide.md) guide.
5. Create your first user with the [Set up the first administrator account](operations/first-login.md) guide.
6. Import the threat intelligence with the [Import the CTI database](operations/import-cti-database.md) guide.
7. Turn on the platform backups with the [Back up the platform](operations/backups.md) guide.
8. Get familiar with the [self-hosted-controller (SHC) interface](operations/controller-interface.md) for day-to-day interactive operations.
9. Set up continuous monitoring using the [Monitor your platform](monitoring/monitoring-guide.md) guide.
10. Run [platform diagnostics](monitoring/run-diagnostics.md) to validate service health.

## Documentation map

### Architecture

| Document | What you will find |
| :--- | :--- |
| [Reference architecture](architecture/architecture.md) | Platform components, infrastructure topology, node roles, high availability design, and data workflow. |

### Deployment

| Document | What you will find |
| :--- | :--- |
| [Technical requirements](deployment/deployment-prerequisites.md) | Hardware, OS, storage, network, and operational requirements before you begin. |
| [Network requirements](deployment/network-requirements.md) | Full table of required network flows, ports, and protocols. |
| [The deployment process](deployment/deployment-process.md) | High-level overview of the deployment engine, execution modes, and lifecycle operations. |
| [Deploy the platform](deployment/deployment-guide.md) | Step-by-step installation: download, verification, initialization, and post-deployment validation. |
| [Upgrade the platform](deployment/upgrade-guide.md) | Target-version configuration, upgrade steps, and failure recovery. |
| [Configure the deployment](deployment/deployment-configuration.md) | Copyable `config.yml` starter configuration and explanations for every required field. |

### Operations

| Document | What you will find |
| :--- | :--- |
| [Set up the first administrator account](operations/first-login.md) | How to provision the first administrator account and configure initial access. |
| [Use the self-hosted-controller (SHC) interface](operations/controller-interface.md) | The interactive self-hosted-controller (SHC) interface: command input, node, cluster and storage views, and diagnostics. |
| [Import the CTI database](operations/import-cti-database.md) | How to import the Sekoia CTI database into the platform with the SHC. |
| [Back up the platform](operations/backups.md) | How to turn on the backups of Vault, PostgreSQL, ArangoDB, and ClickHouse, trigger a backup, check the backup status, and restore from a backup. |
| [Update the security content](operations/update-security-content.md) | How to update the detection rules and intake formats after the installation. |
| [Apply a configuration change](operations/apply-configuration-change.md) | How to change `config.yml` after the installation and apply it with an idempotent run of `Install`, and what the run restarts. |
| [Rotate the certificate and credentials](operations/rotate-certificate-and-credentials.md) | How to replace the platform TLS certificate and credentials, then restart the platform services to load them. |
| [Patch and restart the nodes](operations/node-maintenance.md) | How to patch the nodes one at a time without an outage, and how to run a cold restart of the whole cluster. |
| [Reset or destroy the platform](operations/reset-platform.md) | How to delete the platform workloads and keep the cluster, or destroy the platform and wipe the storage disks before a reinstallation. |

### Monitoring and troubleshooting

| Document | What you will find |
| :--- | :--- |
| [Monitor your platform](monitoring/monitoring-guide.md) | Observability stack overview, daily monitoring workflows, and self-hosted-controller (SHC) diagnostic command reference. |
| [Run platform diagnostics](monitoring/run-diagnostics.md) | How to run targeted Prometheus health checks for platform services. |
| [Platform alerts reference](monitoring/platform-alerts.md) | Every platform alert by group, with its severity, its impact, and the diagnostic to run. |
| [Debug your deployment](troubleshooting/debug-tool.md) | Full self-hosted-controller (SHC) debug command reference with remediation guidance and log collection for support. |

### Release information

| Document | What you will find |
| :--- | :--- |
| [Release notes v1.0](release-notes.md) | Content of the release, feature scope, and functional constraints. |
