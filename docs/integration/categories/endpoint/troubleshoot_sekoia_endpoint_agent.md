# Troubleshoot the Sekoia Endpoint Agent

This article helps you diagnose and resolve issues with the Sekoia Endpoint Agent by checking logs, using the CLI, and identifying common errors.

## Check the agent logs

The first step in troubleshooting is to check the agent log file.

{% tabs %}
{% tab title="Windows" %}
```
C:\Windows\System32\config\systemprofile\AppData\Local\SEKOIA.IO\EndpointAgent\logs\agent.log
```
{% endtab %}
{% tab title="Linux" %}
```
/var/log/endpoint-agent/agent.log
```
{% endtab %}
{% tab title="macOS" %}
```
/var/log/endpoint-agent/agent.log
```
{% endtab %}
{% endtabs %}

{% hint style="info" %}
Always use the latest version of the Sekoia Endpoint Agent. Enabling automatic updates is recommended.
{% endhint %}

If you contact Sekoia support, include the following information:

1. The exact error message and, if available, the full stack trace.
2. The agent log file.
3. The operating system and version on the affected host.
4. The agent version (`agent -h` or `.\agent-latest.exe --version`).
5. The steps that reproduce the issue and any relevant configuration details.

For network or TLS-related issues, support may also request a network capture (PCAP). Only provide a PCAP when needed, and handle it according to your organization's data-handling policies.

## CLI reference

To list all available options and commands, run:

{% tabs %}
{% tab title="Windows" %}
```shell
.\agent-latest.exe -h
```
{% endtab %}
{% tab title="Linux" %}
```shell
agent -h
```
{% endtab %}
{% tab title="macOS" %}
```shell
/Applications/SekoiaEndpointAgent.app/Contents/MacOS/SekoiaEndpointAgent -h
```
{% endtab %}
{% endtabs %}

**Usage:**

{% tabs %}
{% tab title="Windows" %}
```shell
.\agent-latest.exe <command> [<args>]
```
{% endtab %}
{% tab title="Linux" %}
```shell
agent-latest <command> [<args>]
```
{% endtab %}
{% tab title="macOS" %}
```shell
/Applications/SekoiaEndpointAgent.app/Contents/MacOS/SekoiaEndpointAgent <command> [<args>]
```
{% endtab %}
{% endtabs %}

**Options:**

| Option | Description |
|---|---|
| `--help`, `-h` | Display help and exit |
| `--version` | Display version and exit |

**Commands:**

| Command | Description |
|---|---|
| `install` | Install the agent |
| `update` | Update the agent |
| `uninstall` | Uninstall the agent |

## Common issues

### The agent does not start on Linux

The Sekoia Endpoint Agent uses the Linux audit framework. It cannot operate correctly when `auditd` is still running or when another service is holding the audit socket.

Check the status of potentially conflicting services:

```shell
sudo systemctl status auditd
sudo systemctl status systemd-journald-audit.socket
```

If either service is running, follow the steps in [Install the Sekoia Endpoint Agent](install_sekoia_endpoint_agent.md#step-3-install-the-agent) to stop and disable them. Then restart the agent:

```shell
sudo systemctl restart SEKOIAEndpointAgent.service
sudo systemctl status SEKOIAEndpointAgent.service
```

If the agent still does not start, check the agent log file for additional errors.

### ERR HTTP request to send logs to SEKOIA.IO failed StatusCode=422

This error indicates a problem with the intake key or the community subscription. Check:

* Whether the intake key is still valid.
* Whether the community's subscription is still active.

## Related articles

[Sekoia Endpoint Agent](sekoiaio.md): Overview of the agent, supported OS versions, prerequisites, and resource footprint.

[Install the Sekoia Endpoint Agent](install_sekoia_endpoint_agent.md): How to create an intake, download, and install the agent on Windows, Linux, and macOS.

[Configure the Sekoia Endpoint Agent](configure_sekoia_endpoint_agent.md): How to set up log file collection, proxy, retention, and optional features.

[Update and uninstall the Sekoia Endpoint Agent](update_uninstall_sekoia_endpoint_agent.md): How to update the agent manually and remove it from a host.

[Run the Sekoia Endpoint Agent alongside other software](run_sekoia_endpoint_agent_alongside_other_software.md): How to allow the agent in your security tools, and the interactions with other software we know of.
