---
uuid: 41e3ca4e-a714-41aa-ad69-684a0b3835fc
name: Sekoia.io activity logs
type: intake
---

## Overview
- **Vendor**: Sekoia
- **Detection based on**: Audit
- **Supported application or feature**:
Sekoia.io activity logs collect operations done, on Sekoia.io, by the members of the community. It helps to monitor activities and detect malicious behavior. The activity logs collect various operations such as:

    - listing observables
    - creating a new rule
    - updating the status of an alert
    - inviting a new member in the community

## Configure

Sekoia creates the `Sekoia.io activity logs` intake automatically when your community receives a new Defend subscription, unless the community already has this intake. Every type of subscription counts, trials included, and so does a subscription that a parent community assigns to a community it manages. If the community has no `Sekoia platform` entity, Sekoia creates it with the intake. Activities then appear in your events automatically, about two minutes after they happen.

To check that your community has the intake, open the **Intakes** page and search for `Sekoia.io activity logs`.

{% hint style="info" %}
**Ingested volume**

Activity logs events count toward the ingested volume of your community. For most communities, this volume is low. See [Log volume and fair use](https://docs.sekoia.com/getting-started/subscription/log-volume-and-fair-use).
{% endhint %}

### Communities without the intake

Sekoia does not create the intake in the following cases:

- The community received its Defend subscription before 9 December 2026 and none since. A change to an existing subscription does not create the intake.
- The subscription is a Self-Hosted trial.
- The `Sekoia.io activity logs` intake or the `Sekoia platform` entity of the community was deleted. See [Stop collecting activity logs](#stop-collecting-activity-logs).

To collect activity logs in such a community without waiting, create the intake as described in [Manage intakes](https://docs.sekoia.com/defend/collect/intakes/manage-intakes#create-an-intake). Once the intake is created, activities appear in your events after about two minutes.

### Stop collecting activity logs

{% hint style="warning" %}
**Activity logs stay off after a deletion**

Once the intake or the `Sekoia platform` entity is deleted, Sekoia never creates the intake again in this community, even when the community receives a new Defend subscription.
{% endhint %}

To stop collecting activity logs in a community, delete the `Sekoia.io activity logs` intake, as described in [Manage intakes](https://docs.sekoia.com/defend/collect/intakes/manage-intakes#delete-an-intake).

You can also delete the `Sekoia platform` entity from its details page, as described in [Entities](https://docs.sekoia.com/defend/collect/entities#entity-details). The intake it holds is deleted with it.

To collect activity logs again, create the intake by hand.

{% include "../../.gitbook/includes/intakes/41e3ca4e-a714-41aa-ad69-684a0b3835fc_sample.md" %}

{% include "../../.gitbook/includes/integration-detection_section.md" %}

{% include "../../.gitbook/includes/detection/suggested_rules_41e3ca4e-a714-41aa-ad69-684a0b3835fc.md" %}
{% include "../../.gitbook/includes/intakes/41e3ca4e-a714-41aa-ad69-684a0b3835fc.md" %}
