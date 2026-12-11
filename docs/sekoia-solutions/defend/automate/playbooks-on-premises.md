# Local runners

Local runners are hosts in your environment where the Sekoia Endpoint Agent executes eligible playbook actions and asset connector jobs. The runner polls Sekoia for jobs and initiates every connection itself, so Sekoia Cloud does not need inbound access to the host where the local runner is installed.

Local runners were previously called **Playbook runners**. The name changed in the interface, but existing runners keep their identifiers and configuration, appear on the **Local runners** page, and do not need to be reinstalled. The installation command still uses the `--playbook-runner` option.

## Prerequisites

### Playbook action requirements

Running eligible playbook actions on-premises with a local runner requires a Defend Advanced or Defend Prime subscription. This feature is not included in Defend Core. See the [Defend plan comparison](https://docs.sekoia.com/getting-started/subscription/understand-your-subscription#defend-plan-comparison).

### Asset connector requirements

* To execute an asset connector job, the local runner and the asset connector must belong to the same community, and that community must have a Reveal subscription.
* Asset connectors cannot be created in a workspace, which is the parent community an MSSP uses to manage customer communities. Assets are inventoried per customer community. To collect assets for a customer, create the asset connector and install the local runner in that customer's community.

### Host requirements

Install the local runner on a host that meets these minimum requirements:

* 16 GB RAM.
* 150 GB of disk space.
* 2 CPUs, with 4 CPUs recommended.

### Supported operating systems

Local runners support Linux distributions based on kernel version 3.10 or later. The following distributions are supported:

* Ubuntu 14.04 and later.
* Debian 8 and later.
* CentOS 7 and later.
* Red Hat Enterprise Linux 7 and later.

### Docker

Local runners use Docker to execute actions. Install the Docker client and Docker engine on the host before you install the local runner. See the [Docker installation documentation](https://docs.docker.com/engine/install/).

#### Podman compatibility

Some Linux distributions include Podman, which can prevent Docker from working correctly. The `podman-docker` package can also intercept Docker commands.

The local runner requires both the Docker client and the Docker engine. If Podman is installed on the host, remove it and any conflicting packages before you continue.

{% hint style="warning" %}
**Removing container packages**

The following commands remove container packages and local container data. Confirm that the host does not run containers that you need to keep before you execute them.

```bash
sudo yum remove buildah skopeo podman containers-common atomic-registries docker container-tools
sudo rm -rf /etc/containers/* /var/lib/containers/* /etc/docker /etc/subuid* /etc/subgid*
cd ~ && rm -rf /.local/share/containers/
```
{% endhint %}

### Network access

The local runner initiates connections to Sekoia Cloud and to the systems used by local actions and asset connectors. For installation and communication with Sekoia Cloud, the host must allow outbound HTTPS access to the domains required by your region.

The host needs access to the following domains in the FRA1 region:

* `ghcr.io` and `githubusercontent.com` to download module images.
* `sekoia.io`, `app.sekoia.io`, `api.sekoia.io`, and `minio-symphony.prod.sekoia.io` to send execution results and store files.

Other regions use region-specific endpoints. The local runner installation instructions display the required domains for the selected region.

Asset connector jobs also need access to the systems they collect from, such as a vendor API for a cloud service or an internal server for an on-premises product. Check the prerequisites in the integration documentation for each connector in [Asset categories](https://docs.sekoia.com/integrations/assets_categories/overview). When a connector runs on a local runner, the connection to the source system starts from the runner host, so you do not need to allow inbound connections from Sekoia.

### Test the host

Run the following command to check Docker access and connectivity with Sekoia:

```bash
docker run ghcr.io/sekoia-io/hello-sekoia:latest
```

The command downloads a test image and checks whether the host can connect to the Docker registry and Sekoia services.

To specify a region or proxy, pass the corresponding environment variables to Docker:

```bash
docker run \
  -e region=<region> \
  -e https_proxy=<proxy_url> \
  ghcr.io/sekoia-io/hello-sekoia:latest
```

For more information, see [Regions](../../settings/regions.md).

## Create a local runner

1. Open the **Local runners** page with the **Local runners** button at the top of the **Playbooks** page or of the **Configure > Assets** page.
2. Select **+ Local runner**.
3. In **Name**, enter a name.
4. If the **Community** field is displayed, select the customer community where you will install the runner. This field is displayed only from a parent community used by an MSSP.
5. Select **Continue**.
6.  Follow the installation instructions displayed by Sekoia.

    ![Installation instructions for a new local runner](../../.gitbook/assets/local_runner_setup.png)

After installation, return to **Local runners**. The new runner appears in the list with its community, last activity, hostname, and version.

![Local runners page with the + Local runner button and a runner card](../../.gitbook/assets/local_runners_list.png)

### Select the right community

The community selected during local runner creation determines which capabilities are available.

| Selected community                              | Available capability                                    |
| ----------------------------------------------- | ------------------------------------------------------- |
| A community with a Reveal subscription          | Playbook actions and eligible asset connector jobs      |
| A community without a Reveal subscription       | Playbook actions only                                   |
| A workspace or parent community used by an MSSP | Playbook actions only; asset inventory is not available |

When the selected community cannot run asset connectors, the creation dialog displays the warning **Your local runner will only be able to execute playbooks.** with one of the following reasons:

* **A Reveal subscription is needed to activate asset inventory capability.**
* **A workspace cannot perform asset inventory.**

Until Reveal is enabled for the customer community, the local runner can already execute playbook actions. Once Reveal is enabled, the same runner can also execute asset connector jobs: you do not need to reinstall it.

Playbooks and asset connectors share the same list of local runners. The **Local runners** page is the same whether you open it from **Playbooks** or from **Configure > Assets**.

![Local runner creation dialog with a community selector and an asset inventory warning](../../.gitbook/assets/local_runner_create_workspace_warning.png)

## Execute a playbook action with a local runner

{% hint style="info" %}
**Playbook execution**

Local runners execute playbook actions, not playbook triggers. The action must support on-premises execution. The **On-premise** option is not available for custom integrations.
{% endhint %}

1. Open the playbook that contains the action.
2. Add a new action or select an existing action.
3. Set **How do you want to execute this action** to **On-premise**.
4. In **Using which local runner?**, select the local runner that should execute the action.
5. Complete the remaining action configuration.
6. Save the playbook.

The action runs on the host where the selected local runner is installed.

![Playbook action configuration with On-premise execution selected and a local runner chosen](../../.gitbook/assets/playbook_action_on_premise.png)

## Execute asset connector jobs with a local runner

{% hint style="info" %}
**Early Access**

This feature is currently in Early Access and is only available for Beta testers. Sekoia plans to roll out this functionality to all environments soon.
{% endhint %}

Local runners can execute jobs for eligible asset connectors from inside your environment. This allows the connector to reach internal systems without requiring inbound access from Sekoia Cloud.

* The asset connector supports local execution. Only some integrations support it, and custom integrations do not.
* The community of the asset connector has a Reveal subscription.
* The local runner belongs to the same community as the asset connector.
* The local runner is installed in an environment that can reach the source system.

### Select a local runner for an asset connector

Select the local runner in the asset connector configuration when you create or edit the connector. The runner is assigned per asset connector, so different connectors in the same community can use different runners.

1. Create or edit the asset connector.
2. In **How do you want to execute this action**, select **On premise**. This option is displayed only for asset connectors that support local execution.
3. In **Using which local runner?**, select the local runner. The list contains the local runners of the connector's community.
4. Complete the remaining configuration and save the connector.

![Asset connector configuration dialog with On premise execution and a local runner chosen](../../.gitbook/assets/asset_connector_on_premise.png)

The **Test connector** button is not available for connectors that run on-premises.

You can change the selected local runner at any time. To switch a connector between **Cloud** and **On premise**, stop the connector first.

### Synchronization

A connector that runs on-premises synchronizes once when it starts and once a day thereafter. If a synchronization cannot start, Sekoia retries it once, one hour later. A synchronization that has not finished within two hours is marked as failed.

Connector logs work the same way whether the connector runs in the cloud or on a local runner: the messages that the connector logs during a synchronization appear in the connector logs panel. When a synchronization fails, Sekoia also adds an error log with the message `The sync failed:` followed by the error. See [Check asset connector health](../../reveal/asset-connectors/asset-connector-health.md).

The **Local runners** page displays a card for each runner, with the following information:

| Field         | Description                                            |
| ------------- | ------------------------------------------------------ |
| Status        | Whether the runner is online or offline                |
| Last activity | The last time the runner contacted Sekoia              |
| Hostname      | The hostname of the host where the runner is installed |
| Version       | The version of the Sekoia Endpoint Agent               |

A runner becomes **Offline** when it has not contacted Sekoia for one hour. The card then displays an **Offline** badge, and the runner details page displays **Your local runner is unable to reach us**. When the runner is online, the details page displays **Up & running**.

A runner usually becomes offline when the host is stopped, the Endpoint Agent service is stopped, or the host can no longer reach Sekoia, for example because of a proxy or firewall change.

### Troubleshoot a local runner

1.  Check that the Endpoint Agent service is running:

    ```bash
    sudo systemctl status SEKOIAEndpointAgent.service
    ```
2. Check that Docker is running and that the host can reach Sekoia with the test command in [Test the host](playbooks-on-premises.md#test-the-host).
3. Review the Endpoint Agent logs in `/var/log/endpoint-agent/agent.log`.

When you contact Support, provide the following information:

* The Endpoint Agent logs, in `/var/log/endpoint-agent/`.
* The configuration file `/etc/endpoint-agent/config.yaml`. Remove the `Token` value and any proxy password before you share it.
* The output of `/opt/endpoint-agent/agent --version`, which displays the agent version and identifier.

For more diagnostic steps, see [Troubleshoot the Sekoia Endpoint Agent](https://docs.sekoia.com/integrations/action_library/overview).

## Permissions

Local runners belong to one community. From a parent community, an MSSP can create and list the local runners of its customer communities.

| Action                                      | Required permissions                                 |
| ------------------------------------------- | ---------------------------------------------------- |
| View local runners                          | Read playbooks and read the list of playbook runners |
| Create a local runner                       | Read playbooks and enroll new playbook runners       |
| Assign a local runner to an asset connector | Edit asset connectors                                |

By default, only the **Admin** role can view and create local runners.

Local runners cannot be renamed or deleted from Sekoia. To rename a runner, change `AgentName` in `/etc/endpoint-agent/config.yaml` on the runner host and restart the Endpoint Agent: the new name appears after its next contact with Sekoia. A runner that you uninstall from its host stays in the list and is displayed as **Offline**.

## Configure proxy support

Configure a proxy when the runner host must use a proxy to reach Sekoia or services used by local actions. The same proxy configuration applies to playbook actions and to asset connector jobs.

1. Edit `/etc/endpoint-agent/config.yaml`.
2. Add the `HTTPProxyURL` setting.

```yaml
HTTPProxyURL: "<PROXY_URL>"
```

Use the following format for the proxy URL:

```
http://user:pass@host:port
```

To exclude domains from proxy use, add `NoProxyDomains`:

```yaml
NoProxyDomains:
  - 127.0.0.1
  - localhost
```

Restart the Endpoint Agent after you change the configuration:

```bash
sudo systemctl restart SEKOIAEndpointAgent.service
```

If these settings are not defined, the agent checks the `http_proxy`, `https_proxy`, `all_proxy`, and `no_proxy` environment variables on the host and passes them to running actions.

Docker downloads the module images and does not use these settings. If the host must use a proxy to reach `ghcr.io`, also configure the proxy of the Docker daemon. See [Configure the Docker daemon to use a proxy](https://docs.docker.com/engine/daemon/proxy/).

## Configure a custom CA bundle

If a proxy or internal service uses a TLS certificate signed by a custom Certification Authority, configure a CA bundle so the Endpoint Agent can validate the certificate.

1. Edit `/etc/endpoint-agent/config.yaml`.
2. Add the `CABundlePath` setting.

```yaml
CABundlePath: "path/to/bundle/cacert.pem"
```

The bundle is used by the Endpoint Agent and by every playbook action and asset connector job that the local runner executes. Inside these actions, the bundle replaces the default trusted certificates, so it must contain all the CA certificates they need:

* The public CA certificates used by Sekoia and by the vendor APIs that the actions call. You can start from the CA bundle of your Linux distribution, for example `/etc/ssl/certs/ca-certificates.crt` on Debian and Ubuntu.
* The CA certificate of your proxy, if it inspects TLS traffic.
* The CA certificates of the internal systems that asset connectors connect to, for example a directory server that uses LDAPS with an internal certificate.

## Related articles

* [Assets](../collect/assets.md): Overview of the asset model shared by all Sekoia SOC platform users, including asset types, categories, criticality, and asset properties.
* [Create an asset connector](../../reveal/asset-connectors/reveal-asset-connectors-create.md): How to configure an asset connector from the integration catalog.
* [Check asset connector health](../../reveal/asset-connectors/asset-connector-health.md): How to review asset connector status and logs.
* [Troubleshoot the Sekoia Endpoint Agent](https://docs.sekoia.com/integrations/action_library/overview): How to collect logs and diagnose Endpoint Agent issues.
* [Regions](../../settings/regions.md): Reference for Sekoia regions and region-specific endpoints.
