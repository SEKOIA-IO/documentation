# Reference: Operators

The next sections describe the different operators supported by Sekoia Operating Language (`SOL`).

## Count rows

Use the `count` operator to count the number of rows returned by the statement.

```shell
<table name>
| count

```

{% hint style="info" %}
**Count the number of rows in the `events` table**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(30m)
| count

```
{% endtab %}

{% tab title="Results" %}
| count |
| ----- |
| 1284  |
{% endtab %}
{% endtabs %}
{% endhint %}

## Select columns

Use the `select` operator to define the columns to retrieve from the table. The order of the columns defined in the query will define the order of the columns in the results.

```shell
<table name>
| select <column name 1>, <column name 2>

```

{% hint style="info" %}
**Select the columns host.name and source.ip from the `events` table**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| select host.name, source.ip
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| host.name       | source.ip    |
| --------------- | ------------ |
| laptop-chris    | 192.168.2.10 |
| laptop-6a1ec62f | 192.168.2.22 |
| laptop-b3205bc2 | 10.0.0.45    |
{% endtab %}
{% endtabs %}
{% endhint %}

## Distinct

Use the `distinct` operator to list all the unique values of a column.

```shell
<table name>
| distinct <column name>

```

{% hint style="info" %}
**List the unique values of client.ip from the events table**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| distinct client.ip
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| client.ip    |
| ------------ |
| 192.168.2.10 |
| 192.168.2.22 |
| 10.0.0.45    |
{% endtab %}
{% endtabs %}
{% endhint %}

## Where

Use the `where` operator to filter rows by a list of conditions. Use parenthesis and keywords `and`, `or` to define complex conditions.

```shell
<table name>
| where <conditions>

```

{% hint style="info" %}
**Filter the query by excluding events older than `5 days` and retrieving only user agent from `Mac`**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(5d) and user_agent.device.name == 'Mac'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | user\_agent.device.name |
| ------------------------ | ----------------------- |
| 2026-03-26T14:22:03.120Z | Mac                     |
| 2026-03-26T14:19:47.883Z | Mac                     |
| 2026-03-26T14:17:31.554Z | Mac                     |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Filter the query by excluding events older than `5 days` and retrieving only user agent from `Mac` or `Android`**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(5d) and (user_agent.device.name == 'Mac' or user_agent.device.name == 'Android')
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | user\_agent.device.name |
| ------------------------ | ----------------------- |
| 2026-03-26T14:22:03.120Z | Mac                     |
| 2026-03-26T14:20:15.441Z | Android                 |
| 2026-03-26T14:19:47.883Z | Mac                     |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Same as previous but with multiple `where` statements**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(5d)
| where user_agent.device.name == 'Mac' or user_agent.device.name == 'Android'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | user\_agent.device.name |
| ------------------------ | ----------------------- |
| 2026-03-26T14:22:03.120Z | Mac                     |
| 2026-03-26T14:20:15.441Z | Android                 |
| 2026-03-26T14:19:47.883Z | Mac                     |
{% endtab %}
{% endtabs %}
{% endhint %}

### Checking for non-null properties

Many scalar event fields are optional and may not be present in every event. Use `!= null` to keep only rows where a field has a value, or `== null` to find rows where the field is absent.

For list fields, a null check does not test whether the list is empty. In the `alerts` datasource, `threats.name` is a relationship-backed list field, so an empty list is not SQL `NULL`.

{% hint style="info" %}
**Retrieve events where `user.name` is present**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and user.name != null
| select timestamp, host.name, user.name
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | host.name    | user.name     |
| ------------------------ | ------------ | ------------- |
| 2026-03-26T14:22:03.120Z | laptop-chris | ada\_lovelace |
| 2026-03-26T14:19:47.883Z | laptop-chris | grace\_hopper |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `process.command_line` is missing**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and process.name != null and process.command_line == null
| select timestamp, host.name, process.name
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | host.name       | process.name |
| ------------------------ | --------------- | ------------ |
| 2026-03-26T14:20:15.441Z | laptop-6a1ec62f | svchost.exe  |
| 2026-03-26T14:17:31.554Z | laptop-b3205bc2 | lsass.exe    |
{% endtab %}
{% endtabs %}
{% endhint %}

For example, in the `alerts` datasource, use the following expressions for the `threats.name` list field:

| Goal | Expression |
| --- | --- |
| Select alerts without a non-null threat name | `not threats.name` |
| Select alerts with at least one non-null threat name | `not (not threats.name)` |

The nested `not` expression checks whether this list field contains a non-null value. It is not a generic list-length operator. For a complete explanation, including why `!= null` is not a substitute, see [How to filter empty list fields](sol-how-to-guides.md#how-to-filter-empty-list-fields).

## Nested query

Use the `in` operator to use the results of a previous query.

```shell
let query = <table name> | select <column name>;

