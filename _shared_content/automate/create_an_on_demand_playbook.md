# Create an on-demand playbook

To create an on-demand playbook, start it with the **On-demand** trigger, declare its inputs, and end every path with a **Return** operator. You also choose whether only other playbooks can call it, or external tools too.

!!! note "Early Access"
    This feature is currently in Early Access and is only available for Beta testers.

For an overview of internal and external calls, see [On-demand playbooks](/xdr/features/automate/on_demand_playbooks.md).

## Prerequisites

- A role with the permissions related to playbooks, such as the built-in `Analyst` or `Admin` role.
- A playbook that is not a meta-playbook. The **On-demand** trigger is currently not supported in meta-playbooks.

## Add the On-demand trigger

The configuration of the trigger holds the inputs, the **External** option, the authentication, and the URL of the playbook.

!!! tip "One configuration per playbook"
    Every active playbook that uses a configuration starts on each call. Create a new configuration for each on-demand playbook rather than selecting the configuration of another playbook in **Configuration**.

To add the trigger:

1. Create a playbook, or open an existing one, and select the **Workflow** tab. See [Build playbooks](/xdr/features/automate/build_playbooks.md).
2. In the module menu, click **Triggers**.
3. In the built-in triggers, click **On-demand**. The configuration panel opens.
4. To create a configuration, click **Create**.
5. In **Name**, enter a name for the configuration, for example `Notify the SOC channel`. The default name, `on demand`, is the same for every configuration: give each one a name that tells its playbook.
6. Choose who can call the playbook. See [Choose who can call the playbook](#choose-who-can-call-the-playbook).
7. Click **Create**. The panel shows the configuration.
8. In **Inputs**, declare the inputs of the playbook. See [Declare the inputs](#declare-the-inputs).

After its creation, the configuration saves itself each time you change it.

> 📸 [SCREENSHOT SUGGESTION: Configuration panel of the On-demand trigger, with the Configuration select, the Inputs form, the External checkbox selected, the collapsed Advanced section, the Webhook URL field, and the collapsed cURL command. | ALT TEXT: Configuration panel of the On-demand trigger.]

## Declare the inputs

The inputs describe the data that the playbook expects. You can declare them in two modes:

- **Form**: click **Add a field** for each input. Enter its **Title**, which is the name of the input, select its **Type**, enter its **Description**, and choose whether it is **Required**. The available types are string, number, boolean, and array. For a string, you can also set its **Allowed values**, **Minimum length**, and **Maximum length**. For an array, select the type of its items in **For each item**, and set its **Minimum items** and **Maximum items**.
- **Code**: write the JSON Schema of the inputs, or click **Paste a schema**.

??? example "Inputs of a notification playbook"
    The following schema expects a required message and an optional urgency:

    ```json
    {
      "type": "object",
      "properties": {
        "message": { "type": "string", "description": "Text to post in the SOC channel" },
        "urgency": { "type": "number", "description": "Urgency of the alert, from 0 to 100" }
      },
      "required": ["message"]
    }
    ```

Sekoia.io checks each call against the inputs: a call that does not match is refused, and no run starts. When the trigger declares no input, it accepts any data. Leave the inputs empty for tools that send many fields, such as Slack and Microsoft Teams.

The inputs are available to the next blocks as the results of the trigger. Use them with the variable picker, or with a Jinja expression such as `{{ node.0.message }}`, where `0` is the ID of the trigger block.

## Choose who can call the playbook

The **External** option sets who can call the playbook:

| **External** | Who can call the playbook |
| --- | --- |
| Cleared (default) | Other playbooks of the community, with the **Call a playbook** operator. The playbook has no URL: Sekoia.io refuses every HTTP call to it. |
| Selected | Other playbooks, and any external tool that calls the URL of the playbook. |

When you select **External**:

- The **Advanced** section appears, with the **Content-Type** and the **Authentication** of the URL. The authentication is set to **URL**: Sekoia.io generates a secret token and adds it to the URL.
- The panel displays the **Webhook URL** and the **cURL command** that calls it.

!!! warning "Content type"
    You choose the content type when you create the configuration, and you cannot change it afterwards. For a tool that sends a form, such as a Slack slash command, select **External** in the creation form, then select `application/x-www-form-urlencoded` in **Advanced** > **Content-Type**. A configuration made external after its creation keeps `application/json`.

To configure the URL and its authentication, see [Call a playbook from an external tool](/xdr/features/automate/call_a_playbook_from_an_external_tool.md).

!!! warning "Clearing External"
    When you clear **External**, Sekoia.io refuses external calls at once. If you select it again, Sekoia.io generates a new token: copy the new URL to every tool that calls the playbook.

## End every path with a Return

The **Return** operator ends the on-demand playbook and defines the values returned to the calling playbook.

!!! warning "Every path ends on a Return"
    Every path from the **On-demand** trigger must end on a **Return**, including the **Else** case of a condition and each branch of an **Ask for decision** operator. Otherwise, the editor shows "Every path from this trigger must end on a Return node", and the playbook does not appear in the list of the **Call a playbook** operator.

To end a path:

1. In the module menu, click **Operators**.
2. Click **Return**.
3. Connect the last block of the path to the **Return** block.
4. In the **Return** panel, under **Output variables**, click **Add variable**.
5. In **Key**, enter the name of the value, for example `case_id`.
6. In **Value**, enter the value. You can pick a value from the previous blocks, or enter a Jinja expression such as `{{ node.3.short_id }}`.
7. To return another value, repeat steps 4 to 6.

Repeat these steps for each path. Each **Return** can define its own output variables. A **Return** without output variables returns an empty result.

A **Return** cannot be inside the loop of a **Foreach** operator. Place it after the loop.

!!! note "External calls"
    The output variables are returned to calling playbooks only. An external tool gets the answer of Sekoia.io as soon as the run starts. To send a result to an external tool, add an action that posts it before the **Return**. See [Start a playbook from Slack or Microsoft Teams](/xdr/features/automate/start_a_playbook_from_slack_or_microsoft_teams.md#send-the-result-to-the-conversation).

## Activate the playbook

To activate the playbook:

1. Save the playbook.
2. Set the playbook to **On**.

Other playbooks of the community can now call it with the **Call a playbook** operator. If **External** is selected, external tools can call its URL.

## Related articles

* [On-demand playbooks](/xdr/features/automate/on_demand_playbooks.md): Overview of on-demand playbooks and of internal and external calls.
* [Call a playbook from another playbook](/xdr/features/automate/call_a_playbook_from_another_playbook.md): How to call an on-demand playbook with the Call a playbook operator and use its returned values.
* [Call a playbook from an external tool](/xdr/features/automate/call_a_playbook_from_an_external_tool.md): How to get the URL of an on-demand playbook, choose its authentication, and read the responses.
* [Operators](/xdr/features/automate/operators.md): Reference for the operators, including Call a playbook and Return.
