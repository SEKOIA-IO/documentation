# Start a playbook from Slack or Microsoft Teams

You can let analysts start a playbook from the chat tool they already use: a slash command in Slack, or a mention of a bot in a Microsoft Teams channel. Both call the URL of an on-demand playbook, and Sekoia.io answers in the conversation.

!!! note "Early Access"
    This feature is currently in Early Access and is only available for Beta testers.

## Use cases

| In the chat tool | The playbook |
| --- | --- |
| `/sekoia-block 203.0.113.10` | Adds the IP address to an IOC collection used for blocking. |
| `/sekoia-case CA-1234` | Reads the case and posts its status and its assignee in the channel. |
| `@Sekoia isolate LAPTOP-042` | Starts an endpoint isolation, after the approval of an analyst. |

## How it works

1. The analyst types the command in Slack, or mentions the bot in a Teams channel.
2. The chat tool sends an HTTP `POST` request to the URL of the playbook, with the text typed by the analyst and information about the user and the channel.
3. Sekoia.io starts the playbook and answers at once with the names of the playbooks started. The chat tool displays this answer.
4. The playbook runs. To send its result to the conversation, the playbook posts a message before its **Return**. See [Send the result to the conversation](#send-the-result-to-the-conversation).

## Prerequisites

- A role with the permissions related to playbooks, such as the built-in `Analyst` or `Admin` role.
- In Slack: the right to create an app and install it in your workspace.
- In Microsoft Teams: the right to manage the team where the bot answers.

## Start a playbook from a Slack slash command

### Create the on-demand playbook for Slack

Slack sends slash commands as a form. The content type is chosen when you create the configuration and cannot be changed afterwards.

To create the configuration that Slack calls:

1. Open the playbook and select the **Workflow** tab.
2. In the module menu, click **Triggers**.
3. In the built-in triggers, click **On-demand**.
4. In **Configuration**, click **Create**.
5. In **Name**, enter a name for the configuration, for example `Slack slash command`.
6. Select **External**.
7. Expand **Advanced**.
8. In **Content-Type**, select `application/x-www-form-urlencoded`.
9. In **Authentication**, keep **URL**.
10. Click **Create**. The panel shows the configuration.
11. Leave the **Inputs** empty. Slack sends many fields, and a trigger without inputs accepts them all.
12. Next to **Webhook URL**, click the copy button. The copied URL carries the token.
13. Build the rest of the playbook, and end every path with a **Return**. See [End every path with a Return](/xdr/features/automate/create_an_on_demand_playbook.md#end-every-path-with-a-return).
14. Save the playbook, then set it to **On**.

!!! warning "Content type"
    If you keep `application/json`, Slack calls are refused with the `415` status code, and you must create a new configuration.

### Create the slash command in Slack

To create the slash command:

1. Go to [api.slack.com/apps](https://api.slack.com/apps).
2. To create a Slack app, click **Create New App**, then select **From scratch**.
3. Enter the name of the app and select your workspace, then click **Create App**.
4. In the **Features** menu, select **Slash Commands**.
5. Click **Create New Command**.
6. In **Command**, enter the command, for example `/sekoia-block`.
7. In **Request URL**, paste the URL of the playbook, with its token.
8. Enter a **Short Description** and a **Usage Hint**, for example `IP address`.
9. Click **Save**.
10. To make the command available, install the app in your workspace from the **Install App** menu.

### Use the fields sent by Slack

The playbook receives the fields of the slash command as the results of the trigger. The most useful ones are:

| Field | Content | Example of use |
| --- | --- | --- |
| `text` | Everything typed after the command | `{{ node.0.text }}` |
| `user_id` | ID of the Slack user who typed the command | Write it in a comment, for traceability. |
| `user_name` | Name of the Slack user | Display it in a message. |
| `channel_id` | ID of the channel | Post the result in the same channel. |
| `team_id` | ID of the Slack workspace | Check that the call comes from your workspace. |
| `response_url` | Temporary URL to answer in the conversation | Send the result of the playbook. |

`0` is the ID of the trigger block. Slack sends the fields as a form: the playbook receives them as an object with named fields, and every value is a string.

??? example "Fields of a slash command"
    When an analyst types `/block-ip 203.0.113.7` in the `#soc` channel, the results of the trigger include the following fields:

    ```json
    {
      "team_id": "T0001",
      "team_domain": "example",
      "channel_id": "C2147483705",
      "channel_name": "soc",
      "user_id": "U2147483697",
      "user_name": "jane",
      "command": "/block-ip",
      "text": "203.0.113.7",
      "response_url": "https://hooks.slack.com/commands/T0001/1234/5678"
    }
    ```

    In this example, `{{ node.0.text }}` returns `203.0.113.7`.

### What the analyst sees

Slack displays the answer of Sekoia.io only to the user who typed the command, for example `Successful webhook hit. Triggered playbook(s): Block an IP address.`

If the call is refused, for example because the playbook is not active, Slack displays its own error message instead.

!!! note
    Slack does not accept slash commands in a message thread.

## Start a playbook from a Microsoft Teams channel

Microsoft Teams calls Sekoia.io through an outgoing webhook: a bot that analysts mention in a channel of the team.

### Create the on-demand playbook for Teams

To create the configuration that Teams calls:

1. Open the playbook and select the **Workflow** tab.
2. In the module menu, click **Triggers**.
3. In the built-in triggers, click **On-demand**.
4. In **Configuration**, click **Create**.
5. In **Name**, enter a name for the configuration, for example `Teams outgoing webhook`.
6. Select **External**.
7. Expand **Advanced**.
8. In **Content-Type**, keep `application/json`.
9. In **Authentication**, keep **URL**.
10. Click **Create**. The panel shows the configuration.
11. Leave the **Inputs** empty. Teams sends nested objects, and a trigger without inputs accepts them all.
12. Next to **Webhook URL**, click the copy button. The copied URL carries the token.
13. Build the rest of the playbook, and end every path with a **Return**. See [End every path with a Return](/xdr/features/automate/create_an_on_demand_playbook.md#end-every-path-with-a-return).
14. Save the playbook, then set it to **On**.

### Create the outgoing webhook in Teams

To create the outgoing webhook:

1. In Microsoft Teams, select **Teams**.
2. Next to the team, select **More options (...)**, then **Manage team**.
3. Select the **Apps** tab.
4. Select **Create an outgoing webhook**.
5. In **Name**, enter the name that analysts mention, for example `Sekoia`.
6. In **Callback URL**, paste the URL of the playbook, with its token.
7. Enter a **Description**.
8. Select **Create**.

Teams then displays a security token. Sekoia.io does not use it: the token of the URL protects the playbook. You can close the dialog.

### Use the fields sent by Teams

Teams sends a message in the Bot Framework format. The most useful fields are:

| Field | Content |
| --- | --- |
| `text` | The message, starting with the mention of the bot, for example `<at>Sekoia</at> isolate LAPTOP-042` |
| `from.name` | Name of the user who mentioned the bot |
| `from.aadObjectId` | Microsoft Entra ID of the user |
| `channelData.tenant.id` | ID of your Microsoft 365 tenant |

To keep only what the analyst typed after the mention, use Jinja filters, for example `{{ node.0.text | replace('<at>Sekoia</at>', '') | trim }}`.

### What the analyst sees

Teams displays the answer of Sekoia.io as a reply to the message, in an Adaptive Card, for example `Successful webhook hit. Triggered playbook(s): Isolate an endpoint.`

If the call is refused, for example because the playbook is not active, Teams displays its own error message instead.

!!! note
    Outgoing webhooks only work in the standard channels of the team where you created them. Analysts cannot mention the bot in a private channel, a group chat, or a one-to-one chat.

## Secure the playbook

The token in the URL protects the playbook: a call without the right token is refused. Slack and Teams also sign their requests in their own format, which Sekoia.io does not check.

To limit the risk:

- Keep the URL secret. Do not paste it in a channel or in a ticket. If it leaks, create a new configuration and update the URL in Slack or Teams.
- Before any sensitive action, add a **Condition** operator that checks a value of your organization: `team_id` for Slack, `channelData.tenant.id` for Teams.
- For an action with an impact, such as an isolation or a block, add an **Ask for decision** operator so that an analyst approves it in Sekoia.io. See [Ask an analyst for a decision](/xdr/features/automate/ask_an_analyst_for_a_decision.md).

## Send the result to the conversation

The first answer only confirms that the playbook started, and the output variables of the **Return** are not sent to the chat tool. To post the result of the playbook, add an action before the **Return**.

=== "Slack"

    Slack sends a `response_url` with each slash command. To answer in the conversation:

    1. Before the **Return**, add the **Request URL** action of the **HTTP** module.
    2. In **url**, enter `{{ node.0.response_url }}`.
    3. In **method**, select `post`.
    4. In **json**, enter the message, for example:

        ```json
        {
          "response_type": "in_channel",
          "text": "203.0.113.10 is now blocked."
        }
        ```

    With `in_channel`, the whole channel sees the message. Without it, only the user who typed the command sees it.

    The `response_url` accepts up to 5 messages within 30 minutes of the command. For a playbook that can last longer, for example when it waits for a decision, post with the `chat.postMessage` method of the Slack API instead, with the token of the Slack app.

=== "Microsoft Teams"

    An outgoing webhook can only answer at once: it cannot post the result of a playbook later. To post in the channel at the end of the playbook:

    1. In Microsoft Teams, create a workflow with the **Workflows** app, starting with the **When a Teams webhook request is received** trigger and posting a message in the channel.
    2. Copy the URL of this workflow.
    3. Before the **Return** of the playbook, add the **Request URL** action of the **HTTP** module.
    4. In **url**, paste the URL of the workflow.
    5. In **method**, select `post`.
    6. In **json**, enter the message that the workflow expects.

!!! warning "Tokens in a playbook"
    The **Request URL** action stores its headers in the playbook. A token that you enter there is visible to every user who can view the playbook.

## Limits

- This article covers Slack slash commands and Microsoft Teams outgoing webhooks. Interactive features, such as Slack buttons or Teams cards with actions, cannot start a playbook.
- Slack expects an answer within 3 seconds, and Teams within 5 seconds. Sekoia.io answers as soon as the run starts, without waiting for the end of the playbook.
- The URL accepts up to 15 accepted calls per minute.
- Sekoia.io does not check the Slack signature or the Teams security token. See [Secure the playbook](#secure-the-playbook).
- The **On-demand** trigger is currently not supported in meta-playbooks.

## Related articles

* [On-demand playbooks](/xdr/features/automate/on_demand_playbooks.md): Overview of on-demand playbooks and of internal and external calls.
* [Create an on-demand playbook](/xdr/features/automate/create_an_on_demand_playbook.md): How to add the On-demand trigger, declare the inputs, and end every path with a Return.
* [Call a playbook from an external tool](/xdr/features/automate/call_a_playbook_from_an_external_tool.md): How to choose the authentication of the URL and read the responses.
* [Ask an analyst for a decision](/xdr/features/automate/ask_an_analyst_for_a_decision.md): How to pause a playbook until an analyst approves an action.
* [Operators](/xdr/features/automate/operators.md): Reference for the operators, including the Condition operator.
