# Generate a SOL query with AI

Roy, the Sekoia AI assistant, turns a request in plain language into a SOL (Sekoia Operating Language) query in the Query Builder. Roy writes the query in the editor, runs it and summarizes what it does.

!!! note "Early Access"
    This feature is currently in Early Access and is only available for Beta testers. Sekoia plans to roll out this functionality to all environments soon.

## Generate a query

!!! warning "Verify the generated query"
    Roy can make mistakes. Read the query and its summary before you rely on the results.

1. Go to **Investigate > Queries**.
2. To open the Query Builder, click **New Query**.
3. In the **Describe your search in plain language** field, enter your request, for example `Detection rules ranked by number of alerts`.

    ![AI field above the SOL editor, filled with the request "Detection rules ranked by number of alerts"](/assets/operation_center/events/ai-sol-query-request.png){: style="max-width:100%"}

4. To send the request, press **Enter** or click the arrow button.

The editor is read-only while Roy writes the query, and the AI field lists each step. To stop the generation, click **Cancel** or press **Esc**. Your request stays in the field.

![AI field listing the steps in progress, with the "Roy is writing the query" badge on the editor](/assets/operation_center/events/ai-sol-query-progress.png){: style="max-width:100%"}

When Roy finishes, the new query replaces the content of the editor and runs once. The AI field shows a summary of the query, the number of steps and the generation time. To see the steps again, expand them.

![Summary of the generated query with its three steps expanded, above the SOL query in the editor](/assets/operation_center/events/ai-sol-query-result.png){: style="max-width:100%"}

!!! tip "Keyboard shortcut"
    To move to the AI field from the **Queries** page, press **⌘K** on macOS or **Ctrl+K** on Windows and Linux. The shortcut doesn't work while you type in another field or in the editor.

## Refine the query

Roy starts from the query in the editor, including the changes you made by hand.

1. Click **Edit**.
2. Change the text of your request.
3. To send the updated request, press **Enter**.

You can also edit the SOL code directly in the editor, then click **Run query**.

## Get an explanation of the query

1. Under the summary, click **Explain with Roy**. The Roy panel opens and explains each part of the query.
2. To learn more, enter a follow-up question in the Roy panel.

## Clear the request

To empty the AI field, click **Clear**. The SOL query stays in the editor.

## Related articles

- [Create and manage queries](/xdr/features/investigate/create_manage_queries.md): How to build, run, save and export a query.
- [SOL overview](/xdr/features/investigate/sol_overview.md): Overview of the SOL language and where it is used.
- [SOL data sources](/xdr/features/investigate/sol_ref_datasources.md): Reference for the tables and fields you can query.
- [Roy AI assistant](/getting_started/ai_assistant.md): Overview of what Roy can do across the platform.
