# Create an optimization rule

You can create optimization rules via the Sekoia.io API to automate the filtering and cleaning of your incoming security data.

{% hint style="success" %}
**Prioritize filtering at the source**

Use optimization rules as a last resort for managing log volume. Sekoia.io recommends implementing filters as close to the data source as possible (e.g., at the device or forwarder level) before applying platform-level rules. 
For a detailed hierarchy of filtering methods, see the [Log volume reduction strategies](https://docs.sekoia.com/use-cases/operate-optimize/log-volume-reduction-strategies) guide.
{% endhint %}
    

## Prerequisites

To manage optimization rules via the API, you must have an API key with the following permissions:

* **View intakes**
* **Manage intakes**
* **Manage all communities** (required for global administrators)

## Create a rule via API

To create a new optimization rule, send a POST request to the configuration endpoint.

1. Open your terminal or API client.
2. Prepare your JSON payload including a **description** and an **action**.
3. Define the scope using **community_uuid** and optionally **dialect_uuid** or **intake_uuid**.
4. Add your criteria in the **filters** array using a **field**, **operator**, and **value**.
5. Send the request to `https://api.sekoia.io/v1/sic/conf/intakes/optimization_rules`.

{% hint style="warning" %}
**Respect field types**


You must match the value type to the field definition to avoid runtime errors.
* If the field is an Integer, do not use quotes (e.g., "value": 4624).
* If the field is a String, use quotes (e.g., "value": "netflow").

Using quotes for an integer field will cause the filter to fail.
{% endhint %}

{% hint style="warning" %}
**Optimization rules limitations**


Optimization rules only support parsed fields. Enriched fields (like sekoiaio.tags.*) are not usable in this context.
{% endhint %}

{% hint style="warning" %}
**Sekoia Endpoint Agent intakes**


For an intake collected by the Sekoia Endpoint Agent, optimization rules are applied on the agent itself. The agent only applies rules that match its format, so you must set the **format_uuid** to the Sekoia Endpoint Agent format (or set **agent_id**, which sets it automatically). A rule created on an agent intake without a **format_uuid** will not be applied on the agent.
{% endhint %}

<details>
<summary>Example: Ignore LDAP traffic on NetFlow</summary>

This command ignores NetFlow events based on parsed fields (for example, specific ports or datasets).
```bash
curl --request POST \
--url https://api.sekoia.io/v1/sic/conf/intakes/optimization_rules \
--header 'Authorization: Bearer YOUR_TOKEN' \
--header 'Content-Type: application/json' \
--data '{
  "action": 1,
  "description": "Remove private / private events",
  "community_uuid": "YOUR_COMMUNITY_ID",
  "filters": [
    { "field": "event.dataset", "operator": "==", "value": "netflow" },
    { "field": "destination.port", "operator": "==", "value": 389 }
  ]
}'
```

</details>

<details>
<summary>Example: Ignore unparsed events on a specific intake</summary>

Use action `8` (Ignore Useless Event) to silently drop events that your parser could not extract any data from.
No filters are needed — the rule relies on the parser's internal detection of empty results.
```bash
curl --request POST \
--url https://api.sekoia.io/v1/sic/conf/intakes/optimization_rules \
--header 'Authorization: Bearer YOUR_TOKEN' \
--header 'Content-Type: application/json' \
--data '{
  "action": 8,
  "description": "Ignore events with no parsed data",
  "intake_uuid": "YOUR_INTAKE_UUID"
}'
```

</details>

## Result

Once created, the rule is applied to matching incoming events immediately. You can verify the reduction of ingestion volume on the platform's usage page if you used the **Ignore Event** action. There is no limit to the number of rules you can create.

## Manage existing rules

Use the base path `/v1/sic/conf/intakes/optimization_rules` with the following requests. See the [API documentation](https://docs.sekoia.com/api/configuration/intakes) for details.

| Action | Request |
|---|---|
| List rules and find the rule UUID | `GET` on the base path |
| Read a rule's current configuration | `GET /{uuid}` |
| Disable a rule without deleting it | `POST /{uuid}/disable` |
| Re-enable a rule | `POST /{uuid}/enable` |
| Permanently delete a rule | `DELETE /{uuid}` |

Reads require **View intakes**; writes require **Manage intakes**. See [Prerequisites](#prerequisites) for global administrator permissions.

Existing rules cannot be edited with `PATCH` or `PUT`. To change criteria or action, save the current configuration, create a replacement with `POST` on the base path, verify it, then disable the old rule and delete it only after verification.

{% hint style="warning" %}
**Plan the cutover**

New rules are enabled by default. Creating the replacement first can leave both rules active; disabling the old rule first can leave a gap in filtering. Disabling or deleting a rule does not restore events it already dropped.
{% endhint %}

## See also
* [Optimization rules overview](optimization-rules-overview.md)
* [Optimization rules technical reference](optimization-rules-reference.md) to learn more about filter operators, action bitmask values and more. 
* [Investigate fair use overusage](https://docs.sekoia.com/use-cases/operate-optimize/investigate-overusage) to align your rules on your usage.
