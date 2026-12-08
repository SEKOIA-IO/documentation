# Reference: Functions

## Datetime: now()

Returns the current **UTC** time, optionally offset by a given timespan.

**Syntax**

```shell
now([offset])
```

**Parameters**

* `offset` (optional): A timespan to subtract from the current time (e.g., `-2d` for 2 days ago).

**Return Value**

Returns the current UTC datetime, optionally shifted by the given offset.

{% hint style="info" %}
{% tabs %}
{% tab title="Query" %}
```shell
let time = now();

let time_earlier = now(-2d);

```
{% endtab %}

{% tab title="Results" %}
| variable      | result                   |
| ------------- | ------------------------ |
| time          | 2026-03-26T10:30:00.000Z |
| time\_earlier | 2026-03-24T10:30:00.000Z |
{% endtab %}
{% endtabs %}
{% endhint %}

## Datetime: ago()

Returns a datetime value equal to the current UTC time minus the timespan.

**Syntax**

```shell
ago(<timespan>)
```

**Parameters**

* `timespan`: A time interval using suffix notation (required).

| Suffix | Description          | Example | Length of time |
| ------ | -------------------- | ------- | -------------- |
| d      | day time interval    | `2d`    | 2 days         |
| h      | hour time interval   | `1h`    | 1 hour         |
| m      | minute time interval | `30m`   | 30 minutes     |
| s      | second time interval | `10s`   | 10 seconds     |

**Return Value**

Returns a datetime equal to the current UTC time minus the specified timespan.

{% hint style="info" %}
```shell
let time = ago(1h);

```
{% endhint %}

## Timestamp: bin()

Rounds values down to an integer multiple of a given bin size.

**Syntax**

```shell
bin(<value>, <bin_size>)
```

**Parameters**

* `value`: The value to round down (required).
* `bin_size`: The interval size to round to (required). Supports timespans (e.g., `1d`, `1h`) and numeric values.

**Return Value**

Returns the value rounded down to the nearest multiple of `bin_size`.

{% hint style="info" %}
{% tabs %}
{% tab title="Query" %}
```shell
events
| aggregate count() by bin(timestamp, 1d)

```
{% endtab %}

{% tab title="Results" %}
| bin\_timestamp           | count |
| ------------------------ | ----- |
| 2026-03-20T00:00:00.000Z | 6234  |
| 2026-03-21T00:00:00.000Z | 7891  |
| 2026-03-22T00:00:00.000Z | 7234  |
{% endtab %}
{% endtabs %}
{% endhint %}

## Year

Returns the year by a given date in the following format: `YYYY`.

**Syntax**

```shell
year(<date>)
```

**Parameters**

* `date`: A datetime value (required).

**Return Value**

Returns the year in `YYYY` format.

{% hint style="info" %}
{% tabs %}
{% tab title="Query" %}
```shell
let time = year(now());

```
{% endtab %}

{% tab title="Results" %}
| result |
| ------ |
| 2026   |
{% endtab %}
{% endtabs %}
{% endhint %}

## Month

Returns the year and month by a given date in the following format: `YYYY-MM`.

**Syntax**

```shell
month(<date>)
```

**Parameters**

* `date`: A datetime value (required).

**Return Value**

Returns the year and month in `YYYY-MM` format.

{% hint style="info" %}
{% tabs %}
{% tab title="Query" %}
```shell
let time = month(now());

```
{% endtab %}

{% tab title="Results" %}
| result  |
| ------- |
| 2026-03 |
{% endtab %}
{% endtabs %}
{% endhint %}

## Week

Returns the year and week number by a given date in the following format: `YYYY - Week {week number}`.

**Syntax**

```shell
week(<date>)
```

**Parameters**

* `date`: A datetime value (required).

**Return Value**

Returns the year and week number in `YYYY - Week {week number}` format.

{% hint style="info" %}
{% tabs %}
{% tab title="Query" %}
```shell
let time = week(now());

```
{% endtab %}

{% tab title="Results" %}
| result         |
| -------------- |
| 2026 - Week 13 |
{% endtab %}
{% endtabs %}
{% endhint %}

## To scalar

Use the `toscalar` function to return a constant value of a statement.

