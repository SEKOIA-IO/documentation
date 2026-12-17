# Call a playbook from an external tool

When the **External** option of its **On-demand** trigger is selected, an on-demand playbook has its own URL. Any tool that can send an HTTP `POST` request, such as an ITSM, an EDR, a chat tool, or a script, starts the playbook by calling this URL with the inputs in the body of the request.

!!! note "Early Access"
    This feature is currently in Early Access and is only available for Beta testers.

## Use cases

Call a playbook from an external tool when a tool outside Sekoia.io must start a playbook and no integration provides a trigger for it.

| Source | Example |
| --- | --- |
| Chat tool | A Slack slash command or a Microsoft Teams outgoing webhook asks Sekoia.io for the status of a case, or adds an indicator to an IOC collection. |
| ITSM | A ServiceNow business rule opens a Sekoia.io case when a security incident is created. |
| EDR or another security tool | A tool sends its detections to a playbook that enriches them and opens a case. |
| In-house tool | A script or a scheduler of your information system starts an enrichment or a response playbook with its own data. |

## Prerequisites

- A role with the permissions related to playbooks, such as the built-in `Analyst` or `Admin` role. Only users who can edit playbooks can copy the URL with its token.
- An on-demand playbook with the **External** option selected. See [Create an on-demand playbook](/xdr/features/automate/create_an_on_demand_playbook.md).
- A tool that can send HTTP `POST` requests with a JSON or form-urlencoded body.

## Get the URL of the playbook

When **External** is selected, the panel of the **On-demand** trigger displays:

- **Webhook URL**: the URL to call. The field shows `<token>` in place of the token. To copy the URL with its token, click the copy button next to the field.
- **cURL command**: expand it to see a ready-to-run command, with the token and an example of the inputs. To copy it, click its copy button.

The URL has the following format:

```text
https://<your Sekoia.io URL>/api/v1/symphony/webhooks/<configuration ID>/trigger?token=<token>
```

!!! warning "Keep the URL secret"
    Anyone who has the URL with its token can start the playbook. Do not paste it in a chat channel, a ticket, or a code repository.

Sekoia.io generates the token, and you cannot choose it. If the URL leaks, create a new configuration in the trigger, then update the URL in your tools. The previous URL then starts nothing.

## Choose the authentication

The authentication protects the URL. To change it, expand **Advanced**, then select an **Authentication**:

| Authentication | How the caller authenticates | Use it for |
| --- | --- | --- |
| **URL** (default) | The URL carries the token that Sekoia.io generated, in its `token` parameter. | Tools that cannot send a custom header: Slack, Microsoft Teams, Mattermost, and most SaaS webhooks. |
| **Header** | The caller sends a header that you name, with a secret value. | Tools that can add a header to their requests, such as an ITSM or a script. |
| **Basic** | The caller sends a user name and a password with HTTP Basic authentication. | Tools that only support HTTP Basic authentication. |
| **JWT** | The caller sends a JSON Web Token in the `Authorization: Bearer <token>` header. Sekoia.io checks its signature with the algorithm and the key you set, and can check its audience and its issuer. | Tools that sign their requests with a JSON Web Token. |

With **Header**, **Basic**, or **JWT**, the URL has no `token` parameter, and a call that sends one is refused with the `403` status code.

Sekoia.io never displays a secret again once it is saved. For these authentications, the cURL command shows placeholders such as `<value>` or `<password>` instead of the secrets.

!!! warning "Changing the authentication"
    The new authentication applies as soon as it is saved: tools that use the previous one are refused at once.

## Send a request

To start the playbook, send a `POST` request to the URL, with the inputs in the body and the content type of the configuration. Every accepted call starts a real run: there is no test mode.

??? example "Call with cURL"
    ```bash
    curl -X POST 'https://<your Sekoia.io URL>/api/v1/symphony/webhooks/<configuration ID>/trigger?token=<token>' \
      -H 'Content-Type: application/json' \
      -d '{"number": "INC0010023", "short_description": "Phishing reported", "priority": "2"}'
    ```

The body is checked against the inputs of the trigger:

