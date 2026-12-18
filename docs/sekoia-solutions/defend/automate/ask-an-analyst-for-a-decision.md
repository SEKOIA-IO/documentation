# Ask an analyst for a decision

The **Ask for decision** operator pauses a playbook run until an analyst chooses between two options. The run then continues on the branch of the chosen option, or on the **Timeout** branch if nobody decides in time.

{% hint style="info" %}
**Early Access**

This feature is currently in Early Access and is only available for Beta testers.
{% endhint %}

## What the Ask for decision operator is for

Some response actions have consequences that call for human judgment, such as isolating a server, disabling an account, or blocking an IP address used by a business application. The **Ask for decision** operator keeps an analyst in charge of these decisions, while the playbook prepares the context and runs the action once it is approved.

Common use cases:

| Use case | Options |
| --- | --- |
| Isolate a host after an urgent alert | **Isolate** / **Don't isolate** |
| Disable a user account after a suspicious sign-in | **Disable** / **Keep enabled** |
| Close a case that a playbook qualified as a false positive | **Close** / **Keep open** |

## How a decision works

1. The run reaches the **Ask for decision** block. The run and the block take the **Pending decision** status, and the playbook shows the **Waiting for human** badge.
2. The decision appears in the **Decisions** tab of the **Playbooks** page, with its deadline.
3. An analyst opens the run and chooses an option.
4. The run continues on the branch of the chosen option.

If nobody decides before the deadline, the run continues on the **Timeout** branch.

The time spent waiting for a decision does not count toward the maximum duration of a run.

## Prerequisites

- To add the operator to a playbook: a role with the permissions related to playbooks, such as the built-in `Analyst` or `Admin` role.
- To make a decision: a role with the following permissions:
    - **View and list inbox items**
    - **Create, update and resolve inbox items**
    - **Re-run playbooks and playbook runs**

## Add a decision to a playbook

To add a decision to a playbook:

1. Open the playbook and select the **Workflow** tab.
2. In the module menu, click **Operators**.
3. Click **Ask for decision**.
4. Connect the block after the steps that prepare the decision.
5. In **Title**, enter the question asked to the analyst. You can insert values from the previous blocks, such as the name of the host.
6. In **Message**, enter the context that helps the analyst decide, such as the rule, the urgency, and the user. This field is optional.
7. In **Approval options**, enter the label of each of the two options, for example **Isolate** and **Don't isolate**.
8. In **Timeout**, enter a duration and select its **Timeout unit**: seconds, minutes, or hours. The timeout can range from 5 minutes to 7 days, that is 168 hours. If you leave it empty, the timeout is 1 hour.
9. Connect a block to each output of the operator: one output for each option, and one for **Timeout**.

{% hint style="success" %}
**Handle the timeout**

Connect the **Timeout** branch to a block that leaves a trace, such as a comment on the alert. Otherwise, the run ends without telling anyone that no decision was made.
{% endhint %}

![Configuration panel of the Ask for decision operator, with the Title, Message, Approval options and Timeout fields](../../assets/operation_center/playbooks/decision_panel.png)

Each option and the timeout get their own branch in the graph area:

![Ask for decision block with its Isolate, Don't isolate and Timeout branches, each connected to a different block](../../assets/operation_center/playbooks/decision_branches.png)

## Get notified when a decision is waiting

A decision waits in Sekoia.io until an analyst makes it or the timeout is reached. To be told as soon as a playbook asks for one, create a notification rule. Notification rules are personal: each analyst who handles decisions creates their own.

{% hint style="info" %}
**Required permission**

To create this rule, you need a role with the **View playbooks** permission. Without it, you cannot select the trigger and you do not receive the notification.
{% endhint %}

To create the rule:

1. Navigate to **Playbooks**.
2. Select the **Decisions** tab.
3. Click **Get notified**. The notification rule opens with the **A playbook is waiting for a decision** trigger already selected.
4. In **it concerns**, select the community, or **All communities**.
5. To be notified for some playbooks only, add a condition on the playbook in the **Conditions** section.
6. In **Action to perform**, select one or more channels: **In-app notification**, **Email**, **Slack**, **Teams**, or **Mattermost**.
7. Click **Save**.

You can also create this rule from **Settings > Notifications**, with the **A playbook is waiting for a decision** trigger.

Each time a run reaches an **Ask for decision** block:

- The in-app notification shows the title of the decision and a **Review decision** link that opens the run. Once the decision is made, it shows the chosen option, or that the decision expired.
- The email, Slack, Teams, and Mattermost messages show the title of the decision, its deadline, and a link to the run.

For more on notification rules, see [Create a notification](https://docs.sekoia.com/getting-started/admin/notifications/create-a-notification).

## Make a decision

To make a decision:

1. Navigate to **Playbooks**.
2. Select the **Decisions** tab. The tab lists the pending decisions, sorted by deadline.

    ![Decisions tab of the Playbooks page, listing a pending decision with its title, playbook, run, status, deadline and request date](../../assets/operation_center/playbooks/decision_tab_compact.png)

3. Click the title of the decision. The run opens.
4. Click the **Ask for decision** block. The **Run results** panel shows the question, the message, and one button for each option.
5. Click the option you choose.

The run continues on the branch of this option, and the panel shows who chose which option, and when. If nobody decided in time, the panel shows **No decision in time**.

You can also make the decision from the **Runs** tab of the playbook: open the run, then click the **Ask for decision** block.

{% hint style="info" %}
**One decision per block**

The first analyst who decides closes the decision for everybody. A later attempt shows "This decision has already been made".
{% endhint %}

## Use the decision in the next blocks

The results of the **Ask for decision** block are available to the next blocks, for example `{{ node.3.decision.label }}`, where `3` is the ID of the block.

The results depend on the branch that the run takes:

| Result | Description | Available on |
| --- | --- | --- |
| `decision.label` | Label of the chosen option. | Option branches |
| `decision.uuid` | Identifier of the chosen option. | Option branches |
| `decided_by` | Identifier of the user who decided. | Option branches |
| `decided_at` | Date of the decision. | Option branches |
| `expires_at` | Deadline of the decision. | Every branch |
| `timed_out_at` | Date when the timeout was reached. | **Timeout** branch |

On the **Timeout** branch, only `expires_at` and `timed_out_at` are available. Do not use `decision.label` or `decided_by` in the blocks of this branch.

<details>
<summary>Comment the alert with the decision</summary>

In the **Comment alert** action that follows the **Isolate** branch, enter the following comment:

```jinja
Host isolated after approval. Decision: {{ node.3.decision.label }}, made on {{ node.3.decided_at }}.
```

</details>

## Limits

- The operator offers exactly two options.
- The timeout ranges from 5 minutes to 7 days.
- A decision is not assigned to a specific analyst: every user of the community with the required permissions can make it.
- A run that waits for a decision keeps the version of the playbook it started with, even if you edit the playbook in the meantime.

## Related articles

* [Operators](building-blocks/operators.md): Reference for the operators available in a playbook.
* [Navigate the playbooks interface](create-playbooks/navigate-playbooks.md): Reference for the playbooks list, the runs, and the run results.