**Syntax**

```shell
toscalar(<expression>)
```

**Parameters**

* `expression`: A SOL expression or subquery that returns a single value (required).

**Return Value**

Returns the scalar value of the expression, usable as a constant in the rest of the query.

{% hint style="info" %}
{% tabs %}
{% tab title="Query" %}
```shell
let total = toscalar(alerts | where created_at >= ago(7d) | count);

alerts
| where created_at >= ago(7d)
| aggregate count() by detection_type
| extend percentage = (count / total) * 100

```
{% endtab %}

{% tab title="Results" %}
| detection\_type   | count | percentage |
| ----------------- | ----- | ---------- |
| Sigma             | 238   | 88.81      |
| Sigma Correlation | 14    | 5.22       |
| CTI Retrohunt     | 5     | 1.86       |
{% endtab %}
{% endtabs %}
{% endhint %}

## String: tolower()

Converts a string to lowercase. This function is useful for normalizing text data for case-insensitive comparisons and analysis.

**Syntax**

```shell
tolower(<string>)
```

**Parameters**

* `string`: A string value to be converted to lowercase

**Return Value**

Returns the lowercase version of the input string.

{% hint style="info" %}
Normalize user names to lowercase for consistent analysis:

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and user.name != null
| aggregate count_by_user = count() by user.name
| aggregate sum(count_by_user) by normalized_user = tolower(user.name)
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| normalized\_user | sum\_count\_by\_user |
| ---------------- | -------------------- |
| ada\_lovelace    | 152                  |
| ken\_thompson    | 138                  |
| barbara\_liskov  | 120                  |
{% endtab %}
{% endtabs %}
{% endhint %}

## String: toupper()

Converts a string to uppercase. This function is useful for normalizing text data for case-insensitive comparisons and analysis.

**Syntax**

```shell
toupper(<string>)
```

**Parameters**

* `string`: A string value to be converted to uppercase

**Return Value**

Returns the uppercase version of the input string.

{% hint style="info" %}
Normalize command lines to uppercase for consistent analysis:

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and process.command_line != null
| aggregate count_by_cmd = count() by process.command_line
| aggregate sum(count_by_cmd) by normalized_cmd = toupper(process.command_line)
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| normalized\_cmd                 | sum\_count\_by\_cmd |
| ------------------------------- | ------------------- |
| C:\WINDOWS\SYSTEM32\CMD.EXE     | 204                 |
| POWERSHELL.EXE -EXECUTIONPOLICY | 188                 |
{% endtab %}
{% endtabs %}
{% endhint %}

## String: extract()

Extracts a match for a regular expression from a string. Optionally targets a specific capture group. This function is useful for parsing structured data from free-text fields such as URLs, log messages, or command lines.

**Syntax**

```shell
extract(<regex>, <capture_group>, <source>)
```

**Parameters**

* `regex`: A regular expression pattern to match against the source string (required). Use the `@` prefix for raw string literals to avoid double-escaping backslashes (e.g., `@'https?://([^/]+)'`).
* `capture_group`: The capture group index to extract (required). `0` returns the entire match; `1` returns the first parenthesized group; `2+` for subsequent groups.
* `source`: The string to search (required)

**Return Value**

Returns the matched substring for the specified capture group. Returns `null` if the regex finds no match.

{% hint style="info" %}
\*\* Extract the domain from a URL\*\*

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and url.original != null
| select timestamp, domain = extract(@'https?://([^/]+)', 1, url.original)
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| timestamp                | domain              |
| ------------------------ | ------------------- |
| 2026-03-26T15:35:14.738Z | clients2.google.com |
| 2026-03-26T15:35:03.740Z | www.deloitte.com    |
| 2026-03-26T15:35:04.539Z | www.squarespace.com |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Extract user identifiers from log messages**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and message != null
| select timestamp, user_id = extract(@'user_(\d+)', 1, message)
| where user_id != null
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| timestamp                | user\_id |
| ------------------------ | -------- |
| 2026-03-26T15:35:14.738Z | 1042     |
| 2026-03-26T15:35:03.740Z | 2891     |
| 2026-03-26T15:35:04.539Z | 305      |
{% endtab %}
{% endtabs %}
{% endhint %}