<table name>
| where <column name> in query

```

{% hint style="info" %}
{% tabs %}
{% tab title="Query" %}
```shell
let chromium_browsers =  events
| where timestamp > ago(30d)
| where process.command_line contains " --type=renderer " and process.command_line contains " --extension-process "
| distinct process.command_line;

events
| where timestamp > ago(1h)
| where process.command_line in chromium_browsers
| aggregate count_agents=count_distinct(agent.id), executables=make_set(process.executable) by process.name
| order by count_agents

```
{% endtab %}

{% tab title="Results" %}
| process.name | count\_agents | executables                        |
| ------------ | ------------- | ---------------------------------- |
| chrome       | 304           | \["chrome.exe"]                    |
| chrome.exe   | 290           | \["chrome.exe", "chrome\_sandbox"] |
{% endtab %}
{% endtabs %}
{% endhint %}

## Sort results

Use the `order by` operator to sort rows by a column. The default sort order is descending.

```shell
<table name>
| order by  <column name> <desc | asc>

```

{% hint style="info" %}
**Order the rows by the timestamp column in ascending order**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| order by timestamp asc
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | host.name       | source.ip    |
| ------------------------ | --------------- | ------------ |
| 2026-03-19T00:00:01.002Z | laptop-6a1ec62f | 10.0.0.45    |
| 2026-03-19T00:00:04.118Z | laptop-chris    | 192.168.2.10 |
| 2026-03-19T00:00:07.553Z | laptop-b3205bc2 | 192.168.2.22 |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Order alerts by descending urgency and ascending first\_seen\_at**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(1h)
| select short_id, rule_name, urgency, first_seen_at
| order by urgency desc, first_seen_at asc
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| short\_id | rule\_name                 | urgency | first\_seen\_at          |
| --------- | -------------------------- | ------- | ------------------------ |
| ALT-0042  | SEKOIA Intelligence Feed   | 95      | 2026-03-20T08:14:22.000Z |
| ALT-0087  | Suspicious Mshta Execution | 80      | 2026-03-21T11:03:47.000Z |
| ALT-0031  | Suspicious Mshta Execution | 80      | 2026-03-22T09:55:10.000Z |
{% endtab %}
{% endtabs %}
{% endhint %}

## Limit results

Use the `limit` operator to retrieve the last n number of rows based on the current sort order.

```shell
<table name>
| limit <integer>

```

{% hint style="info" %}
**Get `1000` events from `events` table**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| limit 1000

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | host.name       | source.ip    |
| ------------------------ | --------------- | ------------ |
| 2026-03-26T14:22:03.120Z | laptop-chris    | 192.168.2.10 |
| 2026-03-26T14:21:58.774Z | laptop-6a1ec62f | 192.168.2.22 |
| 2026-03-26T14:21:44.331Z | laptop-b3205bc2 | 10.0.0.45    |
{% endtab %}
{% endtabs %}
{% endhint %}

## Get the Top n rows

Use the `top` operator to returns the first n rows sorted by the specified column.

```shell
<table name>
| top <integer> by <column name> [asc | desc]

```

{% hint style="info" %}
**Get the top `5` alerts with the most occurrences from `alerts` table in the last 7 days**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(7d)
| top 5 by occurrences

```
{% endtab %}

{% tab title="Results" %}
| rule\_name                       | occurrences |
| -------------------------------- | ----------- |
| SEKOIA Intelligence Feed         | 312         |
| Suspicious Mshta Execution       | 204         |
| Brute Force Authentication       | 187         |
| Credential Dumping via Mimikatz  | 143         |
| Suspicious PowerShell Invocation | 98          |
{% endtab %}
{% endtabs %}

Note that the query below is equivalent.

```shell
alerts
| where created_at > ago(7d)
| order by occurrences desc
| limit 5

```
{% endhint %}

## Create calculated columns

You can use `select` or `extend` operators to create calculated columns. Use `select` to specify the columns to display. When using `extend`, the calculated column is appended to the end of the table.

```shell
<table name>
| select <new column name> = <column name 1> + <column name 2>

```

{% hint style="info" %}
**Create a calculated column named total that sums the `time_to_detect`, `time_to_respond` and `time_to_resolve` values**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(1h)
| limit 100
| select total = time_to_detect + time_to_respond + time_to_resolve

