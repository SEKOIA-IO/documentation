# Reduce log volume without losing the signal you need

Reducing log volume ensures your community remains within fair use limits and focuses your security analysis on high-value data. Effective reduction requires filtering logs as close to the source as possible.

## When too much data hides the useful data

Your environment sends more logs than the SOC needs for detection and investigation. Filtering everything at the platform level may reduce the visible volume, but it still sends unnecessary data to the platform and can remove context that analysts need later.

## Do it in Sekoia

Start filtering as close to the source as possible. The article keeps the source, forwarder, and platform hierarchy, then connects each level to the detailed configuration pages and the operational scenarios where it is useful.

## Before you start

- You know which sources generate the volume you want to reduce. To identify them, see [Investigate fair use overusage](investigate-overusage.md).
- You can change the configuration of the source, of your forwarder or Sekoia Endpoint Agent, or of the intake optimization rules, depending on the filtering level you choose.

## Context

To optimize your consumption, Sekoia recommends a hierarchy of filtering. By applying filters early in the data pipeline, you reduce unnecessary noise before it impacts platform performance or costs.

## Filtering levels

Sekoia recommends following this hierarchy, ordered from most efficient to least efficient:

| Level | Description | Recommended actions | Related documentation |
| :--- | :--- | :--- | :--- |
| **Source level** | The most effective method as it reduces network bandwidth and processing overhead. | <ul><li>**Firewalls/Cloud Services**: Configure the device to only send **Warning** or **Critical** logs. Disable **Info** or **Debug** logging.</li><li>**EDR/Endpoint Protection**: Adjust the agent policy to exclude noisy, non-security-relevant events.</li></ul> | Consult the official vendor documentation for your specific device. |
| **Forwarder level** | If you cannot modify the source configuration, use your collection infrastructure to drop logs. | <ul><li>**Rsyslog/Syslog-ng**: Implement filters to discard specific message types before they are forwarded to Sekoia.</li><li>**Sekoia Endpoint Agent**: Use **Optimization Rules** within the agent configuration to filter events directly on the host.</li></ul> | [Filter logs with Rsyslog](https://docs.sekoia.com/integrations/action_library/overview)<br>[Filter logs with Syslog-ng](https://docs.sekoia.com/integrations/action_library/overview)<br>[Reduce volume in the Sekoia Forwarder](https://docs.sekoia.com/integrations/action_library/overview)<br><br>[Reduce event volume with the Endpoint Agent](https://docs.sekoia.com/integrations/action_library/overview) |
| **Platform level** | As a last resort, you can filter logs when they reach the Sekoia platform. | <ul><li>**Optimization Rules**: Define rules at the intake level to discard specific events. Note that while these events are not stored, they still reach the platform's entry point.</li></ul> | [Create an optimization rule](https://docs.sekoia.com/sekoia-solutions/defend/collect/optimization-rules/create_optimization_rule) |

## Benefits

* **Improved Performance**: Faster query results due to reduced data noise.
* **Cost Management**: Maintain compliance with fair use policies and predictable costs.
* **Signal-to-Noise Ratio**: Security analysts focus on actionable events rather than routine system chatter.

## Use cases

* **Noise reduction**: Excluding known safe, high-frequency events like successful local logins in a non-critical environment.
* **Compliance**: Ensuring only logs required for specific regulatory frameworks are ingested.
* **Troubleshooting**: Temporarily increasing verbosity for a specific asset while keeping other sources filtered.

## Result

You know at which level to filter each noisy source: at the source, on the forwarder or Sekoia Endpoint Agent, or with optimization rules on the platform. Filtering as close to the source as possible reduces ingestion volume while keeping the events your analysts need.

## Related articles

- [Log volume and fair use](https://docs.sekoia.com/getting-started/subscription/log_volume_and_fair_use): Overview of log volume and the fair use policy.
- [Investigate fair use overusage](investigate-overusage.md): How to identify the sources responsible for a usage increase.
- [Reduce event volume with the Sekoia Endpoint Agent](https://docs.sekoia.com/integrations/action_library/overview): How to filter events on the host before transmission.
- [Create an optimization rule](https://docs.sekoia.com/sekoia-solutions/defend/collect/optimization-rules/create_optimization_rule): How to filter events at the intake level.
