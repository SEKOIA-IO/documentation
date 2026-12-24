# Configure the Sekoia Endpoint Agent

This article covers the configuration options available for the Sekoia Endpoint Agent after installation: collecting logs from files, configuring a proxy, adjusting the local event buffer, and enabling optional telemetry features.

## Edit the configuration file

Most configuration options require editing the agent configuration file and restarting the agent.

The configuration file is located at:

=== "Windows"

    ```
    C:\Windows\System32\config\systemprofile\AppData\Local\Sekoia.io\EndpointAgent\config.yaml
    ```

=== "Linux"

    ```
    /etc/endpoint-agent/config.yaml
    ```

=== "macOS"

    ```
    /etc/endpoint-agent/config.yaml
    ```

!!! warning "YAML validity"
    The configuration file must be valid YAML. An invalid file prevents the agent from starting. If the file is valid YAML but contains invalid optimization rules, the agent logs an error and ignores those rules.

After editing the file, restart the agent:

=== "Windows"

    Execute the following command as an administrator:

    ```shell
    Restart-Service SEKOIAEndpointAgent
    ```

=== "Linux"

    ```shell
    sudo systemctl restart SEKOIAEndpointAgent.service
    ```

=== "macOS"

    ```shell
    sudo /Applications/SekoiaEndpointAgent.app/Contents/MacOs/SekoiaEndpointAgent service restart
    ```

## Collect logs from files

!!! note
    Use this feature to monitor application logs such as NGINX access logs. The agent collects all system-related events automatically without extra configuration.

The agent can forward logs from specific files to Sekoia. This is useful for applications that write their output to disk.

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add a `logfiles` entry for each file to monitor:

    ```yaml
    logfiles:
      - filepath: /var/log/nginx/access.log  # Path to the file to watch
        intakekey: <INTAKE_KEY>               # Intake key matching the log format
    ```

!!! warning "Use a matching intake key"
    The intake key must correspond to the format of the log file. For example, use an intake key from the NGINX format to collect NGINX access logs.

To monitor multiple files, add an entry for each:

```yaml
logfiles:
  - filepath: /var/log/nginx/access.log
    intakekey: <INTAKE_KEY>
  - filepath: /var/log/mysql/mysql.log
    intakekey: <INTAKE_KEY>
```

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

### Use file patterns

The `filepath` attribute supports glob patterns to match multiple files. For example, `/var/log/nginx/*.log` matches all log files in `/var/log/nginx/`.

To restrict matching, use character ranges. For example, `/var/log/nginx/*[a-z].log` matches `/var/log/nginx/access.log` but not `/var/log/nginx/access.2023-02-14.log`. This is useful when log rotation is enabled.

!!! note
    The recursive glob pattern `**` is not supported.

## Configure proxy support

The agent can route its HTTPS requests through a proxy server.

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add the following line:

    ```yaml
    HTTPProxyURL: "<PROXY_URL>"
    ```

    The URL must follow the format `http://user:pass@host:port`.

    To automate installation with a proxy, place a `config.yaml` file containing this line in the working directory before running the install command.

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

