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
- The case event triggers you need are available in your workspace if you want to automate actions when a case is created or when alerts are added.
- Your team has defined the statuses, priorities, and verdicts it uses for investigations.
- If you use Sekoia Elevate, the agent is configured and has completed an analysis for the alerts you want to review. Elevate is optional for this workflow.

## Review the alerts individually

Start by understanding each alert before grouping it with others. This prevents unrelated signals from being added to the same investigation.

1. Go to **Investigate &gt; Alerts**.
2. Select an alert.
3. Review the alert details, status, urgency, and involved assets.
4. Open the **Events** or **Graph investigation** views when you need more context.
5. If Elevate analyzed the alert, review its **Verdict**, **Findings**, and **Reasoning questions**.
6. Record the alert identifiers and the relationships you want to investigate together.

Group alerts when they share a meaningful connection, such as an account, host, threat, campaign, or investigation timeframe. Keep unrelated alerts outside the case so the investigation remains clear.

For more information, see [Alerts](/xdr/features/investigate/alerts.md) and [Investigate an alert with Elevate](/xdr/features/modules/elevate_investigate_alert.md).

## Create a case and attach alerts in one bulk action

When you have already identified the alerts that belong to the same incident, create the case directly from the alerts listing. This route is useful when several alerts share the same rule, asset, account, source, target, or investigation timeframe.

1. Go to **Investigate &gt; Alerts**.
2. Apply filters to narrow the list to the alerts relevant to the investigation.
3. Select the alerts using the checkboxes.
4. If the alerts span several pages, click **Select all XX alerts** to extend the selection to all alerts matching the filters.
5. Confirm the selection.
6. Select an existing case or choose the option to create a new case.
7. If you create a new case, enter its **Title**, **Description**, **Assignee**, **Priority**, and optional **Tags** or **Case template**.
8. Confirm the action.

The selected alerts are attached to the case in one operation. Use this workflow when the alert list already provides the right scope. If you need to define the case and its ownership before selecting alerts, use the case-first workflow in the next section.

!!! note "Check the scope before selecting all alerts"

```
The **Select all XX alerts** action applies to all alerts matching the active filters, not only to the alerts visible on the current page. Review the filters carefully before confirming the bulk action. In multi-tenant communities, alerts can only be added to cases in the same community.
```

For more information, see [Alerts listing](/xdr/features/investigate/alerts_listing.md).

## Create a case for the investigation

Create the case before attaching the alerts so you can define its scope, owner, and priority.

1. Navigate to **Cases**.
2. Click **+ Case**.
3. Enter a **Title** that identifies the incident or investigation.
4. Enter a **Description** that explains why the alerts are being grouped.
5. Select an **Assignee**.
6. Set a **Priority**.
7. Add **Tags** if they help your team classify or find the case.
8. Select a **Case template** if your team uses a predefined workflow.
9. Click **Create**.

Choose a title that remains useful as the investigation develops. For example, use the affected account and activity type instead of naming the case after only the first alert.

For the complete procedure, see [Create a case](/xdr/features/investigate/create_a_case.md).

## Add the first alert to the case

Attach the alert that started the investigation so the case retains its original context.

1. Open the alert details page.
2. Click **Add to case**.
3. Search for the case you created.
4. Select the case.
5. Confirm the selection.

The alert is now available from the case while remaining accessible from the alert workflow.

## Add related alerts

Add the other alerts that belong to the same incident. You can do this from the case details page as your investigation progresses.

1. Open the case.
2. Navigate to the **Alerts** tab.
3. Click **Add alerts**.
4. Select the related alerts.
5. Confirm your selection.

Review the list after each addition. Remove alerts that do not belong to the same investigation so the case remains focused.

For more information, see [Investigate case details](/xdr/features/investigate/case_details.md).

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

Cases provide a shared investigation record that can be reviewed by other analysts and shared with end-users when appropriate. For an overview of the available case elements, see [Cases](/xdr/features/investigate/cases.md).

## Automate case enrichment and response with playbooks

A manual case trigger is useful when an analyst must approve an action. It is not the only possible workflow. You can also design playbooks that react to case events, such as the creation of a case or the addition of new alerts, when those triggers are available in your workspace.

Choose the trigger according to the level of automation you need:

| Trigger | Use it when | Example |
| --- | --- | --- |
| **Case created** | Every new case needs the same initial preparation. | Retrieve the case, add a standard comment, set metadata, or notify an investigation team. |
| **Case has new alerts** | The workflow must react each time alerts are added to an existing case. | Enrich the new alerts, update the case, notify an owner, or start a response workflow. |
| **Manual Trigger for Case** | An analyst must review the situation before launching the action. | Contain an asset, notify an external team, or start a high-impact response. |

