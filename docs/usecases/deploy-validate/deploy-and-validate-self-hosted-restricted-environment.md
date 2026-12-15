# Deploy and validate Sekoia Self-Hosted in your environment

Sekoia Self-Hosted lets you deploy and operate the platform in infrastructure that you control, including connected private, cloud, restricted, and air-gapped environments. This tutorial shows how to prepare the release, configure the deployment mode, install the platform with the self-hosted-controller (SHC), and validate the resulting cluster and services.

## When deployment constraints shape the architecture

Your security team needs a platform that runs in infrastructure you control. The environment may have access to the Sekoia delivery service, use private cloud resources, or block external connectivity completely. In every case, the deployment team must prove that the configuration, cluster, applications, databases, and platform services are ready before users access the platform.

The procedure below focuses on air-gapped execution because it requires additional preparation. The same deployment workflow also applies to connected private or cloud environments, with the release files downloaded by the SHC instead of transferred into the environment.

## Do it in Sekoia

Prepare the release, select the deployment mode, run the SHC preflight checks, install the platform, and validate the cluster and services. By the end, you will have a repeatable deployment path and a validation record for configuration, Kubernetes nodes, ArgoCD applications, databases, and platform diagnostics.

| Deployment mode | Release files | `global.version.fetch.offline` |
| --- | --- | --- |
| Connected private or cloud environment | Downloaded by the SHC from the Sekoia delivery service | `false` |
| Restricted or air-gapped environment | Transferred and extracted on the orchestration node | `true` |

Choose the deployment path according to whether the orchestration node can reach the Sekoia delivery service at `https://self-hosted.delivery.sekoia.io`. The label used for the environment is not enough to determine the path.

- **Connected deployment**: The SHC downloads the release files and security content bundles from the Sekoia delivery service. Download the release archive directly on the orchestration node when you need it to load the SHC image and run the supplied scripts. Skip the manual transfer step and the offline configuration section.
- **Restricted or air-gapped deployment**: Transfer and extract the release archive on the orchestration node, set `global.version.fetch.offline` to `true`, and use the local release files.

Both paths use the same preflight checks, installation stages, and post-deployment validation. In connected mode, the `Install` workflow downloads the release files as an automatic prerequisite.

## Before you start

