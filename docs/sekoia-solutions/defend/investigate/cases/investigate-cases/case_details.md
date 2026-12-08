# Investigate case details

The case details page brings together all information related to a single investigation. This reference describes every section, tab, and field available on that page.

## Header

The header is visible at the top of the case details page at all times. It displays the following information:

| Element           | Description                                                           |
| ----------------- | --------------------------------------------------------------------- |
| Case name         | The title given to the case at creation.                              |
| Creator           | The analyst who opened the case.                                      |
| Last edition date | The date and time of the most recent change.                          |
| Case ID           | A unique identifier. Click it to copy the value to your clipboard.    |
| Priority          | The current priority level (for example, High, Medium, Low).          |
| Status            | The current lifecycle stage (for example, Open, In progress, Closed). |

### Navigate between cases

When you open a case from the [cases listing page](../create-and-manage-cases/manage_cases.md), previous and next buttons appear at the top right of the case details page. Use them to move to the previous or next case of that list without going back to the listing.

The buttons follow the list you came from, with its active filters and its sort order:

* The next button opens the case that follows the current one in the list. It is greyed out on the last case.
* The previous button opens the case that comes before the current one. It is greyed out on the first case.

{% hint style="info" %}
The previous and next buttons only appear when you open the case from the cases listing page. They don't appear when you open the case page directly from its URL, in a new browser tab or after you refresh the page.
{% endhint %}

## Tabs

The case details page is organized into five tabs: **Details**, **Alerts**, **Tasks**, **Events**, and **Graph investigation**.

### Details tab

The **Details** tab contains the following:

* Authors, community, and creation and edition dates.
* A Markdown-enabled description field.
* A timeline of analyst comments.

{% hint style="info" %}
A case can contain a maximum of 500 comments. Once the limit is reached, no new comment can be added to the case. To make room for new comments, delete existing ones. A comment can only be deleted by its author.
{% endhint %}

### Alerts tab

The **Alerts** tab lists all alerts attached to the case. From this tab you can:

* Click **Add alerts** to attach additional alerts.
* Open any listed alert to view its full details.

### Tasks tab

The **Tasks** tab lets you create and manage tasks and subtasks associated with the case. You can assign tasks to analysts and track their completion status.

### Events tab

The **Events** tab lists all events associated with the case, using the same display as the [Events page](../../events.md).

You can also use the **All dialects** dropdown to filter the case events by one or more technologies. For details, see [Filter by dialect](../../events.md#filter-by-dialect).

![Events tab inside a case](../../../../.gitbook/assets/case-events-tab.png)

Events appear in this tab when they:

* Raised an alert that was added to the case.
* Were [directly added to the case](../../events.md#adding-events-to-cases).

When you interact with individual values in the event list, the following options are available:

| Action                        | Description                                                       |
| ----------------------------- | ----------------------------------------------------------------- |
| Filter for                    | Restricts the view to events matching that value within the case. |
| Filter out                    | Excludes events matching that value within the case.              |
| Search events with this value | Runs a broader search across the case timeframe.                  |

To work with multiple values simultaneously, click **Toggle value selection** at the top of the event list. You can then select multiple values and use them to:

* Create a Sigma rule.
* Search events with these values.

### Search events by value

This feature searches all events that occurred within the case's timeframe (plus or minus one hour). The search query is built automatically from the values you select.

To search events by value:

1. Navigate to the **Events** tab of the case.
2. Click **Toggle value selection** at the top of the event list.
3. Select the values you want to search for.
4. Click **Perform a search**.

A side panel opens with the search results so you can investigate without leaving the case page.

![Search events in side panel](../../../../.gitbook/assets/case-side-panel.png)

### Graph investigation tab

The **Graph investigation** tab provides an interactive visualization of the case's alerts and events. For full documentation on how to use and configure the graph, see [Graph investigation](graph_investigation.md).

## Related articles

* [Cases](../): Overview of what cases are and how they are structured.
* [Create a case](../create-and-manage-cases/create_a_case.md): Step-by-step instructions to open a new case and attach alerts to it.
* [Manage cases](../create-and-manage-cases/manage_cases.md): How to filter, sort, bulk-edit, and edit cases.
* [Graph investigation](graph_investigation.md): How to use the interactive graph to correlate observables and threat intelligence.
* [Custom fields](../../custom_fields/): How to add and manage structured metadata fields on a case.
* [Events](../../events.md): How to explore events and run contextual searches.
