Follow these steps to check that the events flow from the Microsoft product to Sekoia.io:

1. **The Microsoft product sends events to the Event Hub**: in the Azure portal, open your **Event Hub** and look at the **Incoming Messages** metric in the **Overview** tab. It must be greater than zero. Otherwise, review the streaming configuration of the Microsoft product. The first events can take several minutes to arrive.
2. **The Event Hub is read (indicative check)**: on the same page, the **Outgoing Messages** metric should increase after the **Incoming Messages** metric. This metric counts the events read by all the consumers of the Event Hub, not only Sekoia.io, and can be displayed with a delay: use it as an indication only. Steps 3 and 4 confirm that Sekoia.io collects the events. If **Outgoing Messages** stays at zero, check the Event Hub name, the connection string and the consumer group set in the intake configuration.
3. **Checkpoints are written**: in your **Storage Account**, open the **Blob Container** of the intake. It must contain a folder tree named after your Event Hub Namespace, Event Hub and Consumer Group, ending with a `checkpoint` folder. A checkpoint blob appears for a partition once events from that partition have been processed: a partition that has not received any event yet can have no checkpoint. If no checkpoint appears although events reached the Event Hub, check the storage connection string and the container name set in the intake configuration.
4. **Events reach Sekoia.io**: on the [Events page](https://app.sekoia.io/operations/events), filter on your intake and check that recent events are displayed and parsed.

{% hint style="info" %}
A new intake that uses a new consumer group only collects the events received by the Event Hub after its creation. Generate some activity (a sign-in for instance) if no event shows up.
{% endhint %}
