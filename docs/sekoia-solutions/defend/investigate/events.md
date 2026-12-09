# Events page

The events page provides a centralized view of your events and enables in depth investigation in the latest logs sent to Sekoia.io. With its query-based search bar, the possibility to easily add and remove filters and its new aggregation tool, this page lets you sort, filter, analyze and visualize logs in an efficient manner.

In this documentation, we will dive into the different parts that constitute the Events page:

* The [Search bar](events.md#search-bar) and its filtering and sharing options
* The [list of events](events.md#log-listing) and the detailed view of your parsed events
* The mechanism behind [events enrichment](events.md#events-enrichment) or how events are contextualized in Sekoia.io
* The [aggregation](events.md#aggregation) feature and how to create an [anomaly detection rule](events.md#create-anomaly-detection-rule-from-the-aggregation-view) from your query

{% hint style="info" %}
To send your logs to Sekoia.io, please refer to this [section](https://docs.sekoia.com/integration/ingestion_methods/).
{% endhint %}

## Search bar

You can search among the list of events by using the dedicated query language. A complete documentation on how to use this language is available [here](events-query-language.md).

Fields you can use to narrow down your events search are listed [here](https://docs.sekoia.com/xdr/features/investigate/querying_events/).

![search-bar-events](../../.gitbook/assets/events-search.png)

### Filters

It is possible to further restrict the scope of your events search by using filters. Filters are combined together and with the search query with a logical AND.

{% hint style="info" %}
There is one exception: multiple equality (`=`) filters on the **dialect** field (`sekoiaio.intake.dialect`) are combined with a logical `OR`. This lets you show events from technology A or technology B in the same search. The dialect filters are combined with the rest of your filters and query using `AND`.
{% endhint %}

You can easily add filters by using the icon buttons provided when hovering over a value inside a `Smart Description` or an event's `Details`:

* Use the `Filter for value` button to only see events with this value
* Use the `Filter out value` button to only see events that DO NOT have this value

You can also add filters manually by clicking on the "Add Filter" icon below the `Search Bar`. The following filter operators are available when creating filters manually:

| Operator      | Description                                                                                  |
| ------------- | -------------------------------------------------------------------------------------------- |
| `=`           | The field must exactly match the value.                                                      |
| `exists`      | The field must exist.                                                                        |
| `starts with` | The field must start with the value. _Only for text fields_                                  |
| `ends with`   | The field must end with the value. _Only for text fields_                                    |
| `contains`    | The field must contain the value. _Only for text fields_                                     |
| `>`           | The field must be greater than the specified number. _Only for numerical fields_             |
| `>=`          | The field must be greater than or equal to the specified number. _Only for numerical fields_ |
| `<`           | The field must be less than the specified number. _Only for numerical fields_                |
| `<=`          | The field must be less than or equal to the specified number. _Only for numerical fields_    |

![event-filter](../../.gitbook/assets/events-filters.png)

Each filter is added as a badge below the `Search Bar`. A filter can be removed by clicking on the `X` at the end of the badge. You can also click on a filter to access a menu that will allow you to:

* Edit the filter
* Invert the filter (filtering out instead of filtering for, or vice versa)
* Temporarily disable or re-enable a filter

To clear current filters, you can use the `Clear all` button at the end of the filters.

### Filter by dialect

Use the **All dialects** dropdown above the event list to filter events by the technologies, or dialects, available in the selected community. You do not need to know an intake key, intake UUID, or the events query language.

![All dialects filter](../../.gitbook/assets/dialect_filter.png)

The dropdown includes a search field to help you find a dialect. Select one or more dialects:

* Each selection adds a filter badge below the search bar.
* When you select multiple dialects, the search returns events matching any of them. The equality filters on the dialect field are combined with a logical `OR`.
* Selecting a dialect includes events from all intakes associated with that dialect.

The filter badges created from the dropdown work like other filter badges. You can edit, invert, temporarily disable, re-enable, or remove them. To remove all filters, click **Clear all**.

{% hint style="info" %}
In a Managed Security Service Provider (MSSP) context, the dialect list follows the selected community scope. When you select several child communities, the dropdown displays a consolidated list for that scope.
{% endhint %}

### Save search query

It is possible to save a query by clicking the `Star icon` in the search bar. The selected period of time is not saved with it.

![save\_query](../../.gitbook/assets/event-save-query.png)

To access your saved queries:

1. Click on `Saved queries`(the star button in the top right of the page)
2. Select a period of time
3.  Click on `Search` to see your saved query events

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p>The saved queries are stored locally on the user's browser. Ensure that you do not have a task or setting that cleans your browser cookies, as this will result in the loss of your favorite queries.</p></div>

### Date

It is possible to select the period of time to be taken into consideration when using a filter. You can use:

* `Presets`: Recommended predefined dates
* `Date relatives`: Select earliest and latest moments
* `Date ranges`: Gap between two dates

Click on the `Apply` button to start your search based on these filters.

### Search history

Each events search performed is listed in the `Search History` for 30 days. You can use the search history to easily access past search results.

It is accessible by clicking on the following button (a panel will be displayed with the previous searches)

![event-history-button](../../.gitbook/assets/event-history-button.png)

When you are creating a new search, results are available instantly for 30 minutes by default.

![search-history](../../.gitbook/assets/events-search-history.png)

It is possible to configure the retention to reach up to one day (24 hours). After this retention period, you can still replay any events search available in the `Search History` by simply clicking on it. It will trigger a new search using exactly the same parameters (query, filters and date range).

By default, the `Search History` panel is only listing your events search. You can access all events search by clicking on `My Searches` at the top of the panel and selecting `All Searches`.

### Sharing a search

Search Results can be shared with your colleagues by sending them the unique search URL. All users that have access to your community can use this URL to access your search results.

To obtain the search URL, you can:

* Click on the `Share / Link` icon inside the `Search History` panel
* Copy the active URL from the browser address bar

### Histogram

Events histogram appears under the search bar when a query has been made and matches events in the list.

![histogram](../../.gitbook/assets/event-histogram.png)

It gives a consolidated view of all matching events in a specific period of time and it highlights the number of events as well as events that are present in alerts.

You can select a date range by clicking on the histogram and dragging the cursor over events you are interested in. This will automatically create a new search and display filtered results. If you want to come back to the previous range, you can use the [search history](events.md#search-history)

## Log listing

![log-listing](../../.gitbook/assets/log-listing.png)

The columns by default are:

* `Timestamp`: Event date
* `Event.dialect`: Type of intake that sent the event. To filter on one or more technologies by name, use the [All dialects filter](events.md#filter-by-dialect).
* `Description`: Smart description with clickable links formatted by Sekoia.io to show the most important elements and make them easily accessible, such as IP address, type or entity

{% hint style="info" %}
At most 1 000 events can be displayed in the table. If this number is reached, the search has to be narrowed.
{% endhint %}

### Show and hide columns

It's possible to show or hide columns in your events table by clicking on the `Show fields & top values` button.

![show-hide-column](../../.gitbook/assets/show-hide-columns.png)

Once open, you can add fields that are listed under `available fields` by simply clicking on the "+" button next to them. This will automatically add the column to your table.

If you need to remove a column, there are two ways to do so:

* Hover on the column and a "-" will appear. Click on it and the column will be hidden
* Click on `Show fields & top values` and hover your mouse on the `Selected fields` that you want to hide. Click the "-" that appears and they'll be hidden

You can always find these fields in the `Available fields` section.

{% hint style="success" %}
You can also change the order of your columns by dragging them using the icon next to the column's name.
{% endhint %}

### Log lines

Each line of log can be unrolled to show:

![line-details](../../.gitbook/assets/log-details.png)

* `STIX`: Event as a STIX bundle that will be used by detection engines
* `Raw event`: Event as received by Sekoia.io
* `Detail`: Detailed information retrieved from the log after parsing with elements from the event related to the intake and the community.

This table explains the main actions that can be done for each of these fields:

| Action                        | Description                                     |
| ----------------------------- | ----------------------------------------------- |
| Filter for value              | Adds field in the query                         |
| Filter out value              | Removes field in the query                      |
| Toggle column in table        | Adds field as a column in the table             |
| Search events with this value | Opens right panel to search field in all events |
| Copy                          | Copy value of the field                         |

### Adding events to cases

When searching through your event logs, you will often find events valuable to your current investigation. You can add these events to a case to keep track of them and use them as potential pivots.

You can add several events to a case at once:

1. Select the events you want to add using the checkboxes on the left of each event line. A counter shows how many events are selected. You can also select every event on the current page by clicking the checkbox in the table header.
2. Click the `Add to case` button.
3. In the modal that opens, you can:
   * Select an existing case from the list
   * Search for an existing case by name
   * Create a new case

![add-events-to-case-modal](../../.gitbook/assets/add-events-to-case-modal.png)

{% hint style="info" %}
A maximum of 1 000 events can be added to a case in a single operation.
{% endhint %}

{% hint style="info" %}
Events selected from different communities cannot be added together. In that case, the `Add to case` button is disabled and a tooltip explains the reason.
{% endhint %}

### Export the results of a search

You can easily export the results of a search in `CSV` or `JSON` format and choose the fields you want to export. ![export-logs](../../.gitbook/assets/export-logs.png)

To do so:

1. Click on the button `Export events` on the upper right of the logs' table
2. Either export all fields or only a selection of fields

When you export all fields, even the fields that don't have a value will be exported in a table.

The export will be made to the default folder defined for downloads. Name of the file is optional, if not provided, the file will be named with the UUID of the job search.

{% hint style="info" %}
The `description` field will not be exported.
{% endhint %}

{% hint style="info" %}
At most 1 000 events can be exported if a filter or query is specified. Otherwise only 500 events will be exported. If this number is reached, the search has to be narrowed.
{% endhint %}

### Toggle value selection

You can toggle values in your logs by clicking on the button `Toggle value selection` in the upper right side of the logs table.

Go through your events and click on values of interest. All similar values will be selected and highlighted in the events list.

Once you’ve selected these values, you can either perform a search on these values OR create a [Sigma Rule](https://docs.sekoia.com/xdr/features/detect/sigma/) with a pattern based on selected values.

![toggle-value-selection](../../.gitbook/assets/toggle-value.png)

## Events enrichment

Event enrichment consists of adding contextualization data to the standardized event. The objective is to increase the reliability of detection and qualification.

Two sources are used by Sekoia.io XDR to systematically enrich each event: [Observables](https://docs.sekoia.com/cti/features/consume/observables/) and [Assets](https://docs.sekoia.com/xdr/features/collect/assets/).

The first source gathers all the technical artefacts, also called observables, collected by Sekoia.io analysts during their investigations. Consisting of tens of millions of objects, this database allows us to provide legitimate and/or malicious context to each event. For example, observables are used to geolocate public IP addresses and recognize all legitimate binaries according to Microsoft Windows.

The second source of enrichment relies on a configuration management database (i.e. assets) to provide organization-specific context. The user is invited to consolidate a list of key resources such as brands, users, applications, or hardware present in the organisation. These assets are used continuously to contextualize events with information from the associated resources. This contextualization greatly increases the effectiveness of qualification.

For example, this enrichment allows you to identify the nature of the legitimate actions expected on an office workstation associated with a specific team in your community.

You can enable or disable enrichment in logs by clicking on the `enable/disable enrichment` in the upper right of the logs table. Depending on your entities, assets and other data, you’ll be able to make sense of your events more efficiently.

To see the value of enriched values, click on the enriched field and you'll be provided with additional context.

{% hint style="info" %}
If the value exists in the Intelligence Center, tags associated with the value in question will be added as additional context.
{% endhint %}

## Aggregation

Aggregation is a new (beta) feature on Sekoia.io!

By using line charts, you can now visualize change in your logs over a continuous range. Visualizing change with a line chart allows the overall trend to be displayed at once, and multiple trends to be compared simultaneously. This new view on the events page can be useful to visualize events during a hunting phase or incident response.

The aggregation-based hunting feature is often the first step in the journey path taken by the user to [create an anomaly detection rule.](https://docs.sekoia.com/xdr/features/detect/anomaly/)

Users can now compute aggregations on the results of any search query in the events list. The aggregated values will be displayed over time, depending on the date range chosen.

To compute aggregations on a list of events, you’ll have to:

1. Search in your log list by following this [documentation](https://docs.sekoia.com/xdr/features/investigate/events/)
2. Open the new tab `Aggregation (Beta)` that is accessible on the upper left of the page
3. Select an aggregation method from the list
4. Select an aggregation field if needed
5. Click on the `Search` button on the upper right of the page

{% hint style="info" %}
Aggregation view feature does not support the field `alert_short_ids`.
{% endhint %}

### Aggregation methods

* `Average` (only for numerical data): aggregate average of field values per bucket
* `Cardinality` (only for string data): count cardinality of values per bucket
* `Count`: count events per bucket (for a specific filter or field set to a value)
* `Min` (only for numerical data): aggregate min of field values per bucket
* `Max` (only for numerical data): aggregate max of field values per bucket
* `Sum` (only for numerical data): aggregate sum of field values per bucket

### Aggregation graph

Depending on which methods and fields have been selected, a line graph is presented with the event values on the y-axis and the date as defined by the date range on the x-axis.

![aggregation-graph](../../.gitbook/assets/aggregation-graph.png)

For each aggregate the chart displays the first value, last value, minimum, and maximum sorted by timestamp and connects them by one line per variable.

You can hover on the line graph to see the actual value of each point as well as the exact date of the point.

### Create Anomaly Detection rule from the aggregation view

![create-rule](../../.gitbook/assets/create-rule.png)

You can create anomaly detection rules directly from this view.

If you select `count` as aggregation method, a `Create new rule` button shows up next to the fields and the Rule Creation panel opens up with detection patterns automatically set to Anomaly, and with your events’ query and the chosen aggregation method.

Learn more about Anomaly Detection rules in [this section](https://docs.sekoia.com/xdr/features/detect/anomaly/).

## Related articles

* [Querying events](querying-events.md): Learn about the fields available for event searches and queries.
* [Events query language](events-query-language.md): Learn how to write queries for event searches.
* [Case details](cases/investigate-cases/case-details.md): Review events associated with a case.
* [Alert details](alerts/alert-details.md): Review events that triggered an alert.
