# Reduce event volume with the Sekoia Endpoint Agent

The Sekoia Endpoint Agent supports optimization rules that filter events directly on the host, before they are transmitted to the platform. Filtering at the agent level reduces both network bandwidth usage and the volume counted against your license allowance, making it more effective than platform-level optimization rules for endpoint sources.

## How agent-level optimization rules differ from platform-level rules

Both the Sekoia Endpoint Agent and the Sekoia platform support optimization rules, but they work at different points in the pipeline:

| | Agent-level rules | Platform-level rules |
|---|---|---|
| **Where filtering happens** | On the host, before transmission | At the Sekoia intake, after reception |
| **Volume impact** | Reduces network usage and ingestion volume | Reduces storage and detection load only |
| **Configuration method** | API or agent configuration file | API only|
| **Applicable sources** | Sekoia Endpoint Agent intakes only | Any intake |
| **Field availability** | Parsed fields only | Parsed fields only |

{% hint style="info" %}
**Use agent-level rules first for endpoint sources**

If you are optimizing a Sekoia Endpoint Agent intake, configure agent-level rules before resorting to platform-level optimization rules. The impact on volume and bandwidth is greater.
{% endhint %}

## Prerequisites

- At least one Sekoia Endpoint Agent deployed and sending events.
- API access to your Sekoia community if you use the API configuration method. The API key must have the **Manage intakes** permission (`SIC_WRITE_INTAKES`).
- The `format_uuid` for the Sekoia Endpoint Agent format: `250e4095-fa08-4101-bb02-e72f870fcbd1`.

## Understand what to filter

Good candidates for agent-level filtering are high-frequency, low-security-value events that the Endpoint Agent generates continuously:

- Process creation and process end events for known-safe, non-interactive processes (monitoring agents, update services, antivirus scanners).
- DNS query events for internal resolvers or known-safe domains.
- File creation events in temporary or cache directories with no security relevance.
- Network connection events between internal hosts on known management ports.