```
{% endtab %}

{% tab title="Results" %}
| total   |
| ------- |
| 3847.20 |
| 2103.55 |
| 1589.80 |
{% endtab %}
{% endtabs %}
{% endhint %}

## Aggregate rows

Use the `aggregate` operator to group rows by a column and perform aggregations with a chosen function: `count`, `sum`, `min`, `max`, `avg`, `count_distinct`, `make_set`, `countif`.

```shell
<table name>
| aggregate <function> by <column name>

```

{% hint style="info" %}
**Count the number of events per asset in the `events` table**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| aggregate count() by sekoiaio.any_asset.name
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| sekoiaio.any\_asset.name | count |
| ------------------------ | ----- |
| laptop-6a1ec62f          | 16    |
| laptop-chris             | 525   |
| laptop-b3205bc2          | 517   |
{% endtab %}
{% endtabs %}

Note that you can specify a column name for the aggregation. In the example below, the column name is defined as `total`.

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| aggregate total = count() by sekoiaio.any_asset.name
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| sekoiaio.any\_asset.name | total |
| ------------------------ | ----- |
| laptop-6a1ec62f          | 16    |
| laptop-chris             | 525   |
| laptop-b3205bc2          | 517   |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Count the number of events per source.ip and per action.outcome in the `events` table**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp >= ago(24h) and event.category == 'authentication'
| aggregate count() by source.ip, action.outcome

```
{% endtab %}

{% tab title="Results" %}
| source.ip    | action.outcome | count |
| ------------ | -------------- | ----- |
| 192.168.2.10 | success        | 142   |
| 192.168.2.10 | failure        | 33    |
| 1.5.178.82   | success        | 136   |
| 1.5.178.82   | failure        | 24    |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Sum the values of 'time\_to\_detect' column in the `alerts` table**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(1h)
| aggregate sum(time_to_detect)
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| sum\_time\_to\_detect |
| --------------------- |
| 284610.40             |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Retrieve the minimum value of 'time\_to\_detect' column in the `alerts` table**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(1h)
| aggregate min(time_to_detect)
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| min\_time\_to\_detect |
| --------------------- |
| 12.50                 |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Retrieve the maximum value of 'time\_to\_detect' column in the `alerts` table**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(1h)
| aggregate max(time_to_detect)
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| max\_time\_to\_detect |
| --------------------- |
| 7284.00               |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Calculate the average value of 'time\_to\_detect' column in the `alerts` table**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(1h)
| aggregate avg(time_to_detect)
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| avg\_time\_to\_detect |
| --------------------- |
| 1035.66               |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Count unique values of 'source.ip' column in the `events` table**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| aggregate count_distinct(source.ip)
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| count\_distinct\_source.ip |
| -------------------------- |
| 47                         |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Create an array of the set of distinct values of 'source.ip' column in the `events` table**

Note that `null` values are ignored.

{% tabs %}
{% tab title="Query" %}
```shell
events
| where created_at > ago(1h)
| aggregate make_set(source.ip)
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| make\_set\_source.ip                                         |
| ------------------------------------------------------------ |
| \["192.168.2.10", "192.168.2.22", "10.0.0.45", "1.5.178.82"] |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Count allowed and denied network events per destination port using `countif`**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp >= ago(24h) and event.category == 'network'
| aggregate allowed = countif(action.outcome == 'success'), denied = countif(action.outcome == 'failure') by destination.port
| order by denied desc
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| destination.port | allowed | denied |
| ---------------- | ------- | ------ |
| 443              | 8412    | 124    |
| 80               | 3201    | 87     |
| 22               | 145     | 63     |
{% endtab %}
{% endtabs %}
{% endhint %}

## Render results in chart

Use the `render` operator to display results in a chart to identify more easily anomalies or outliers. Supported charts are:

* `number`
* `piechart`
* `columnchart`
* `barchart`
* `linechart`
* `sankey`
* `geomap`

```shell
<table name>
| aggregate <function> by <column name>
| render <chart_type> with (x=<column name>, y=<column name>, breakdown_by=<column name>, mode=<grouped | stacked>)

```

For the `sankey` chart, the syntax uses `source`, `target`, and `value` parameters instead:

```shell
<table name>
| aggregate <function> by <source column>, <target column>
| render sankey with (source=<source column>, target=<target column>, value=<value column>)

```

For the `geomap` chart, use one of the following syntaxes:

```shell
<table name>
| aggregate <function> by <country column>
| render geomap with (country=<country column>, value=<value column>)