!!! note
    A proxy that inspects TLS traffic opens its own connection to Sekoia, so the post-quantum key exchange then depends on the proxy. See [Connection encryption](/integration/categories/endpoint/sekoiaio.md#connection-encryption).

## Trust a custom certificate authority

When a proxy inspects the TLS traffic of the agent, the agent must trust the certificate authority of the proxy. The agent trusts the certificate authorities of the system. To add others, give it a file of certificates in PEM format.

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add the following line:

    ```yaml
    CABundlePath: "<PATH_TO_PEM_FILE>"
    ```

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

!!! note
    On a local runner, the playbook actions and the asset connector jobs use this file too, and there it replaces the default trusted certificates. See [Configure a custom CA bundle](/xdr/features/automate/playbooks-on-premises.md#configure-a-custom-ca-bundle).

## Configure the local event buffer

The agent saves events to a local buffer on disk when the internet connection is unavailable. Once connectivity is restored, buffered events are sent to Sekoia first. When the buffer is full, older events are replaced by newer ones.

The default buffer size is 100 MB.

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add or update the following option:

    ```yaml
    EventBufferCacheSize: 200  # Size in MB of the on-disk buffer
    ```

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

## Optional features

### Install Sysmon (Windows only)

Sysmon provides additional telemetry on Windows. When Sysmon is installed, the Sekoia Endpoint Agent automatically collects Sysmon logs.

!!! warning
    Sysmon increases the volume of events generated and raises CPU usage. Test it on low-risk assets before deploying broadly.

Download Sysmon from [microsoft.com](https://docs.microsoft.com/en-us/sysinternals/downloads/sysmon). A widely used configuration file is available on [Florian Roth's GitHub](https://github.com/Neo23x0/sysmon-config/blob/master/sysmonconfig-export.xml), which is an updated version of the [SwiftOnSecurity configuration](https://github.com/SwiftOnSecurity/sysmon-config.md).

### Configure Security log auditing (Windows only)

A well-configured security log auditing policy allows the agent to collect a broader range of security events on Windows. Follow this guide for an optimal setup: [Configuring Security Log Audit Settings](https://github.com/Yamato-Security/EnableWindowsLogSettings/blob/main/ConfiguringSecurityLogAuditPolicies.md).

### Collect DNS resolution events (Linux and macOS) {#collect-dns-resolution-events-linux-only}

DNS resolution events are not collected by default on Linux. On macOS, they are collected by default.

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add the following option. Set it to `true` to collect these events on Linux, or to `false` to stop collecting them on macOS:

    ```yaml
    EnableDNSResolutions: true
    ```

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

### Exclude directories from hash computation

To prevent the agent from computing file hashes for files in a specific directory, add the `HashesExcludedPaths` option to the configuration file.

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add the following configuration:

    ```yaml
    HashesExcludedPaths:
      - C:\path\to\ignore
    ```

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

### Customize agent log file rotation {#customize-agents-log-file-rotation}

By default, agent log files are rotated when they reach 100 MB, and up to 5 rotated files are kept in compressed form.

The following options control this behavior:

| Option | Description | Default |
|---|---|---|
| `LogMaxSize` | Maximum size in MB before rotation | `100` |
| `LogMaxBackups` | Maximum number of rotated files to keep | `5` |
| `LogCompress` | Whether to compress rotated files | `true` |

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add the options you want to customize:

    ```yaml
    LogMaxSize: 50
    LogMaxBackups: 10
    LogCompress: false
    ```

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

### Change the level of the agent logs

By default, the agent writes its own logs at the `info` level. The `LogLevel` option accepts `trace`, `debug`, `info`, `warn` and `error`.

1. Open the configuration file (see [Edit the configuration file](#edit-the-configuration-file)).

2. Add the following option:

    ```yaml
    LogLevel: "debug"
    ```

3. Restart the agent (see [Edit the configuration file](#edit-the-configuration-file)).

!!! note
    The `debug` and `trace` levels are verbose. Set `LogLevel` back to `info` once you have the logs you need.

## Configuration reference

Only the options below are supported for customers and partners. The agent reads other keys, written by the install command or reserved to Sekoia: changing them is not supported.

| Option | Type | Default | Operating systems | Description |
|---|---|---|---|---|
| `LogLevel` | string | `info` | All | Level of the agent's own logs: `trace`, `debug`, `info`, `warn` or `error`. See [Change the level of the agent logs](#change-the-level-of-the-agent-logs). |
| `LogMaxSize` | int | `100` | All | Size in MB of the agent log file before it is rotated. See [Customize agent log file rotation](#customize-agents-log-file-rotation). |
| `LogMaxBackups` | int | `5` | All | Number of rotated agent log files kept. |
| `LogCompress` | bool | `true` | All | Whether rotated agent log files are compressed. |
| `LogFiles` | list | None | All | Log files the agent forwards to Sekoia, each with its `filepath` and the `intakekey` of its intake. See [Collect logs from files](#collect-logs-from-files). |
| `HTTPProxyURL` | string | None | All | Proxy for the agent's HTTPS requests. See [Configure proxy support](#configure-proxy-support). |
| `CABundlePath` | string | None | All | Path to a PEM file of certificate authorities trusted in addition to the system ones. See [Trust a custom certificate authority](#trust-a-custom-certificate-authority). |
| `EventBufferCacheSize` | int | `100` | All | Size in MB of the on-disk buffer that keeps events while Sekoia cannot be reached. See [Configure the local event buffer](#configure-the-local-event-buffer). |
| `EnableDNSResolutions` | bool | `false` on Linux, `true` on macOS | Linux, macOS | Whether the agent collects DNS resolution events. See [Collect DNS resolution events](#collect-dns-resolution-events-linux-only). |
| `HashesExcludedPaths` | list | None | All | Paths, as prefixes or glob patterns, whose files the agent does not hash. See [Exclude directories from hash computation](#exclude-directories-from-hash-computation). |
| `NoProxyDomains` | list | None | All | Domains and IP addresses that the actions of a local runner reach without the proxy. See [Local runners](/xdr/features/automate/playbooks-on-premises.md#configure-proxy-support). |
| `OptimizationRules` | list | None | All | Local rules that drop events before they are sent. See [Reduce event volume with the Sekoia Endpoint Agent](/integration/categories/endpoint/reduce_event_volume_endpoint_agent.md). |

## Related articles

[Sekoia Endpoint Agent](/integration/categories/endpoint/sekoiaio.md): Overview of the agent, supported OS versions, prerequisites, and resource footprint.

[Install the Sekoia Endpoint Agent](/integration/categories/endpoint/install_sekoia_endpoint_agent.md): How to create an intake, download, and install the agent on Windows, Linux, and macOS.

[Troubleshoot the Sekoia Endpoint Agent](/integration/categories/endpoint/troubleshoot_sekoia_endpoint_agent.md): How to read agent logs and resolve common errors.
