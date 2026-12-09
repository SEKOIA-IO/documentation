# Investigate related alerts with cases and playbooks

Sekoia cases bring related alerts, events, tasks, and analyst decisions into one investigation workspace. You can also run playbooks from a case to automate enrichment, notifications, and response actions without leaving the investigation. Use manual or event-based case triggers depending on whether the action requires analyst approval or should run automatically.

## When separate alerts become one investigation

A user reports that their account behaved unexpectedly. In the alert queue, you find several alerts involving the same account and host over a short period. Each alert contains useful information, but reviewing them separately makes it difficult to understand the sequence of events, assign follow-up actions, or explain the final decision.

You need a shared investigation workspace that connects the alerts, gives the team a clear way to progress from the first signal to a documented conclusion, and lets analysts run repeatable actions when the investigation requires them.

## Do it in Sekoia

Create a case for the investigation, attach the alerts that belong to the same incident, and use the case workspace to coordinate the analysis. When a manual action follows the same pattern for several investigations, make a playbook available from the case and run it in the case context.

You can analyze each alert individually before adding it to a case. An analyst can review the alert manually, or Sekoia Elevate can provide a verdict, findings, and reasoning questions. The case workflow remains independent from the way each alert was analyzed. Your team decides which alerts belong together, which actions should be automated, and when the investigation is complete.

Cases help your team:

- Correlate alerts across assets, perimeters, and detection rules.
- Keep related events and investigation evidence together.
- Assign tasks and coordinate work between analysts.
- Automate repeatable investigation or response actions from the case.
- Record observations, decisions, and customer-facing information.
- Track the investigation with a status, priority, and verdict.
- Preserve a structured history that can be reviewed later.

## Before you start

- You have at least one alert that requires a broader investigation.
- You have identified one or more alerts that may be related to the same incident.
- You have permission to create and manage cases.
- You have the **Analyst** or **Admin** built-in role if you want to run a playbook from a case.
- The case event triggers you need are available in your workspace if you want to automate actions when a case is created (**Case Created**) or when its alerts change (**Case Alerts Updated**).
- Your team has defined the statuses, priorities, and verdicts it uses for investigations.
- If you use Sekoia Elevate, the agent is configured and has completed an analysis for the alerts you want to review. Elevate is optional for this workflow.

## Identify the alerts to group

Group alerts when they share a meaningful connection, such as an account, host, threat, campaign, or investigation timeframe. Keep unrelated alerts outside the case so the investigation remains clear.

Each alert can be analyzed before you group it: an analyst can review it manually, or Sekoia Elevate can provide a verdict, findings, and reasoning questions.