```

```shell
<table name>
| aggregate <function> by <latitude column>, <longitude column>
| render geomap with (lat=<latitude column>, lon=<longitude column>, label=<label column>, value=<value column>)

```

The `country` parameter accepts ISO 3166-1 alpha-2 country codes and full English country names. Use either `country` or the `lat` and `lon` parameters; they cannot be combined. For country maps, `value` controls the color intensity of each country. For coordinate maps, `value` controls the bubble size and `label` can identify the location. The `label` and `value` parameters are optional.
 
{% hint style="info" %}
**Count the number of events per asset in the events table and render it in a bar chart**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| aggregate count() by sekoiaio.any_asset.name
| render barchart with (y=sekoiaio.any_asset.name)
| limit 100
```
{% endtab %}
{% tab title="Results" %}
| sekoiaio.any_asset.name | count |
| ----------------------- | ----- |
| laptop-6a1ec62f         | 16    |
| laptop-chris            | 525   |
| laptop-b3205bc2         | 517   |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Visualize network flows between source and destination IPs as a Sankey chart**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| aggregate count() by source.ip, destination.ip
| limit 50
| render sankey with (source=source.ip, target=destination.ip, value=count)

```
{% endtab %}

{% tab title="Results" %}
A Sankey chart showing the volume of connections from each source IP to each destination IP.
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Visualize authentication failures by source country on a map**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| where event.category == "authentication" and action.outcome == "failure"
| aggregate count() by source.geo.country_iso_code
| render geomap with (country=source.geo.country_iso_code, value=count)

```
{% endtab %}

{% tab title="Results" %}
A world map in which each country is colored according to the number of authentication failures originating from it.
{% endtab %}
{% endtabs %}
{% endhint %}

## Join tables

Use the `join` operator to combine data from multiple tables, enriching the data context, filtering more accurately data.

Available `join` types are:

* **inner join**: Returns records that have matching values in both tables (default)
* **left join**: Returns all records from the left table, and the matched records from the right table
* **leftanti join**: Returns only records from the left table that have **no match** in the right table
* **rightanti join**: Returns only records from the right table that have **no match** in the left table

```shell
<left table name>
| inner join <right table name> on <left column name> == <right column name>
| select <model object>.<right column name>, <left column name>

```

When performing `join`, the right table is injected into a `model` object.

This `model` object (similar to a class Object in code development) contains a set properties. Each `property` represents a `column` of the original table.

{% hint style="info" %}
By convention, we consider that when using `join`, the **left part** of the statement represents the column of the **left table** and the **right part** of the statement represents the column of the **right table**.
{% endhint %}

{% hint style="info" %}
**Join the tables events and intakes**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| limit 100
| inner join intakes on sekoiaio.intake.uuid == uuid   // sekoiaio.intake.uuid belongs to events table and uuid belongs to intakes table
| distinct intake.name

```
{% endtab %}

{% tab title="Results" %}
| intake.name  |
| ------------ |
| Sekoia Agent |
| Zscaler      |
| Zscaler ZIA  |
{% endtab %}
{% endtabs %}

The `model` object default name is related to the table name it is originating from. In this case, the model name is `intake` since the join was performed on the `intakes` table.
{% endhint %}

{% hint style="info" %}
**Join the tables alerts and entities**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(24h)
| limit 100
| inner join entities on entity_uuid == uuid   // entity_uuid belongs to alerts table and uuid belongs to entities table
| distinct entity.name

```
{% endtab %}

{% tab title="Results" %}
| entity.name        |
| ------------------ |
| HQ - London Office |
| Cambridge Campus   |
{% endtab %}
{% endtabs %}

The `model` object default name is related to the table name it is originating from. In this case, the model name is `entity` since the join was performed on the `entities` table.
{% endhint %}

{% hint style="info" %}
**Join the tables alerts and assets**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| join assets on assets.uuid == uuid
| select short_id, rule_name, asset.name, asset.type
| limit 10

