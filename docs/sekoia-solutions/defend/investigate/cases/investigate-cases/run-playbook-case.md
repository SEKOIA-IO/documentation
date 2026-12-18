# Run a playbook from a case

You can trigger a playbook directly from a case, without leaving the investigation. Any playbook built on the **Manual Trigger for Case** trigger appears in the case's playbook panel and runs against the case context in one click.

## Before you begin

The playbook you want to run must use the **Manual Trigger for Case** trigger and be active. Playbooks built on any other trigger do not appear in the case panel. See [Make a playbook available in cases](run-playbook-case.md#make-a-playbook-available-in-cases) below.

You need the **Analyst** or **Admin** built-in role. The **Guest** role is read-only and cannot trigger a playbook. See [Built-in roles](https://docs.sekoia.com/getting-started/admin/users-and-roles/roles-and-permissions) for what each role covers.

## Make a playbook available in cases

A playbook becomes available in cases as soon as its entry node is the **Manual Trigger for Case** trigger.

1. Navigate to **Playbooks**.
2. Open an existing playbook or create a new one.
3. In the **Actions Library**, select **Triggers**.
4. Add the **Manual Trigger for Case** trigger to the graph as the entry node.
5. Add the actions the playbook must perform. Start with the **Get case** action to retrieve the case content, then chain the response actions you need, for example **Comment case**.
6. Set the playbook status to **On**.
7. Click **Save**.

![Playbook workflow starting with the Manual Trigger for Case trigger](../../../../.gitbook/assets/playboook-case-trigger.png)

{% hint style="info" %}
**Scope of the trigger**

The trigger makes the playbook available on every case of the community it belongs to. It does not restrict the playbook to a subset of cases.
{% endhint %}

## Run a playbook from a case

1. Open the case you want to act on.
2.  In the case header, click the playbook icon to open the **Available playbooks for this case** panel.

    ![Case details page with the Available playbooks for this case](../../../../.gitbook/assets/case-available-playbooks.png)

    The panel lists every playbook built on the **Manual Trigger for Case** trigger.
3. Locate the playbook you want to run.
4.  Click the run button next to the playbook name.

    The button turns into a loading indicator while the run is in progress, and the **View last runs performed** section appears under the playbook name.

The playbook runs against the case it was triggered from. You can keep working in the case while it executes.

## View the run result

When the run completes, its result appears in the panel.

1. Click **View last runs performed** under the playbook name.
2.  Read the run card. It displays:

    * The status of the run.
    * The time elapsed since the run was triggered, for example "less than a minute ago".
    * The duration of the run, for example "Performed in less than a minute".

    ![Available playbooks panel showing a succeeded run](../../../../.gitbook/assets/case-playbook-run.png)
3. Click the run card to open the full result. Sekoia redirects you to the playbook details page on the **Runs** tab.

The run is identified by its triggering case, `Sekoia Case: <case short ID>`, so you can tell case-triggered runs apart from runs started elsewhere. The graph displays the status of each node, and clicking a node opens its arguments, logs and errors. See [Navigate playbooks' interface](../../../automate/create-playbooks/navigate-playbooks.md#runs) for the full description of the **Runs** tab.

![Playbook Runs tab showing a run triggered by a case and the workflow graph with successful nodes](../../../../.gitbook/assets/playbook-runs-tab.png)

{% hint style="info" %}
**Case activity feed**

Triggering a playbook does not create an entry in the case activity feed. Only the actions the playbook performs appear there, for example a comment added to the case or a field updated.
{% endhint %}

## Related articles

* [Cases](../): Overview of what cases are and how they are structured.
* [Case details](case-details.md): Reference for every tab and field available on the case details page.
* [Playbooks](../../../automate/README.md): Overview of playbooks and how the automation engine works.
* [Build playbooks](../../../automate/create-playbooks/build-playbooks.md): How to create a playbook from a template or from scratch.
* [Triggers](../../../automate/building-blocks/triggers.md): The trigger types available to launch a playbook.
* [Navigate playbooks' interface](../../../automate/create-playbooks/navigate-playbooks.md): How to read the playbook listing, workflow, runs and trigger logs.
* [Built-in roles](https://docs.sekoia.com/getting-started/admin/users-and-roles/roles-and-permissions): The default Guest, Analyst and Admin roles and what each one allows.