## String: replace\_regex()

**Description**

Replaces all matches of a regular expression in a string with a specified replacement pattern. This function is useful for sanitizing, normalizing, or transforming string data in security investigations.

**Syntax**

```shell
replace_regex(<source>, <lookup_regex>, <rewrite_pattern>)
```

**Parameters**

* `source`: The source string to search and replace within (required)
* `lookup_regex`: The regular expression to search for (required). Can contain capture groups in parentheses. Use the `@` prefix for raw string literals to avoid double-escaping backslashes.
* `rewrite_pattern`: The replacement pattern (required). Use `$0` for the whole match, `$1` for the first capture group, `$2` for the second, etc.

**Return Value**

Returns the modified string with all non-overlapping matches replaced. If no matches are found, the original string is returned unchanged.

{% hint style="info" %}
**Strip the protocol from URLs**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and url.original != null
| select timestamp, cleaned_url = replace_regex(url.original, @'https?://', '')
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| timestamp                | cleaned\_url                    |
| ------------------------ | ------------------------------- |
| 2026-03-26T15:35:14.738Z | clients2.google.com/generate204 |
| 2026-03-26T15:35:03.740Z | www.deloitte.com/services       |
| 2026-03-26T15:35:04.539Z | www.squarespace.com/login       |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Sanitize email addresses in logs**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and user.email != null
| select timestamp, sanitized_email = replace_regex(user.email, @'(\w+)@.*', '$1@example.com')
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| timestamp                | sanitized\_email  |
| ------------------------ | ----------------- |
| 2026-03-26T15:35:14.738Z | ada@example.com   |
| 2026-03-26T15:35:03.740Z | ken@example.com   |
| 2026-03-26T15:35:04.539Z | grace@example.com |
{% endtab %}
{% endtabs %}
{% endhint %}

## String: split()

**Description**

Splits a string on a delimiter and returns the resulting items as an array. Pass an index to keep only one item, for example to extract the value that follows a known command-line flag.

**Syntax**

```shell
split(<source>, <delimiter>[, <requested_index>])
```

**Parameters**

* `source`: The string to split (required)
* `delimiter`: The string that separates the items in `source` (required)
* `requested_index`: The zero-based index of the single item to return (optional)

**Return Value**

Returns an array of strings, even when `requested_index` is set. Without `requested_index`, the array holds every item. With `requested_index`, the array holds one item, or is empty (`[]`) when the index is out of range or the delimiter is absent from `source`.

{% hint style="info" %}
**Read a single item with `[0]`**

Because the function always returns an array, append `[0]` to get the item as a string: `split(process.command_line, "-EncodedCommand ", 1)[0]`. On an empty array, `[0]` returns `null`.
{% endhint %}

{% hint style="info" %}
**Split a command line into tokens**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| where process.command_line != null
| extend tokens = split(process.command_line, " ")
| select process.command_line, tokens
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| process.command\_line                               | tokens                                                              |
| --------------------------------------------------- | ------------------------------------------------------------------- |
| `pwsh.exe -NoLogo -NoExit -EncodedCommand SGVsbG8=` | `["pwsh.exe", "-NoLogo", "-NoExit", "-EncodedCommand", "SGVsbG8="]` |
| `cmd.exe /c whoami`                                 | `["cmd.exe", "/c", "whoami"]`                                       |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Extract the value that follows a flag**

Splitting on the flag itself, including its trailing space, puts the value at index `1`.

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| where process.command_line contains "-EncodedCommand "
| extend encoded_command = split(process.command_line, "-EncodedCommand ", 1)[0]
| select process.command_line, encoded_command
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| process.command\_line                               | encoded\_command |
| --------------------------------------------------- | ---------------- |
| `pwsh.exe -NoLogo -NoExit -EncodedCommand SGVsbG8=` | `SGVsbG8=`       |
{% endtab %}
{% endtabs %}
{% endhint %}

## String: base64\_encode()

**Description**

Encodes a string as Base64. The string is first converted to its UTF-8 bytes.

**Syntax**

```shell
base64_encode(<value>)
```

**Parameters**

* `value`: The string to encode (required)

**Return Value**