```
{% endtab %}

{% tab title="Results" %}
| short\_id    | rule\_name                                                    | asset.name      | asset.type |
| ------------ | ------------------------------------------------------------- | --------------- | ---------- |
| ALqUHCbZMbnY | Mshta Suspicious Child Process                                | desktop-4932-vm | host       |
| ALK5mN68LpbB | Mshta Command From A Scheduled Task                           | desktop-4932-vm | host       |
| ALWzDs9pcVVb | CrowdStrike Falcon Intrusion Detection                        | root            | account    |
| ALQbzwMvo1Aj | CrowdStrike Falcon Intrusion Detection Informational Severity | root            | account    |
| ALTwu5cU16LK | PsExec Process                                                | root            | account    |
| ALHGJU7tcoGb | CrowdStrike Falcon Intrusion Detection                        | root            | account    |
| ALqPWeuUow4p | CrowdStrike Falcon Intrusion Detection High Severity          | root            | account    |
{% endtab %}
{% endtabs %}

The `model` object default name is related to the table name it is originating from. In this case, the model name is `asset` since the join was performed on the `assets` table.
{% endhint %}

{% hint style="info" %}
**Define model object name**

In this example, we define a specific name for the model object with the into operator.

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(24h)
| inner join entities on entity_uuid == uuid into my_entity
| select my_entity.name
```
{% endtab %}

{% tab title="Results" %}
| my\_entity.name    |
| ------------------ |
| HQ - London Office |
| Cambridge Campus   |
{% endtab %}
{% endtabs %}
{% endhint %}

### Anti-join

Anti-join operators (`leftanti join` and `rightanti join`) are used to find rows that have **no match** in the other table. They are particularly useful for anomaly detection and threat hunting: detecting new, unknown, or unexpected values by comparing against a known baseline.

Unlike `inner` or `left` joins, anti-joins do **not** produce a `model` object — they simply filter rows.

{% hint style="warning" %}
Fields used in the `on` clause should not contain `null` values. Rows where a join field is `null` will not match and will always appear in the anti-join result. Filter them out beforehand with `| where <field> != null`.
{% endhint %}

{% hint style="info" %}
**Detect source IPs not seen in a known intake (leftanti)**

Find all source IPs that appear in your events in the last 24 hours but **not** in a specific intake — useful to spot unexpected data sources.

```shell
let known_ips = events
| where timestamp > ago(24h)
| where sekoiaio.intake.dialect_uuid == "1a1502f5-5a93-44b4-b0b5-359bbcb14902"
| distinct source.ip;

events
| where timestamp > ago(24h)
| distinct source.ip
| leftanti join known_ips on source.ip
```
{% endhint %}

{% hint style="info" %}
**Detect new (host, user) pairs not seen in the past 7 days (leftanti)**

Compare the last 24 hours of activity against the previous 7 days to surface new host/user combinations — useful to detect lateral movement.

```shell
let baseline = events
| where timestamp between (ago(7d) .. ago(1d))
| where host.name != null and user.name != null
| distinct host.name, user.name;

events
| where timestamp > ago(1d)
| where host.name != null and user.name != null
| distinct host.name, user.name
| leftanti join baseline on host.name, user.name
```
{% endhint %}

{% hint style="info" %}
**Find IPs seen globally but absent from a specific source (rightanti)**

The `rightanti` variant returns rows from the **right** table with no match on the left. Useful when the reference dataset is your starting point.

```shell
let all_ips = events
| where timestamp > ago(24h)
| distinct source.ip;

events
| where timestamp > ago(24h)
| where sekoiaio.intake.dialect_uuid == "1a1502f5-5a93-44b4-b0b5-359bbcb14902"
| distinct source.ip
| rightanti join all_ips on source.ip
```
{% endhint %}

## Lookup

Use the `lookup` operator to extend a table with values from another table. Prefer `lookup` over `join` when the right table is small enough to fit into memory to improve query performance.

Like `join`, `lookup` injects the right table into a `model` object. The `into` clause names that object. Without `into`, the object takes a default name derived from the right table name, as for `join`. The result does not repeat the right table columns used in the matching condition.

{% hint style="info" %}
**A lookup is always a left lookup**

All rows from the left table remain in the result. For an unmatched row, the `model` object is empty. When several rows of the right table match, the result contains one enriched row per match.
{% endhint %}

{% hint style="warning" %}
**Multiple matches and aggregations**

When a lookup condition matches several rows in the right table, the lookup returns one enriched row per match. A subsequent `aggregate` can therefore count the same source row more than once. The same applies to `join`.

To count source events uniquely, use `count_distinct()` on an event identifier.
{% endhint %}

For an equality lookup, compare one column of each table:

```shell
<left table name>
| lookup <right table name> on <left column name> == <right column name> into <model object name>
```

For more complex matching conditions, such as a function call or a range comparison, use a predicate lookup:

```shell
<left table name>
| lookup <right table name>
    on <predicate>
    into <model object name>
```

In a predicate lookup, qualify every field of the left table with `$left.` and every field of the right table with `$right.`.

