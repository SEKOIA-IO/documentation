# Callable playbooks

A callable playbook starts with the **On-demand** trigger: you build a sequence once and call it from anywhere. Other playbooks call it as a sub-playbook, and the tools of your stack, such as Slack, Microsoft Teams, your ITSM, or your EDR, call it through its URL.

!!! note "Early Access"
    This feature is currently in Early Access and is only available for Beta testers. Sekoia plans to roll out this functionality to all environments soon.

## What callable playbooks are for

Callable playbooks let you write a sequence of steps once and reuse it everywhere. When the sequence changes, you update one playbook instead of each copy.

Common use cases:

| Callable playbook | Called by |
| --- | --- |
| Send a message to the SOC channel in Slack or Microsoft Teams | Every playbook that notifies the team. The channel is configured once, in the callable playbook. |
| Get the context of an alert: rule, urgency, IP addresses, users, hosts | Triage, enrichment, and response playbooks that start on an alert. |
| Block an IP address after an analyst approves it | An analyst who types a slash command in Slack. |
| Open a case from a security incident | A ServiceNow business rule, each time a security incident is created. |

## Building blocks

A callable playbook relies on three blocks:

| Block | Type | Added to | Role |
| --- | --- | --- | --- |
| **On-demand** | Trigger | The callable playbook | Starts the playbook and declares its inputs. Whoever calls the playbook fills them in. |
| **Return** | Operator | The callable playbook | Ends the playbook and defines the values returned to the calling playbook. Every path from the trigger ends on a **Return**. |
| **Call a playbook** | Operator | The calling playbook | Calls a callable playbook with its inputs, waits for it to end, and passes its returned values to the next blocks. |

## Internal and external calls

The **External** option of the **On-demand** trigger sets who can call the playbook. When it is cleared, only other playbooks of the community can call it. When it is selected, any tool that can send an HTTP `POST` request can call it too, through its URL.

| You want to | **External** | Read |
| --- | --- | --- |
| Reuse a sequence in several playbooks | Cleared | [Make a playbook callable](/xdr/features/automate/make_a_playbook_callable.md), then [Call a playbook from another playbook](/xdr/features/automate/call_a_playbook_from_another_playbook.md) |
| Start a playbook from Slack or Microsoft Teams | Selected | [Start a playbook from Slack or Microsoft Teams](/xdr/features/automate/start_a_playbook_from_slack_or_microsoft_teams.md) |
| Start a playbook from an ITSM, an EDR, or a script | Selected | [Make a playbook callable](/xdr/features/automate/make_a_playbook_callable.md), then [Call a playbook from an external tool](/xdr/features/automate/call_a_playbook_from_an_external_tool.md) |
| Start a playbook from other playbooks and from an external tool | Selected | [Make a playbook callable](/xdr/features/automate/make_a_playbook_callable.md). Other playbooks can still call it with **Call a playbook**. |

## Related articles

* [Make a playbook callable](/xdr/features/automate/make_a_playbook_callable.md): How to add the On-demand trigger, declare the inputs, choose internal or external calls, and end every path with a Return.
* [Call a playbook from another playbook](/xdr/features/automate/call_a_playbook_from_another_playbook.md): How to call a callable playbook with the Call a playbook operator and use its returned values.
* [Call a playbook from an external tool](/xdr/features/automate/call_a_playbook_from_an_external_tool.md): How to get the URL of a callable playbook, choose its authentication, and read the responses.
* [Start a playbook from Slack or Microsoft Teams](/xdr/features/automate/start_a_playbook_from_slack_or_microsoft_teams.md): How to start a playbook with a Slack slash command or a Teams outgoing webhook.
* [Triggers](/xdr/features/automate/triggers.md): The types of triggers that start a playbook.