Returns the Base64-encoded string. Returns `null` when `value` is `null`.

{% hint style="info" %}
**Encode a string**

{% tabs %}
{% tab title="Query" %}
```shell
events
| limit 1
| extend encoded = base64_encode("Hello from SOL")
| select encoded
```
{% endtab %}

{% tab title="Results" %}
| encoded                |
| ---------------------- |
| `SGVsbG8gZnJvbSBTT0w=` |
{% endtab %}
{% endtabs %}
{% endhint %}

## String: base64\_decode()

**Description**

Decodes a Base64 string and interprets the resulting bytes with a character encoding. UTF-8 is the default. Use `utf-16le` to decode PowerShell `-EncodedCommand` payloads.

**Syntax**

```shell
base64_decode(<base64_value>[, <encoding>])
```

**Parameters**

* `base64_value`: The Base64-encoded string to decode (required)
* `encoding`: The character encoding of the decoded bytes, such as `utf-8`, `utf-16le` or `latin-1` (optional, defaults to `utf-8`)

**Return Value**

Returns the decoded string. The table below lists the other outcomes.

| Condition                                      | Result      |
| ---------------------------------------------- | ----------- |
| `base64_value` is `null`                       | `null`      |
| `base64_value` is not valid Base64             | `null`      |
| The decoded bytes are not valid for `encoding` | `null`      |
| `encoding` is not a recognized encoding name   | Query error |

{% hint style="info" %}
**Decode a UTF-8 Base64 string**

{% tabs %}
{% tab title="Query" %}
```shell
events
| limit 1
| extend decoded = base64_decode("SGVsbG8gZnJvbSBTT0w=")
| select decoded
```
{% endtab %}

{% tab title="Results" %}
| decoded          |
| ---------------- |
| `Hello from SOL` |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Decode a PowerShell encoded command**

PowerShell encodes `-EncodedCommand` payloads as UTF-16LE. Extract the payload with `split()`, then decode it with the `utf-16le` encoding.

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| where process.command_line contains "-EncodedCommand "
| extend encoded_command = split(process.command_line, "-EncodedCommand ", 1)[0]
| extend decoded_command = base64_decode(encoded_command, "utf-16le")
| select process.command_line, decoded_command
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| process.command\_line                                                                                                                       | decoded\_command                       |
| ------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------- |
| `pwsh.exe -NoLogo -NoExit -EncodedCommand VwByAGkAdABlAC0ATwB1AHQAcAB1AHQAIAAnAEgAZQBsAGwAbwAgAGYAcgBvAG0AIABQAG8AdwBlAHIAUwBoAGUAbABsACcA` | `Write-Output 'Hello from PowerShell'` |
{% endtab %}
{% endtabs %}
{% endhint %}

## Network: cidr\_match()

**Description**

Returns `true` when an IPv4 address belongs to an IPv4 CIDR range. Use it to filter events by network range, or to match events against a list of ranges held in a variable or a SOL dataset.

**Syntax**

```shell
cidr_match(<ip>, <cidr_or_cidrs>)
```

**Parameters**

* `ip`: The IPv4 address to test, as a string (required)
* `cidr_or_cidrs`: An IPv4 CIDR string, or an array of IPv4 CIDR strings. The array can be a literal or derived from a table with `select` (required)

**Return Value**

Returns `true` if `ip` belongs to at least one valid CIDR in `cidr_or_cidrs`, otherwise `false`. The function supports IPv4 only. The following inputs never match: invalid IP addresses, invalid CIDRs, `null` values and array elements that are not strings.

{% hint style="info" %}
**Host bits are normalized**

A CIDR whose host bits are set is accepted and normalized to its network address. For example, `10.1.2.3/24` is treated as `10.1.2.0/24`.
{% endhint %}

{% hint style="success" %}
**Push-down**