{% hint style="info" %}
**Enrich events with the label of a matching CIDR range**

The `known_scanner_ranges` dataset holds `cidr` and `label` columns.

```shell
events
| where timestamp > ago(24h)
| lookup known_scanner_ranges
    on cidr_match($left.source.ip, $right.cidr)
    into matched_range
| select timestamp, source.ip, matched_range.label
| limit 100
```
{% endhint %}

A predicate lookup is not pushed down to the datasource. For the complete pattern, which filters events with `cidr_match()` before the lookup, see [Enrich events using a CIDR dataset](sol-datasets.md#enrich-events-using-a-cidr-dataset).

## Compare

Use the following operators to compare values.

| Comparator | Description               | Examples           |
| ---------- | ------------------------- | ------------------ |
| ==         | Equals                    | `1 == 1`           |
| =\~        | Equals (case insensitive) | `'.exe' == '.EXE'` |
| !=         | Not equals                | `1 != 0`           |
| <          | Less                      | `1 < 10`           |
| <=         | Less or equals            | `4 <= 5`           |
| >          | Greater                   | `20 > 10`          |
| >=         | Greater or equals         | `5 >= 4`           |

## In

Use the `in` operator to filter the rows based on a set of case-sensitive strings. Use `in~` to filter on a set of case-insensitive strings.

```shell
<table name>
| where <column name> in [<value 1>, <value 2>]

```

{% hint style="info" %}
**Find events where `client.ip` equals to theses values: 192.168.0.1, 192.168.0.2.**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where client.ip in ['192.168.0.1', '192.168.0.2']
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | client.ip   |
| ------------------------ | ----------- |
| 2026-03-26T14:22:03.120Z | 192.168.0.1 |
| 2026-03-26T14:19:47.883Z | 192.168.0.2 |
| 2026-03-26T14:17:31.554Z | 192.168.0.1 |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `process.name` equals to theses values ignoring case-sensitivity: powershell.exe, powershell\_ise.exe**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where process.name in~ ['powershell.exe', 'powershell_ise.exe']
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | process.name        |
| ------------------------ | ------------------- |
| 2026-03-26T14:20:15.441Z | powershell.exe      |
| 2026-03-26T14:18:52.007Z | PowerShell.exe      |
| 2026-03-26T14:15:33.229Z | powershell\_ise.exe |
{% endtab %}
{% endtabs %}
{% endhint %}

## Contains

Use the `contains` operator to filter the rows that contains a case-sensitive string. Use `contains~` to switch to case-insensitive strings.

```shell
<table name>
| where <column name> contains <value 1>

```

{% hint style="info" %}
**Find events where `user.full_name` contains the string `Admin` (case sensitive)**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where user.full_name contains 'Admin'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | user.full\_name |
| ------------------------ | --------------- |
| 2026-03-26T14:22:03.120Z | Admin User      |
| 2026-03-26T14:19:47.883Z | AdminSecOps     |
| 2026-03-26T14:17:31.554Z | John Admin      |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `user.full_name` contains the string `ADMIN` (case insensitive)**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where user.full_name contains~ 'ADMIN'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | user.full\_name |
| ------------------------ | --------------- |
| 2026-03-26T14:22:03.120Z | Admin User      |
| 2026-03-26T14:20:15.441Z | admin-svc       |
| 2026-03-26T14:19:47.883Z | AdminSecOps     |
{% endtab %}
{% endtabs %}
{% endhint %}

## Starts with

Use the `startswith` operator to filter rows that starts with a case-sensitive string. Use `startswith~` to switch to case-insensitive strings.

```shell
<table name>
| where <column name> startswith <pattern>

```

{% hint style="info" %}
**Find events where `url.domain` starts with the string `api.prod`**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where url.domain startswith 'api.prod'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | url.domain              |
| ------------------------ | ----------------------- |
| 2026-03-26T14:22:03.120Z | api.prod.example.com    |
| 2026-03-26T14:19:47.883Z | api.prod-eu.example.com |
| 2026-03-26T14:17:31.554Z | api.prod.internal       |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `process.command_line` starts with the string `Invoke` ignoring case-sensitivity**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where process.command_line startswith~ 'Invoke'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | process.command\_line                                |
| ------------------------ | ---------------------------------------------------- |
| 2026-03-26T14:22:03.120Z | Invoke-Expression -Command "IEX (New-Object Net...)" |
| 2026-03-26T14:19:47.883Z | invoke-webrequest -Uri http://malicious.example.com  |
| 2026-03-26T14:17:31.554Z | Invoke-Mimikatz -DumpCreds                           |
{% endtab %}
{% endtabs %}
{% endhint %}

## Ends with

Use the `endswith` operator to filter rows that ends with a case-sensitive string. Use `endswith~` to switch to case-insensitive strings.

```shell
<table name>
| where <column name> endswith <pattern>

```

{% hint style="info" %}
**Find events where `url.path` ends with the string `/admin`**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where url.path endswith '/admin'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | url.path         |
| ------------------------ | ---------------- |
| 2026-03-26T14:22:03.120Z | /dashboard/admin |
| 2026-03-26T14:19:47.883Z | /api/v1/admin    |
| 2026-03-26T14:17:31.554Z | /admin           |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `process.command_line` ends with the string `.DLl` ignoring case-sensitivity**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where process.command_line endswith~ '.DLl'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | process.command\_line                        |
| ------------------------ | -------------------------------------------- |
| 2026-03-26T14:22:03.120Z | rundll32.exe C:\Windows\System32\shell32.dll |
| 2026-03-26T14:19:47.883Z | regsvr32.exe /s C:\Temp\malicious.DLL        |
| 2026-03-26T14:17:31.554Z | C:\Windows\System32\svchost.exe kernel32.DLl |
{% endtab %}
{% endtabs %}
{% endhint %}

## Not

Use the `not` operator to negate any comparison.

```shell
<table name>
| where not <column name> <comparison operator> <pattern>

```

{% hint style="info" %}
**Find events where `client.ip` does not equal to theses values: 192.168.0.1, 192.168.0.2**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where not client.ip in ['192.168.0.1', '192.168.0.2']
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | client.ip    |
| ------------------------ | ------------ |
| 2026-03-26T14:22:03.120Z | 192.168.2.10 |
| 2026-03-26T14:20:15.441Z | 10.0.0.45    |
| 2026-03-26T14:19:47.883Z | 1.5.178.82   |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `user.full_name` does not contain the string `Admin` (case sensitive)**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where not user.full_name contains 'Admin'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | user.full\_name |
| ------------------------ | --------------- |
| 2026-03-26T14:22:03.120Z | john.doe        |
| 2026-03-26T14:20:15.441Z | alice.smith     |
| 2026-03-26T14:19:47.883Z | bob.jones       |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `process.command_line` does not start with the string `Invoke` ignoring case-sensitivity**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where not process.command_line startswith~ 'Invoke'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | process.command\_line                      |
| ------------------------ | ------------------------------------------ |
| 2026-03-26T14:22:03.120Z | C:\Windows\System32\svchost.exe -k netsvcs |
| 2026-03-26T14:20:15.441Z | chrome.exe --type=renderer                 |
| 2026-03-26T14:19:47.883Z | python.exe script.py                       |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Find events where `process.command_line` does not end with the string `.DLl` ignoring case-sensitivity**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(1h)
| where not process.command_line endswith~ '.DLl'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | process.command\_line                      |
| ------------------------ | ------------------------------------------ |
| 2026-03-26T14:22:03.120Z | powershell.exe -ExecutionPolicy Bypass     |
| 2026-03-26T14:20:15.441Z | cmd.exe /c whoami                          |
| 2026-03-26T14:19:47.883Z | python.exe -c "import os; os.system('id')" |
{% endtab %}
{% endtabs %}
{% endhint %}

## Regex

Use the `matches regex` operator to filter the rows based on a regex pattern.

```shell
<table name>
| where <column name> matches regex <pattern>

```

| Pattern | Description                                                                                                                                                                                                                                              | Example                                                                                                                                                                |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `.`     | Matches any character                                                                                                                                                                                                                                    | `ab.` matches 'aba', 'abb', 'abz'                                                                                                                                      |
| `?`     | Repeat the preceding character zero or one times                                                                                                                                                                                                         | `abc?` matches 'ab' and 'abc'                                                                                                                                          |
| `+`     | Repeat the preceding character one or more times                                                                                                                                                                                                         | `ab+` matches 'ab', 'abb', 'abbb'                                                                                                                                      |
| `*`     | Repeat the preceding character zero or more times                                                                                                                                                                                                        | `ab*` matches 'a', 'ab', 'abb', 'abbb'                                                                                                                                 |
| `{}`    | Minimum and maximum number of times the preceding character can repeat                                                                                                                                                                                   | <p><code>a{2}</code> matches 'aa'<br><code>a{2,5}</code> matches 'aa', 'aaa' and 'aaaa'<br><code>a{2,}</code> matches 'a' repeated two or more times</p>               |
| \`      \| \`                                                                                                                                                                                                                                                       | OR operator. The match will succeed if the longest pattern on either the left side OR the right side matches                                                           |
| `(...)` | Forms a group. You can use a group to treat part of the expression as a single character                                                                                                                                                                 | `abc(def)?` matches 'abc' and 'abcdef' but not 'abcd'                                                                                                                  |
| `[...]` | <p>Match one of the character in the brackets<br>Inside the brackets, <code>-</code> indicates a range unless <code>-</code> is the first character or escaped<br>A <code>^</code> before a character in the brackets negates the character or range</p> | <p><code>[abc]</code> matches 'a', 'b', 'c'<br><code>[-abc]</code> matches '-', 'a', 'b', 'c'<br><code>[^abc]</code> matches any character except 'a', 'b', or 'c'</p> |

The `matches regex` operator uses a restricted regex syntax.

### Unsupported constructs

The following constructs are **not supported**. Using them will return no results without an error message.

| Unsupported construct    | Example                                      |
| ------------------------ | -------------------------------------------- |
| Non-capturing groups     | `(?:pattern)`                                |
| Named capture groups     | `(?P<name>pattern)`                          |
| Inline flags             | `(?i)`, `(?m)`, `(?s)`                       |
| Lookaheads / lookbehinds | `(?=...)`, `(?!...)`, `(?<=...)`, `(?<!...)` |
| Backreferences           | `\1`, `\k<name>`                             |

{% hint style="info" %}
Some characters are reserved as operators: `.` `?` `+` `*` `|` `{` `}` `[` `]` `(` `)` `"` `\` .\
Escape reserved operators with a preceding backslash `\` or surround them with double quotes `""`.\
`\@` renders as a literal '@'.\
`\\` renders as a literal ''.\
`"john@smith.com"` renders as 'john@smith.com'.
{% endhint %}

{% hint style="info" %}
**Find events where `file.name` contains '.sh'**

{% tabs %}
{% tab title="Query" %}
```shell
let StartTime = ago(1h);
let EndTime = now();

events
| where timestamp between (StartTime .. EndTime)
| where file.name matches regex '.*\.sh'
| limit 100

```
{% endtab %}

{% tab title="Results" %}
| timestamp                | file.name         |
| ------------------------ | ----------------- |
| 2026-03-26T14:22:03.120Z | deploy.sh         |
| 2026-03-26T14:19:47.883Z | cleanup.sh        |
| 2026-03-26T14:17:31.554Z | install\_agent.sh |
{% endtab %}
{% endtabs %}
{% endhint %}

## Variables

Use the `let` operator to define variables.

```shell
let <variable name> = <string | integer>;

<table name>
| where <column name> == <variable name>

```

{% hint style="info" %}
**Count the number of events in the last 24 hours**

{% tabs %}
{% tab title="Query" %}
```shell
let StartTime = ago(24h);
let EndTime = now();

events
| where event.created > StartTime and event.created <= EndTime
| count

```
{% endtab %}

{% tab title="Results" %}
| count |
| ----- |
| 8924  |
{% endtab %}
{% endtabs %}
{% endhint %}

## Comments

Use `//` to add comments in the query.

{% hint style="info" %}
```shell
// Comment the filtering condition

<table name>
//| where <column name> = <variable name>
| limit 100

```
{% endhint %}

## Related articles

### Getting Started & Overview

* [SOL Overview](sol-overview.md): Sekoia Operating Language overview.
* [SOL Getting Started](sol-getting-started.md): This tutorial walks you through writing your first SOL queries. By the end, you'll be able to search events, filter results, and save queries for reuse.
* [SOL Best Practices](sol-best-practices.md): Best practices to use SOL effectively.

### User Guides

* [Create and Manage Queries](../query_builder/create-manage-queries.md): Create and manage queries using SOL.
* [SOL How-to Guides](sol-how-to-guides.md): Learn how to use the main functions of SOL to reach your goals (aggregate data, join tables, use external data, build a query library...).
* [SOL Query Examples](sol-query-examples.md): Get inspiration from our examples.
* [SOL Datasets](sol-datasets.md): Discover the CSV import feature that enables SOC analysts to enrich security investigations by importing external data sources directly into the SOL query environment.

### Technical Reference

* [SOL Data Sources Reference](sol-ref-datasources.md): Technical references to access security data within the Sekoia platform thanks to SOL.
* [SOL Functions Reference](sol-ref-functions.md): Reference article regarding functions used in SOL.