- You have access to the Sekoia Self-Hosted 1.0 release archive and its SHA-256 checksum.
- You have an orchestration node with Docker installed.
- You have provisioned the nodes and external services listed in [Technical requirements](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-prerequisites).
- Your firewall rules allow the required node-to-node and platform flows described in [Network requirements](https://docs.sekoia.com/self-hosted/v1.0/deployment/network-requirements).
- For an air-gapped deployment, you have prepared local OCI and code registries.
- You have a platform certificate and private key in PEM format.
- You have prepared a `config.yml` manifest using [Configure the deployment](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-configuration).
- For an air-gapped deployment, you have a secure method to transfer the release archive and checksum into the environment.
- For a connected deployment, you have the delivery credentials provided by Sekoia.

{% hint style="warning" %}
**Check the functional scope**

Sekoia Self-Hosted 1.0 does not include the AI features or the Intelligence module. The CTI database can be imported and used by Defend detections, but the Intelligence interface is not available. Elevate, AI Cases, and the AI Assistant are also unavailable. Check the [release notes](https://docs.sekoia.com/self-hosted/v1.0/release-notes) before planning your deployment.
{% endhint %}

{% hint style="info" %}
**Customer-operated platform**

Your team or a certified Managed Security Service Provider (MSSP) operates the installation, monitoring, backups, and security content updates. Sekoia does not operate the customer deployment.
{% endhint %}

## Prepare and verify the release archive

Download the release archive and checksum from the delivery location provided by Sekoia. Perform this step on a machine that is allowed to access the delivery endpoint, if the target environment has no external connectivity.

1. Store the delivery credentials in a file readable only by your user.
2. Download the release archive.
3. Download the matching `.sha256` checksum file.
4. Verify the checksum before extracting the archive.
5. Stop if the checksum does not match.

The archive itself is checked with SHA-256. The release also contains signed container images and security content bundles, but the SHC does not verify those signatures.

{% hint style="warning" %}
**Do not proceed after a checksum failure**

A checksum mismatch indicates a corrupted or incomplete download. Download the archive again and verify it before you transfer or extract it.
{% endhint %}

For the supported download commands and credential-handling examples, see [Deploy the platform](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-guide#step-1-download-and-verify-the-release-archive).

## Make the release available to the orchestration node

Use the path that matches your deployment mode.

- **Connected deployment**: Download the archive and checksum directly on the orchestration node. Skip the transfer step.
- **Restricted or air-gapped deployment**: Transfer the archive and checksum from the connected machine to the orchestration node.

After the archive is available on the orchestration node:

1. Verify the checksum in the release directory.
2. Confirm that the orchestration node has enough free space for both the archive and the extracted files.
3. Extract the archive into the directory used by your deployment.

The extracted release content includes the platform files and security content bundles. In air-gapped mode, download the CTI archive or collections separately and transfer them to the orchestration node before importing the CTI database. See [Import the CTI database](https://docs.sekoia.com/self-hosted/v1.0/operations/import-cti-database#prepare-the-cti-export-in-air-gapped-mode).

Use the following command after replacing the release directory with your own path:

```bash
tar -xvf "sekoia-self-hosted-$SH_VERSION.tar.gz" -C "$SEKOIA_LOCAL_DIR"
```

Keep the directory layout expected by the SHC unless you also change the corresponding paths in `config.yml`. See [Deploy the platform](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-guide#step-2-transfer-and-extract-the-archive) for the archive layout.

## Configure offline delivery

This section applies to restricted and air-gapped deployments. For a connected private or cloud deployment, keep `global.version.fetch.offline` set to `false` and follow the connected-mode procedure in [Configure the deployment](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-configuration#release-download-and-security-content).

For an air-gapped deployment, tell the SHC to use the files already present on the orchestration node instead of requesting them from the Sekoia delivery bucket.

1. Open `config.yml`.
2. Set `global.version.fetch.offline` to `true`.
3. Configure the customer-managed OCI registry.
4. Configure the customer-managed code registry.
5. Configure the cluster nodes, load balancer, DNS name, storage, and certificates.
6. Save the manifest.

The relevant offline setting is:

```yaml
global:
  version:
    fetch:
      offline: true
```

In air-gapped mode, release and security content download modules use the extracted files. Registry operations still point to the local registries that you define in the manifest.

For the complete configuration reference, see [Configure the deployment](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-configuration).

## Load the SHC image

The SHC image is included in the release archive. Load it on the orchestration node before you run the controller.

1. Identify the SHC image archive under the extracted platform directory.
2. Load the image with Docker.
3. Confirm that the image is available locally.
4. Use the release execution script supplied with the archive.

The exact image filename is release-specific. Use the filename and execution instructions in [Deploy the platform](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-guide#step-3-load-the-self-hosted-controller-shc-docker-image).

## Validate the environment before installation

Run the SHC preflight checks before changing the nodes. These checks identify configuration, registry, release-file, tool, hardware, SSH, and network problems while the environment is still unchanged.

In connected mode, run `DownloadReleaseFiles` before `CheckLocalReleaseFiles` when you execute the checks individually. The `Install` workflow runs it automatically as a prerequisite.

```bash
./run-shc.sh exec DownloadReleaseFiles
```

From the orchestration node, run the checks that apply to your deployment:

```bash
./run-shc.sh exec CheckLocalConfig
./run-shc.sh exec CheckLocalGit
./run-shc.sh exec CheckLocalOCIRegistry
./run-shc.sh exec CheckLocalReleaseFiles
./run-shc.sh exec CheckLocalTools
./run-shc.sh exec CheckNodePortReachability
./run-shc.sh exec CheckServerSpec
./run-shc.sh exec CheckServersAreReachable
```

Correct every blocking error before you continue. `CheckLocalConfig` reports missing fields, invalid formats, and unsupported keys without displaying rejected secret values.

For more detail about the execution plan and idempotent modules, see [The deployment process](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-process).

## Install the platform

Use the bundle workflow when you want the SHC to run the installation stages in sequence. Use the step-by-step workflow when your restricted environment requires an approval or validation point between stages.

For the bundle workflow:

```bash
./run-shc.sh exec Install
```

Wait for the final convergence report. Warning messages can appear while the installation is still progressing. Treat the installation as complete when the command reports success and the post-deployment validation passes.

If the installation stops with an error, fix the reported cause and run the appropriate module again. SHC modules are designed to be rerun after a failure, except for destructive lifecycle commands documented separately.

## Validate the deployed platform

Run the post-deployment checks in order. Keep the command output as evidence that the platform passed validation.

### Check the Kubernetes nodes

Confirm that every node in the inventory joined the cluster and is ready.

```bash
./run-shc.sh exec CheckKubernetesCluster
```

The reported node count must match the number of hosts in your inventory. A six-node deployment, which is the minimum high-availability topology, should report six expected nodes.

### Check ArgoCD applications

Confirm that the platform applications are synchronized and healthy.

```bash
./run-shc.sh exec DebugArgoCD
```

Every application should report `Sync: Synced` and `Health: Healthy`. A short `Progressing` state can be normal immediately after deployment. Investigate `Degraded` or `OutOfSync` results before handing the platform to users.

### Check databases

Confirm that the database StatefulSets and clusters have the expected ready replicas.

```bash
./run-shc.sh exec DebugDatabases
```

All entries should report a healthy state with the expected number of ready replicas.

### Run platform diagnostics

Run the complete diagnostic set against the platform's Prometheus metrics.

```bash
./run-shc.sh exec Diagnostic
```

Every check must report `OK`. A `CRIT` or `WARN` result identifies the affected service or platform area and provides likely causes and remediation actions.

For targeted health checks and result interpretation, see [Run platform diagnostics](https://docs.sekoia.com/self-hosted/v1.0/monitoring-and-troubleshooting/run-diagnostics).

## Access the platform

After the validation checks pass, retrieve the platform access information and create the first administrator account.

1. Run `PlatformAccess` from the orchestration node if you need to display the generated credentials again.
2. Open the URL configured in `global.host`.
3. Follow [Set up the first administrator account](https://docs.sekoia.com/self-hosted/v1.0/operations/first-login).
4. Store generated credentials in an approved secrets store.
5. Remove credentials from shared logs before you provide logs to another team.

## Result

Sekoia Self-Hosted is installed in your environment, with the deployment mode configured correctly and the platform validated at the configuration, cluster, application, database, and service levels. The deployment team now has a repeatable record for future troubleshooting and operational reviews.

## Related articles

- [Sekoia Self-Hosted](https://docs.sekoia.com/self-hosted): Overview of the deployment model and intended environments.
- [Sekoia Self-Hosted 1.0](https://docs.sekoia.com/self-hosted/v1.0/overview): Quick-start path and release documentation.
- [Technical requirements](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-prerequisites): Reference for infrastructure, hardware, storage, and software requirements.
- [Network requirements](https://docs.sekoia.com/self-hosted/v1.0/deployment/network-requirements): Reference for required network flows.
- [Configure the deployment](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-configuration): How to prepare `config.yml`.
- [Deploy the platform](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-guide): Complete installation procedure for Sekoia Self-Hosted 1.0.
- [The deployment process](https://docs.sekoia.com/self-hosted/v1.0/deployment/deployment-process): Overview of SHC execution modes, modules, and installation stages.
- [Run platform diagnostics](https://docs.sekoia.com/self-hosted/v1.0/monitoring-and-troubleshooting/run-diagnostics): How to run and interpret platform health checks.
- [Debug your deployment](https://docs.sekoia.com/self-hosted/v1.0/monitoring-and-troubleshooting/debug-tool): Reference for configuration, cluster, database, and resource diagnostics.
