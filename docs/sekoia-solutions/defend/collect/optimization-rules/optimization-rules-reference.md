# Optimization rules reference

This reference provides the technical specifications for filters, operators, and actions used when configuring Sekoia.io intake optimization rules.

## Filter operators

 The following binary and unary operators are supported for use in filters:

| Operator | Description | Type |
| :--- | :--- | :--- |
| `==` |  Checks if two values are equal  | Binary |
| `!=` |  Checks if two values are not equal  | Binary |
| `>` |  Left value is greater than the right  | Binary |
| `<` |  Left value is less than the right  | Binary |
| `>=` |  Left value is greater than or equal to the right  | Binary |
| `<=` |  Left value is less than or equal to the right  | Binary |
| `in` |  Left value is in the right collection  | Binary |
| `not in` |  Left value is not in the right collection  | Binary |
| `contains` |  Left value contains the right value  | Binary |
| `not contains` |  Left value does not contain the right value  | Binary |
| `exists` |  Checks if the specified key exists | Unary |
| `not exists` |  Checks if the specified key does not exist  | Unary |

## Value data types
When defining the "value" in a filter, you must match the data type of the field you are evaluating.

* Integer fields: Use raw numbers without quotes (e.g., 4624).
* String fields: Use double quotes (e.g., "failed").
* Collections: Use arrays for "==", "in" or "not in" operators (e.g., `{"field": "action.name", "operator": "in", "value": ["accept", "reject"]}`).

{% hint style="info" %}
Filters only see fields set by the parser. Fields added during enrichment, such as `sekoiaio.tags.*`, never match. See [Optimization rules overview](optimization-rules-overview.md).
{% endhint %}

## Action bitmask values

 A rule can accept a combination of actions specified using a bit mask.

| Action ID | Action Name | Description |
| :--- | :--- | :--- |
| **1** | **Ignore Event** |  Prevents the event from being analyzed or stored in the system. |
| **2** | **Delete Message Field** |  Removes the message field from the event. |
| **4** | **Shrink Event** |  Retains only the minimum required fields necessary for processing. |
| **8** | **Ignore Useless Event** |  Discards the event if the parser extracted no fields from it. Unlike **Ignore Event** (action=1), this action is self-filtering: no filters are required, as it relies on the parser's own warning when nothing could be extracted. |
| **16** | **Delete Non-Standard Fields** |  Deletes fields not included in official ECS or Sekoia Taxonomy. |

{% hint style="info" %}
**Visibility**

Currently, only the **Ignore Event** (action=1) action will have a visible impact on the platform's usage page.
{% endhint %}

{% hint style="success" %}
**When to use Ignore Useless Event (action=8)**

Use this action on intakes that receive noisy or malformed messages that your parser cannot extract any data from. Since the check is done internally by the parser, you do not need to define any filters — the rule can be applied with an empty filter list.
{% endhint %}

## See also
* [Optimization rules overview](optimization-rules-overview.md) to understand how optimization rules work.
* [Create an optimization rule](create-optimization-rule.md) to start creating your rule thanks to our step by step guide. 