To find the highest-volume event types, use **Events > Search** in Sekoia, filter by your endpoint intake, and sort by event count. The [investigate overusage playbook](https://docs.sekoia.com/usecases/operate-optimize/investigate-overusage) describes this process in detail.

## Create an agent-level optimization rule

Agent-level optimization rules can be configured in the agent configuration file or through the Sekoia API.

### In the agent configuration file

Add an `OptimizationRules` list to the agent configuration file:

{% tabs %}
{% tab title="Windows" %}
```
C:\Windows\System32\config\systemprofile\AppData\Local\Sekoia.io\EndpointAgent\config.yaml
```
{% endtab %}
{% tab title="Linux" %}
```
/etc/endpoint-agent/config.yaml
```
{% endtab %}
{% tab title="macOS" %}
```
/etc/endpoint-agent/config.yaml
```
{% endtab %}
{% endtabs %}

Each rule takes the same `filters` and `action` as an API rule, and a `uuid` of your choice that names the rule in the agent logs:

```yaml
OptimizationRules:
  - uuid: "drop-monitoring-agent"
    action: 1
    filters:
      - field: process.name
        operator: "=="
        value: monitoring-agent.exe
```

Keep the existing keys of the file, such as `IntakeKey` and `Roles`, and restart the agent: it reads the configuration file only when it starts.

{% tabs %}
{% tab title="Windows" %}
Execute the following command **as an administrator**:

```
Restart-Service SEKOIAEndpointAgent
```
{% endtab %}
{% tab title="Linux" %}
```
sudo systemctl restart SEKOIAEndpointAgent.service
```
{% endtab %}
{% tab title="macOS" %}
```
sudo /Applications/SekoiaEndpointAgent.app/Contents/MacOs/SekoiaEndpointAgent service restart
```
{% endtab %}
{% endtabs %}

Rules in the configuration file apply to this agent only. To manage rules for many agents from one place, use the Sekoia API.

{% hint style="info" %}
**Supported actions and comparisons**

The agent applies only the **Ignore event** action (`action: 1`); it ignores a rule with any other action. The `==`, `!=` and `contains` operators compare strings case-sensitively: a rule on `w3wp.exe` does not match `W3WP.EXE`.
{% endhint %}

### Through the Sekoia API

API rules are fetched by the agent only when remote rule fetching is enabled: see [Allow the agent to fetch rules](#allow-the-agent-to-fetch-rules). The endpoint is:

```
POST https://api.sekoia.io/v1/sic/conf/intakes/optimization_rules/
```

Authenticate with your API key in the `Authorization` header.

### Scope options

You can target the rule at three levels of granularity:

{% tabs %}
{% tab title="All agents in the community" %}
Omit `intake_uuid` and `agent_id`. The rule applies to all Endpoint Agent intakes in the community.

```json
{
  "format_uuid": "250e4095-fa08-4101-bb02-e72f870fcbd1",
  "community_uuid": "YOUR_COMMUNITY_UUID",
  "description": "Drop monitoring agent process events",
  "action": 1,
  "enabled": true,
  "filters": [
    {
      "field": "process.name",
      "operator": "==",
      "value": "monitoring-agent.exe"
    }
  ]
}
```
{% endtab %}
{% tab title="A specific intake" %}
Add `intake_uuid` to scope the rule to one intake only.

```json
{
  "format_uuid": "250e4095-fa08-4101-bb02-e72f870fcbd1",
  "intake_uuid": "YOUR_INTAKE_UUID",
  "community_uuid": "YOUR_COMMUNITY_UUID",
  "description": "Drop monitoring agent process events on server-intake",
  "action": 1,
  "enabled": true,
  "filters": [
    {
      "field": "process.name",
      "operator": "==",
      "value": "monitoring-agent.exe"
    }
  ]
}
```
{% endtab %}
{% tab title="A specific agent" %}
Add `agent_id` to scope the rule to one individual agent.

```json
{
  "format_uuid": "250e4095-fa08-4101-bb02-e72f870fcbd1",
  "agent_id": "YOUR_AGENT_ID",
  "community_uuid": "YOUR_COMMUNITY_UUID",
  "description": "Drop monitoring agent process events on this host",
  "action": 1,
  "enabled": true,
  "filters": [
    {
      "field": "process.name",
      "operator": "==",
      "value": "monitoring-agent.exe"
    }
  ]
}
```
{% endtab %}
{% endtabs %}

### Filter on the presence of a field

Use the `exists` and `not exists` operators to match events that carry a field, or that lack it, whatever its value. These operators take no `value`. Use `not in` to drop the events whose field matches none of the listed values.

```json
{
  "format_uuid": "250e4095-fa08-4101-bb02-e72f870fcbd1",
  "community_uuid": "YOUR_COMMUNITY_UUID",
  "description": "Drop the creation of files without an extension",
  "action": 1,
  "enabled": true,
  "filters": [
    {
      "field": "action.name",
      "operator": "==",
      "value": "file-created"
    },
    {
      "field": "file.extension",
      "operator": "not exists"
    }
  ]
}
```

A field that is missing from the event matches no other operator: a `!=` or `not in` filter does not drop the events that lack the field.

{% hint style="info" %}
**Agent version**

The agent applies `in`, `not in`, `exists` and `not exists` from version 1.13.0. An older agent ignores a rule that uses them, and Sekoia still applies it when the event is parsed. A rule scoped to a single agent (`agent_id`) cannot use these operators yet.
{% endhint %}

### Filter multiple conditions

All filters in the `filters` array are combined with AND logic. An event is dropped only if it matches every condition.

```json
{
  "format_uuid": "250e4095-fa08-4101-bb02-e72f870fcbd1",
  "community_uuid": "YOUR_COMMUNITY_UUID",
  "description": "Drop notepad txt file events",
  "action": 1,
  "enabled": true,
  "filters": [
    {
      "field": "process.name",
      "operator": "==",
      "value": "notepad.exe"
    },
    {
      "field": "file.extension",
      "operator": "==",
      "value": "txt"
    }
  ]
}
```

### Filter a list of values

Use the `in` operator to match against a list of values in a single filter condition.

{% hint style="warning" %}
**Agent version**

Sekoia Endpoint Agent 1.12.0 and earlier do not support the `in`, `not in`, `exists` and `not exists` operators: they ignore the whole rule and log a compilation error. On these versions, create one rule per value with the `==` operator.
{% endhint %}

```json
{
  "format_uuid": "250e4095-fa08-4101-bb02-e72f870fcbd1",
  "community_uuid": "YOUR_COMMUNITY_UUID",
  "description": "Drop high-volume low-value endpoint action types",
  "action": 1,
  "enabled": true,
  "filters": [
    {
      "field": "action.name",
      "operator": "in",
      "value": [
        "file-created",
        "connected-to",
        "dns-query-result",
        "process-created",
        "process-ended"
      ]
    }
  ]
}
```

{% hint style="warning" %}
**Filter on process-created and process-ended carefully**

Dropping all `process-created` events removes important forensic data. Target this filter at specific, known-safe process names rather than the entire event type.
{% endhint %}

## Known limitation: enriched fields are not available

Optimization rules are evaluated at parsing time, before enrichment runs. Fields added during enrichment, such as `sekoiaio.tags.*`, are not available when the rule is evaluated. A filter on an enriched field will never match and the rule will have no effect.

Use only fields that appear in the raw parsed event. To check which fields are available at parse time, inspect a raw event in **Events > Search** before you received it.

## Allow the agent to fetch rules

API-created optimization rules are remote rules. The agent does not fetch these rules unless remote optimization rule fetching is enabled.

Enable remote rule fetching at installation time by passing the `--remote-optimization-rules` flag:

```bash
./agent install --intake-key <INTAKE_KEY> --remote-optimization-rules
```

For an existing installation, set `RemoteOptimizationRules` to `true` in the agent configuration file:

```yaml
RemoteOptimizationRules: true
```

Restart the agent after changing the configuration file. The agent then fetches its rules again every hour, so a routine rule update does not require a restart; a restart forces an immediate fetch.

{% hint style="info" %}
**Network access**

The agent must be able to connect to the Sekoia API server over HTTPS on port 443. For the default server, allow outbound access to `api.sekoia.io`.
{% endhint %}

When remote rule fetching is enabled, the agent requests its configuration from the Sekoia API when it starts, then every hour:

```http
GET {server_url}/v1/xdr-agent/agents/config
Sekoia-Agent-ID: <AGENT_ID>
Authorization: IntakeKey <INTAKE_KEY>
```

The response includes the `OptimizationRules` assigned to the agent. The agent loads these remote rules together with any optimization rules defined in its local configuration.

{% hint style="info" %}
**Local and remote rules**

`RemoteOptimizationRules` is required only for optimization rules configured through the Sekoia API. Rules defined in the local agent configuration do not require this setting.
{% endhint %}

To verify that a remote rule loaded successfully, check the agent logs for `Optimization rule loaded`. If the agent cannot compile a rule, inspect the logs for the corresponding compilation error.

## Validate the impact

After creating the rule:

1. Restart the agent, or wait up to one hour for it to fetch the updated configuration.
2. In Sekoia, go to **Events > Search**, filter by the affected intake, and verify that events matching your filter conditions no longer appear.
3. Go to **Home > Settings > Usage** and monitor the volume trend for the intake over the next 24 hours.

If matching events are still arriving after the agent has loaded the rule, check the agent logs for rule compilation errors. A misconfigured field path generates an error like `error getting field accessor for <field>: field <X> is not in a struct`, which means the field path is invalid for the parsed event structure.

## Related articles

- [Log volume reduction strategies](https://docs.sekoia.com/usecases/operate-optimize/log-volume-reduction-strategies): How to choose the right filtering level for your situation.
- [Optimization rules overview](https://docs.sekoia.com/sekoia-solutions/defend/collect/optimization-rules/optimization-rules-overview): Overview of platform-level optimization rules and how they differ from agent-level rules.
- [Create an optimization rule](https://docs.sekoia.com/sekoia-solutions/defend/collect/optimization-rules/create-optimization-rule): How to create a platform-level optimization rule when agent-level filtering is not sufficient.
- [Investigate overusage](https://docs.sekoia.com/usecases/operate-optimize/investigate-overusage): How to identify which sources and event types are driving unexpected volume.