A `where cidr_match(...)` filter is pushed down to the `events` datasource. Apply it before a `lookup` or `join` so that only matching events reach the in-memory step. See [Enrich events using a CIDR dataset](sol_datasets.md#enrich-events-using-a-cidr-dataset).
{% endhint %}

{% hint style="info" %}
**Filter events by an IPv4 CIDR range**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| where cidr_match(source.ip, "80.94.95.0/24")
| select timestamp, source.ip, destination.ip
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| timestamp                | source.ip    | destination.ip |
| ------------------------ | ------------ | -------------- |
| 2026-03-26T15:35:14.738Z | 80.94.95.12  | 192.168.2.10   |
| 2026-03-26T15:35:03.740Z | 80.94.95.201 | 192.168.2.22   |
| 2026-03-26T15:35:04.539Z | 80.94.95.12  | 192.168.2.10   |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Match against several ranges**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| where cidr_match(source.ip, ["80.94.95.0/24", "198.51.100.0/24"])
| select timestamp, source.ip
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| timestamp                | source.ip     |
| ------------------------ | ------------- |
| 2026-03-26T15:35:14.738Z | 80.94.95.12   |
| 2026-03-26T15:35:03.740Z | 198.51.100.47 |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Match against the ranges of a SOL dataset**

The `known_scanner_ranges` dataset holds a `cidr` column. The `let` statement turns that column into an array.

{% tabs %}
{% tab title="Query" %}
```shell
let cidrs = known_scanner_ranges | select cidr;

events
| where timestamp > ago(24h)
| where cidr_match(source.ip, cidrs)
| select timestamp, source.ip
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| timestamp                | source.ip     |
| ------------------------ | ------------- |
| 2026-03-26T15:35:14.738Z | 80.94.95.12   |
| 2026-03-26T15:35:03.740Z | 198.51.100.47 |
{% endtab %}
{% endtabs %}
{% endhint %}

## Math: round()

**Description**

Rounds a number to a specified precision (number of decimal places). This function is useful for formatting numerical results and creating cleaner reports with rounded values.

**Syntax**

```shell
round(<number> [, <precision>])
```

**Parameters**

* `number`: The number to round (required)
* `precision`: Number of decimal places to round to (optional, defaults to 0)

**Return Value**

Returns the rounded number to the specified precision.

{% hint style="info" %}
**Round time\_to\_detect values to 2 decimal places for cleaner reporting**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(7d)
| select ttd_minutes = round(time_to_detect / 60.0, 2)
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| ttd\_minutes |
| ------------ |
| 17.25        |
| 0.13         |
| 31.73        |
{% endtab %}
{% endtabs %}
{% endhint %}

## Type conversion: toint()

**Description**

Converts a value to a signed 32-bit integer representation. This function is useful for converting string fields to numeric values for comparisons, calculations, or filtering.

**Syntax**

```shell
toint(<value>)
```

**Parameters**

* `value`: The value to convert to an integer (required). Can be a string, float, or other scalar type.

**Return Value**

Returns the integer representation of the value. Returns `null` if the conversion fails (e.g., non-numeric string).

If the input is a decimal number, the value is truncated to the integer portion (e.g., `toint(2.9)` returns `2`).

**Example 1**

{% hint style="info" %}
**Convert a string field to integer for numeric comparison**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| select port_number = toint(destination.port)
| where port_number > 1024
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| port\_number |
| ------------ |
| 443          |
| 8080         |
| 3389         |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Convert and aggregate by numeric field**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| extend severity_int = toint(event.severity)
| aggregate count() by severity_int
| order by severity_int desc
```
{% endtab %}

{% tab title="Results" %}
| severity\_int | count |
| ------------- | ----- |
| 10            | 204   |
| 20            | 188   |
| 30            | 42    |
{% endtab %}
{% endtabs %}
{% endhint %}

## Type conversion: tostring()

**Description**

Converts a value to its string representation. This function is useful when you need to concatenate non-string values (numbers, datetimes, booleans) with string literals or when building human-readable labels from numeric or structured data.

**Syntax**

```shell
tostring(<value>)
```

**Parameters**

* `value`: The value to convert to a string (required). Can be a number, datetime, boolean or other scalar type.

**Return Value**

Returns the string representation of the value. Returns an empty string if the value is `null`.

{% hint style="info" %}
**Build a human-readable label by concatenating a count with a string literal**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp between (?time.start .. ?time.end)
| aggregate count() by sekoiaio.intake.dialect
| select tostring(count) + " Number of dialect"
| limit 10
```
{% endtab %}

{% tab title="Results" %}
| result                 |
| ---------------------- |
| 1523 Number of dialect |
| 842 Number of dialect  |
| 317 Number of dialect  |
{% endtab %}
{% endtabs %}
{% endhint %}

## Dynamic: parse\_json()

**Description**

Parses a string as a JSON value and returns the parsed object. This function is useful for working with fields that contain JSON-encoded data (for example, nested structures flattened into a single string by an intake). You can filter, project or extend by any nested property using dot notation (e.g., `parsed.sourceIPAddress`).

**Syntax**

```shell
parse_json(<string>)
```

**Parameters**

* `string`: A string containing a valid JSON value: object, array, or scalar (required).

**Return Value**

Returns the JSON value represented by the input string. Individual properties can then be accessed using dot notation. Returns `null` if the input is `null` or is not valid JSON.

{% hint style="info" %}
**Filter AWS CloudTrail events by a nested property inside a JSON-encoded field**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp between (?time.start .. ?time.end)
| select parsed = parse_json(aws.cloudtrail.flattened.request_parameters)
| where parsed.sourceIPAddress == '10.0.166.149'
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| parsed                                                                     |
| -------------------------------------------------------------------------- |
| {"sourceIPAddress": "10.0.166.149", "userAgent": "aws-cli/2.15.0", ...}    |
| {"sourceIPAddress": "10.0.166.149", "userAgent": "Boto3/1.34.0", ...}      |
| {"sourceIPAddress": "10.0.166.149", "userAgent": "console.amazonaws", ...} |
{% endtab %}
{% endtabs %}
{% endhint %}

## Conditional: iff()

**Description**

Returns a value based on a conditional expression. Evaluates a boolean condition and returns one value if the condition is true, another value if the condition is false. This function is useful for data categorization and conditional transformations.

**Syntax**

```shell
 iff(<condition>, <then_value>, <else_value>)
```

**Parameters**

* `condition`: A boolean expression to evaluate (required)
* `then_value`: Value returned if condition is true (required)
* `else_value`: Value returned if condition is false (required)

**Return Value**

Returns the `then_value` when condition is true, otherwise returns `else_value`.

{% hint style="info" %}
**Categorize alerts based on urgency and time to detect**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(7d)
| aggregate count() by severity_category = iff(urgency >= 80, "Critical",
    iff(urgency >= 50, "High", "Medium"))
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| severity\_category | count |
| ------------------ | ----- |
| Critical           | 82    |
| High               | 52    |
| Medium             | 14    |
{% endtab %}
{% endtabs %}
{% endhint %}

## Null handling: coalesce()

**Description**

Returns the first non-null value from a list of expressions. This function is useful for providing fallback values when dealing with potentially null data, ensuring queries can handle missing or incomplete information gracefully.

**Syntax**

```shell
coalesce(<arg1>, <arg2>, [<arg3>, ...])
```

**Parameters**

* `arg1, arg2, ...`: A list of expressions of the same type to evaluate (at least 2 arguments required)

**Return Value**

Returns the first non-null value from the argument list, or null if all arguments are null.

{% hint style="info" %}
**Provide fallback values for user identification when some fields might be null**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h)
| aggregate count() by user_identifier = coalesce(user.name, user.email, "Unknown")
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| user\_identifier | count |
| ---------------- | ----- |
| ada\_lovelace    | 152   |
| ken@example.com  | 42    |
| Unknown          | 18    |
{% endtab %}
{% endtabs %}
{% endhint %}

## Datetime: format\_datetime()

**Description**

Formats datetime values using Python strftime format specifiers, enabling flexible datetime representation in SOL queries. Supports both datetime objects and ISO format datetime strings.

**Syntax**

```shell
format_datetime(<datetime>, <format>)
```

**Parameters**

* `datetime`: Datetime object (from functions like `now()`) or ISO format string to format (required)
* `format`: String specifying the output format using Python strftime specifiers (required)

**Return Value**

Returns a formatted string representation of the datetime.

**Common Format Specifiers**

| Specifier | Description          | Example  |
| --------- | -------------------- | -------- |
| `%Y`      | 4-digit year         | 2025     |
| `%m`      | Month (01-12)        | 12       |
| `%d`      | Day of month (01-31) | 25       |
| `%H`      | Hour (00-23)         | 14       |
| `%M`      | Minutes (00-59)      | 30       |
| `%S`      | Seconds (00-59)      | 45       |
| `%B`      | Full month name      | December |
| `%b`      | Abbreviated month    | Dec      |
| `%A`      | Full weekday name    | Monday   |

{% hint style="info" %}
**Format timestamps for cleaner reporting**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(24h)
| extend date_only = format_datetime(created_at, '%Y-%m-%d')
| extend readable_time = format_datetime(created_at, '%B %d, %Y at %H:%M')
| extend eu_format = format_datetime(created_at, '%d-%m-%Y')
| aggregate count() by date_only, readable_time, eu_format, detection_type
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| date\_only | readable\_time          | eu\_format | detection\_type | count |
| ---------- | ----------------------- | ---------- | --------------- | ----- |
| 2026-03-26 | March 26, 2026 at 15:35 | 26-03-2026 | CTI             | 14    |
| 2026-03-26 | March 26, 2026 at 16:02 | 26-03-2026 | Sigma           | 8     |
{% endtab %}
{% endtabs %}
{% endhint %}

## Aggregation: countif()

**Description**

Counts the number of rows for which a predicate evaluates to `true`. This function is used within the `aggregate` operator and is useful for computing conditional counts in a single query, such as counting successes and failures side by side.

**Syntax**

```shell
countif(<predicate>)
```

**Parameters**

* `predicate`: A boolean expression to evaluate for each row (required). Rows where this evaluates to `true` are counted; rows where it evaluates to `false` or `null` are not counted.

**Return Value**

Returns the count of rows for which the predicate is `true`. Returns `0` if no rows match.

{% hint style="info" %}
**Count successful and failed login attempts per source IP**

{% tabs %}
{% tab title="Query" %}
```shell
events
| where timestamp > ago(24h) and event.category == 'authentication'
| aggregate success_count = countif(event.code == '4624'), failed_count = countif(event.code == '4625') by source.ip
| order by failed_count desc
| limit 100
```
{% endtab %}

{% tab title="Results" %}
| source.ip  | success\_count | failed\_count |
| ---------- | -------------- | ------------- |
| 1.0.0.95   | 142            | 33            |
| 1.5.178.82 | 136            | 24            |
{% endtab %}
{% endtabs %}
{% endhint %}

{% hint style="info" %}
**Count high-urgency vs. low-urgency alerts per detection type**

{% tabs %}
{% tab title="Query" %}
```shell
alerts
| where created_at > ago(7d)
| aggregate high = countif(urgency >= 80), low = countif(urgency < 80) by detection_type
```
{% endtab %}

{% tab title="Results" %}
| detection\_type   | high | low |
| ----------------- | ---- | --- |
| Sigma             | 52   | 186 |
| Sigma Correlation | 8    | 6   |
| CTI               | 2    | 3   |
{% endtab %}
{% endtabs %}
{% endhint %}

## Related articles

### Getting Started & Overview

* [SOL Overview](sol_overview.md): Sekoia Operating Language overview.
* [SOL Getting Started](sol_getting_started.md): This tutorial walks you through writing your first SOL queries. By the end, you'll be able to search events, filter results, and save queries for reuse.
* [SOL Best Practices](sol_best_practices.md): Best practices to use SOL effectively.

### User Guides

* [Create and Manage Queries](../query_builder/create_manage_queries.md): Create and manage queries using SOL.
* [SOL How-to Guides](sol_how_to_guides.md): Learn how to use the main functions of SOL to reach your goals (aggregate data, join tables, use external data, build a query library...).
* [SOL Query Examples](sol_query_examples.md): Get inspiration from our examples.
* [SOL Datasets](sol_datasets.md): Discover the CSV import feature that enables SOC analysts to enrich security investigations by importing external data sources directly into the SOL query environment.

### Technical Reference

* [SOL Data Sources Reference](sol_ref_datasources.md): Technical references to access security data within the Sekoia platform thanks to SOL.
* [SOL Operators Reference](sol_ref_operators.md): Reference article regarding operators used in the SOL language.