For more information, see [Alerts](https://docs.sekoia.com/sekoia-solutions/defend/investigate/alerts) and [Investigate an alert with Elevate](https://docs.sekoia.com/sekoia-solutions/elevate/investigate-with-elevate/elevate_investigate_alert).

## Create a case and attach alerts in one bulk action

When you have already identified the alerts that belong to the same incident, create the case directly from the alerts listing. This route is useful when several alerts share the same rule, asset, account, source, target, or investigation timeframe.

1. Go to **Investigate > Alerts**.
2. Apply filters to narrow the list to the alerts relevant to the investigation.
3. Select the alerts using the checkboxes.
4. If the alerts span several pages, click **Select all XX alerts** to extend the selection to all alerts matching the filters.
5. Confirm the selection.
6. Select an existing case or choose the option to create a new case.
7. If you create a new case, enter its **Title**, **Description**, **Assignee**, **Priority**, and optional **Tags** or **Case template**.
8. Confirm the action.

The selected alerts are attached to the case in one operation. Use this workflow when the alert list already provides the right scope. If you need to define the case and its ownership before selecting alerts, use the case-first workflow described in [Alternative: create the case first](#alternative-create-the-case-first).

{% hint style="info" %}
**Check the scope before selecting all alerts**

The **Select all XX alerts** action applies to all alerts matching the active filters, not only to the alerts visible on the current page. Review the filters carefully before confirming the bulk action. In multi-tenant communities, alerts can only be added to cases in the same community.
{% endhint %}

For more information, see [Alerts listing](https://docs.sekoia.com/sekoia-solutions/defend/investigate/alerts/alerts_listing).

## Alternative: create the case first

If you need to define the case and its ownership before selecting alerts, create the case first and attach the alerts afterward.

1. Go to **Cases** and click **+ Case**. Enter a **Title**, **Description**, **Assignee**, and **Priority**, and optionally add **Tags** or a **Case template**. Then click **Create**.
2. Open the alert that started the investigation, click **Add to case**, and select the case you created.
3. In the case, go to the **Alerts** tab, click **Add alerts**, and select the related alerts.

For more information, see [Create a case](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases/create-and-manage-cases/create_a_case) and [Investigate case details](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases/investigate-cases/case_details).

## Investigate the case as a team

Use the case workspace to connect the alerts with the rest of your investigation.

### Review the events

Open the **Events** tab to inspect the telemetry associated with the alerts. Use the available filters and event values to focus on the activity that matters to the investigation.

### Explore relationships

Open the **Graph investigation** tab to examine relationships between observables, assets, and threat intelligence objects. Use this view when the investigation involves several entities or when the connection between alerts is not obvious from the alert list.

### Assign tasks

Use the **Tasks** tab to assign follow-up actions, such as checking an endpoint, contacting an asset owner, or validating a suspicious account activity. Track each task until it is complete.

### Record the investigation

Use comments to keep a timestamped record of analyst observations and decisions. Use custom fields to capture structured information such as the incident category, impacted mailbox, or campaign ID. Use the notebook to organize the analysis and document the conclusion.

Cases provide a shared investigation record that can be reviewed by other analysts and shared with end-users when appropriate. For an overview of the available case elements, see [Cases](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases).

## Automate case enrichment and response with playbooks

A manual case trigger is useful when an analyst must approve an action. It is not the only possible workflow. You can also design playbooks that react to case events, such as the creation of a case or a change in its alerts, when those triggers are available in your workspace.

Choose the trigger according to the level of automation you need:

| Trigger | Use it when | Example |
| --- | --- | --- |
| **Case Created** | Every new case needs the same initial preparation. | Retrieve the case, add a standard comment, set metadata, or notify an investigation team. |
| **Case Alerts Updated** | The workflow must react when alerts are added to or removed from an existing case. | Enrich the added alerts, update the case, notify an owner, or start a response workflow. |
| **Manual Trigger for Case** | An analyst must review the situation before launching the action. | Contain an asset, notify an external team, or start a high-impact response. |

The exact case event triggers available depend on your workspace and product rollout. Check the **Triggers** section of the **Actions Library** before building the workflow. The current public procedure for launching a playbook from a case documents the **Manual Trigger for Case** trigger.

### Automatically enrich a new case

Use a **Case Created** trigger when every new case should receive the same preparation steps.

1. Go to **Playbooks**.
2. Open an existing playbook or create a new one.
3. In the **Actions Library**, select **Triggers**.
4. Add the **Case Created** trigger as the entry node if it is available.
5. Add **Get case** to retrieve the case content.
6. Add the enrichment, comment, notification, or metadata actions required by your process.
7. Set the playbook status to **On**.
8. Click **Save**.

For example, the playbook can add a standard case comment, populate a custom field, notify the assigned team, or retrieve context from another system. Keep these actions non-destructive so the initial case preparation does not interfere with analyst decisions.

### React when alerts are added to a case

Use the **Case Alerts Updated** trigger when the workflow must continue as the case grows. This trigger fires when alerts are added to or removed from a case, so the playbook must check which alerts were added before acting.

1. Go to **Playbooks**.
2. Open an existing playbook or create a new one.
3. In the **Actions Library**, select **Triggers**.
4. Add the **Case Alerts Updated** trigger as the entry node if it is available.
5. Add **Get case** to retrieve the current case context.
6. Read the `added_alerts` output of the trigger.
7. Add a condition that stops the workflow when `added_alerts` is empty. This prevents alert removals from starting the enrichment.
8. Add the enrichment, notification, comment, or response actions required by your process, and apply them only to the alerts listed in `added_alerts`.
9. Add conditions that limit the workflow to the relevant case priorities, assignees, statuses, or alert types.
10. Set the playbook status to **On**.
11. Click **Save**.

Because the playbook acts only on the alerts in `added_alerts`, alerts that were already in the case are not processed again. Require an analyst decision before destructive or irreversible actions.

### Run a playbook manually from the case

Use the **Manual Trigger for Case** when an analyst must approve the action. The playbook must be active and use this trigger to appear in the case playbook panel.

1. Go to **Playbooks**.
2. Open an existing playbook or create a new one.
3. In the **Actions Library**, select **Triggers**.
4. Add the **Manual Trigger for Case** trigger as the entry node.
5. Add **Get case** and the actions the workflow must perform, such as **Comment case**.
6. Set the playbook status to **On**.
7. Click **Save**.
8. Open the case you want to act on.
9. In the case header, click the playbook icon.
10. Open the **Available playbooks for this case** panel.
11. Locate the playbook and click its run button.

The playbook runs against the case that triggered it, so you can continue working without copying case information into another tool. To check the result, open **View last runs performed** under the playbook name. Review the run status, duration, and full result on the **Runs** tab.

For more information, see [Run a playbook from a case](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases/investigate-cases/run_playbook_case), [Triggers](https://docs.sekoia.com/sekoia-solutions/defend/automate/triggers), and [Build playbooks](https://docs.sekoia.com/sekoia-solutions/defend/automate/build_playbooks).

## Record the outcome

When the team has reviewed the alerts, evidence, tasks, and playbook results, record the result in the case.

1. Review the alerts, events, findings, tasks, analyst notes, and playbook runs.
2. Confirm that the case contains the alerts and evidence needed to support the decision.
3. Set the case verdict according to your investigation workflow.
4. Update the case status.
5. Close the case when the required tasks and documentation are complete.

The verdict from an individual alert, including an Elevate verdict, does not replace the case decision. The case records the conclusion for the broader investigation.

For more information, see [Custom statuses](https://docs.sekoia.com/sekoia-solutions/defend/investigate/custom_statuses) and [Custom verdicts](https://docs.sekoia.com/sekoia-solutions/defend/investigate/custom_statuses/custom_verdicts).

## Result

The investigation no longer depends on separate alert reviews or scattered analyst notes. Related alerts, events, tasks, evidence, playbook actions, and decisions are connected in one case with a clear owner and a traceable outcome.

Your team can use manual analysis or Elevate to assess individual alerts, then use cases to coordinate the deeper investigation and launch repeatable actions when needed.

## Related articles

- [Cases](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases): Overview of the case workspace and its investigation elements.
- [Create a case](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases/create-and-manage-cases/create_a_case): How to create a case and attach alerts to it.
- [Investigate case details](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases/investigate-cases/case_details): Reference for the alerts, tasks, events, and graph views in a case.
- [Run a playbook from a case](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases/investigate-cases/run_playbook_case): How to make a playbook available from a case and run it during an investigation.
- [Triggers](https://docs.sekoia.com/sekoia-solutions/defend/automate/triggers): Reference for alert, case, manual, and scheduled playbook triggers.
- [Manage cases](https://docs.sekoia.com/sekoia-solutions/defend/investigate/cases/create-and-manage-cases/manage_cases): How to filter, sort, and manage cases from the listing page.
- [Alerts](https://docs.sekoia.com/sekoia-solutions/defend/investigate/alerts): How alerts are created and managed before they are grouped into cases.
- [Alerts listing](https://docs.sekoia.com/sekoia-solutions/defend/investigate/alerts/alerts_listing): How to filter alerts and create or populate a case with a bulk action.
- [Playbooks](https://docs.sekoia.com/sekoia-solutions/defend/automate): Overview of playbooks and the automation engine.
- [Sekoia Elevate](https://docs.sekoia.com/sekoia-solutions/elevate/elevate_overview): Overview of the Elevate investigation agent.
- [Investigate an alert with Elevate](https://docs.sekoia.com/sekoia-solutions/elevate/investigate-with-elevate/elevate_investigate_alert): How to review an Elevate analysis for an individual alert.