- When the trigger declares inputs, a body that does not match them is refused with the `400` status code.
- When the trigger declares no input, any body is accepted.
- If the body is not a JSON object, such as a list, the playbook receives it in a `payload` field.
- A form-urlencoded body becomes an object with one text value for each field of the form. When a field appears several times, the playbook receives its first value.

??? example "Form-urlencoded body"
    The body `text=203.0.113.7&user_name=jane` reaches the playbook as the following object. The next blocks read its fields with expressions such as `{{ node.0.text }}`, where `0` is the ID of the trigger block.

    ```json
    {
      "text": "203.0.113.7",
      "user_name": "jane"
    }
    ```

!!! note "Body only"
    Only the body reaches the playbook. The query string and the headers of the request are not available to the next blocks.

## Responses

Sekoia.io answers as soon as the run starts, without waiting for the end of the playbook. The output variables of the **Return** are not sent back.

| Status code | Meaning |
| --- | --- |
| `200` | The call is accepted. The response lists the runs started, with a link to each run. |
| `400` | The body does not match the inputs of the trigger. |
| `401` | The authentication failed, for example a missing or wrong token. |
| `403` | The URL carries a `token` parameter, but the configuration uses another authentication. |
| `404` | The configuration does not exist, or its **External** option is cleared. |
| `405` | The method is not `POST`. |
| `409` | No active playbook uses this configuration, so no run started. |
| `413` | The body is larger than 1 MiB. |
| `415` | The content type of the request is not the one of the configuration. |
| `429` | The URL received too many calls. Retry after the delay given in the `Retry-After` header. |

??? example "Response to an accepted call"
    ```json
    {
      "event": { "number": "INC0010023", "short_description": "Phishing reported", "priority": "2" },
      "playbook_runs": [
        {
          "uuid": "4f8a1c2e-...",
          "playbook_uuid": "9b7d3e10-...",
          "playbook_name": "Open a case from a ServiceNow security incident",
          "app_url": "https://<your Sekoia.io URL>/playbooks/9b7d3e10-...?tab=runs&run_uuid=4f8a1c2e-...",
          "api_url": "https://<your Sekoia.io URL>/api/v1/symphony/playbook-runs/4f8a1c2e-..."
        }
      ]
    }
    ```

## Chat tools

Sekoia.io recognizes calls from Slack, Microsoft Teams, and Mattermost, and answers in the format of each tool:

| Tool | Content type to select | Answer displayed in the tool |
| --- | --- | --- |
| Slack (slash command) | `application/x-www-form-urlencoded` | A message with the names of the playbooks started. |
| Microsoft Teams (outgoing webhook) | `application/json` | An Adaptive Card with the names of the playbooks started. |
| Mattermost | `application/json` or `application/x-www-form-urlencoded` | A message with the names of the playbooks started. |

For the step-by-step configuration in Slack and Microsoft Teams, see [Start a playbook from Slack or Microsoft Teams](/xdr/features/automate/start_a_playbook_from_slack_or_microsoft_teams.md).

## Limits

- The URL accepts `POST` requests only, with a JSON or a form-urlencoded body of up to 1 MiB.
- The URL accepts up to 15 accepted calls per minute. Beyond this limit, Sekoia.io answers with the `429` status code. Refused calls do not count.
- Every active playbook that uses the configuration starts on each call. A duplicated playbook keeps the configuration of the original playbook: select a new configuration in the copy.
- When you deactivate or delete the last playbook that uses the configuration, the URL answers with the `409` status code.
- A playbook template does not carry the configuration of its trigger. When you start from a template, create the configuration again and copy the inputs described in the template.
- The **On-demand** trigger is currently not supported in meta-playbooks.

## Related articles

* [On-demand playbooks](/xdr/features/automate/on_demand_playbooks.md): Overview of on-demand playbooks and of internal and external calls.
* [Create an on-demand playbook](/xdr/features/automate/create_an_on_demand_playbook.md): How to add the On-demand trigger, declare the inputs, and select the External option.
* [Start a playbook from Slack or Microsoft Teams](/xdr/features/automate/start_a_playbook_from_slack_or_microsoft_teams.md): How to start a playbook with a Slack slash command or a Teams outgoing webhook.
* [Debug playbooks](/xdr/features/automate/debug-playbooks.md): How to investigate failed runs and trigger errors.
