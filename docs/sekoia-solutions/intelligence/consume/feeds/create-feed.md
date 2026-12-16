# Create feeds

A feed generates a filtered, scoped view of threat intelligence based on criteria such as TLP levels, sources, or object types. Follow this procedure to configure and activate a new feed.

**Prerequisites**

You must have the necessary permissions within your community to manage CTI configurations.

**Procedure**

1. Navigate to the **Feeds** page from the main menu.
2. At the top right of the page, click **+ Feed**.
3.  In the **Define your feed** section, select the **Object type** filters to include specific STIX objects.

    <div data-gb-custom-block data-tag="hint" data-style="info" class="hint hint-info"><p><strong>Relationship handling</strong></p><p>The feed includes only the selected object types. Relationships between objects are excluded. If you leave this field empty, all object types are included.</p></div>
4. Select the **Intelligence sources** to scope the data.
5. Select the allowed **TLP levels**: White, Green, Amber, or Red.
6. Select whether to exclude indicators that are expired or revoked.
7. Click **Next**.
8. In the **Configure dissemination settings** section, select the sorting order.
   * Select **Newest to oldest** for single-batch retrieval.
   * Select **Oldest to newest** for paginated retrieval.
9. Select the output **Format** and configure its specific parameters.
10. Click **Save**.

The feed is now active and appears in the feed listing, ready for internal use or external dissemination.

## Related articles

* [Feeds](./): Understand what feeds are, how they work, available formats, and the default feed.
* [Manage feeds](manage-feeds.md): Consume, edit, duplicate, or delete an existing feed.
* [Create a detection rule from a feed](create-detection-rule-from-feed.md): Link a feed to a CTI detection rule to automatically match IOCs against your telemetry. Requires a Defend subscription.