The exact case event triggers available depend on your workspace and product rollout. Check the **Triggers** section of the **Actions Library** before building the workflow. The current public procedure for launching a playbook from a case documents the **Manual Trigger for Case** trigger.

### Automatically enrich a new case

Use a **Case created** trigger when every new case should receive the same preparation steps.

1. Navigate to **Playbooks**.
2. Open an existing playbook or create a new one.
3. In the **Actions Library**, select **Triggers**.
4. Add the **Case created** trigger as the entry node if it is available.
5. Add **Get case** to retrieve the case content.
6. Add the enrichment, comment, notification, or metadata actions required by your process.
7. Set the playbook status to **On**.
8. Click **Save**.

For example, the playbook can add a standard case comment, populate a custom field, notify the assigned team, or retrieve context from another system. Keep these actions non-destructive so the initial case preparation does not interfere with analyst decisions.

### React when alerts are added to a case

Use a **Case has new alerts** trigger when the workflow must continue as the case grows.

1. Open or create a playbook.
2. In the **Actions Library**, select **Triggers**.
3. Add the **Case has new alerts** trigger as the entry node if it is available.
4. Add **Get case** to retrieve the current case context.
5. Use the trigger output for the newly added alerts, or retrieve the alerts from the case when the workflow must reassess the full set.
6. Add the enrichment, notification, comment, or response actions required by your process.
7. Add conditions that limit the workflow to the relevant case priorities, assignees, statuses, or alert types.
8. Set the playbook status to **On**.
9. Click **Save**.

Design this playbook to be safe to run more than once. Prefer processing the newly added alerts when the trigger provides them, and use a condition or a case marker to avoid repeating the same action on every alert already processed. Require an analyst decision before destructive or irreversible actions.

This workflow lets the same playbook handle the alerts already in the case and the alerts added later, provided the playbook retrieves the case content or the current alert list before acting.

### Run a playbook manually from the case

Use the **Manual Trigger for Case** when an analyst must approve the action. The playbook must be active and use this trigger to appear in the case playbook panel.

1. Navigate to **Playbooks**.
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

For more information, see [Run a playbook from a case](/xdr/features/investigate/run_playbook_case.md), [Triggers](/xdr/features/automate/triggers.md), and [Build playbooks](/xdr/features/automate/build_playbooks.md).

## Record the outcome

When the team has reviewed the alerts, evidence, tasks, and playbook results, record the result in the case.

1. Review the alerts, events, findings, tasks, analyst notes, and playbook runs.
2. Confirm that the case contains the alerts and evidence needed to support the decision.
3. Set the case verdict according to your investigation workflow.
4. Update the case status.
5. Close the case when the required tasks and documentation are complete.

The verdict from an individual alert, including an Elevate verdict, does not replace the case decision. The case records the conclusion for the broader investigation.

For more information, see [Custom statuses](/xdr/features/investigate/custom_statuses.md) and [Custom verdicts](/xdr/features/investigate/custom_verdicts.md).

## Result

The investigation no longer depends on separate alert reviews or scattered analyst notes. Related alerts, events, tasks, evidence, playbook actions, and decisions are connected in one case with a clear owner and a traceable outcome.

Your team can use manual analysis or Elevate to assess individual alerts, then use cases to coordinate the deeper investigation and launch repeatable actions when needed.

## Related articles

- [Cases](/xdr/features/investigate/cases.md): Overview of the case workspace and its investigation elements.
- [Create a case](/xdr/features/investigate/create_a_case.md): How to create a case and attach alerts to it.
- [Investigate case details](/xdr/features/investigate/case_details.md): Reference for the alerts, tasks, events, and graph views in a case.
- [Run a playbook from a case](/xdr/features/investigate/run_playbook_case.md): How to make a playbook available from a case and run it during an investigation.
- [Triggers](/xdr/features/automate/triggers.md): Reference for alert, case, manual, and scheduled playbook triggers.
- [Manage cases](/xdr/features/investigate/manage_cases.md): How to filter, sort, and manage cases from the listing page.
- [Alerts](/xdr/features/investigate/alerts.md): How alerts are created and managed before they are grouped into cases.
- [Alerts listing](/xdr/features/investigate/alerts_listing.md): How to filter alerts and create or populate a case with a bulk action.
- [Playbooks](/xdr/features/automate/index.md): Overview of playbooks and the automation engine.
- [Sekoia Elevate](/xdr/features/modules/elevate_overview.md): Overview of the Elevate investigation agent.
- [Investigate an alert with Elevate](/xdr/features/modules/elevate_investigate_alert.md): How to review an Elevate analysis for an individual alert.
