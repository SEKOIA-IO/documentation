uuid: bf9b4d59-b31d-5778-82d9-d7b7663343e1
name: Microsoft 365 User-Reported Emails
type: intake

## Overview

When a user reports a suspicious email in Outlook, Microsoft 365 can send a copy to an Exchange Online reporting mailbox. The **Fetch user-reported emails** connector reads that mailbox through Microsoft Graph and extracts the original email attached to each report as an EML or MSG file.

In Sekoia, analysts can see who submitted the report, inspect the original sender and subject, and review available authentication results, URLs and attachment metadata. Each extracted original produces a separate event. If the connector cannot extract an original, it still records the submission and its extraction status.

| Integration | Details |
| --- | --- |
| Vendor | Microsoft |
| Supported environment | Exchange Online |
| Collection method | Microsoft Graph API |
| Supported feature | User-reported emails in Outlook |

## Prerequisites

- An Exchange Online reporting mailbox in your Microsoft 365 organization
- Access to configure user reporting in Microsoft Defender, register an application in Microsoft Entra ID and authorize mailbox access
- Permission to create an intake in the target Sekoia community

The connector processes messages in the selected folder, including messages sent directly to it. Use a dedicated folder for reports. Events may contain sensitive email data, so review who can access them in Sekoia.

## Configure Microsoft 365

### Route reports to the mailbox

1. Review Microsoft's [reporting mailbox requirements](https://learn.microsoft.com/en-us/defender-office-365/submissions-user-reported-messages-custom-mailbox#configuration-requirements-for-the-reporting-mailbox), including the SecOps mailbox and data loss prevention settings.
2. Open [User reported settings](https://security.microsoft.com/securitysettings/userSubmission) in Microsoft Defender.
3. Enable reporting in Outlook and select the built-in report button if you use Microsoft's reporting tool.
4. Under **Send reported items to**, select **My reporting mailbox only** or **Microsoft and my reporting mailbox**, according to your organization's policy.
5. Select the reporting mailbox.
6. Save the settings.

If you select **Microsoft only**, the connector receives no copy of the report.

### Register an application

1. In the [Microsoft Entra admin center](https://entra.microsoft.com/), go to **App registrations**.
2. Click **New registration**.
3. Enter a name for the application.
4. Select **Accounts in this organizational directory only**.
5. Click **Register**.
6. On the **Overview** page, copy the **Directory (tenant) ID** and **Application (client) ID**.
7. Go to **Certificates & secrets**.
8. Create a client secret and store its **Value** securely. You need the value to configure the Sekoia account.

### Grant access to the reporting mailbox

For read-only collection, the application only needs access to the reporting mailbox. Choose the permission that matches your configuration.

!!! warning "Choose one authorization model"
    Exchange roles and Microsoft Entra grants are additive. A tenant-wide Graph grant keeps its full scope even when you restrict an Exchange role to one mailbox. The connector's folder setting only controls which messages it collects.

| Connector behavior | Exchange Online application role | Microsoft Graph application permission |
| --- | --- | --- |
| Collect reports and extract attached emails (default) | `Application Mail.Read` | `Mail.Read` |
| Also mark reports as read | `Application Mail.ReadWrite` | `Mail.ReadWrite` |

=== "Reporting mailbox only (recommended)"

    Follow Microsoft's [RBAC for Applications in Exchange Online](https://learn.microsoft.com/en-us/exchange/permissions-exo/application-rbac) instructions to restrict access.

    1. Register the application's service principal in Exchange Online.
    2. Define a scope containing only the reporting mailbox.
    3. Assign the corresponding Exchange role to the application within this scope.
    4. Verify that the application can read the reporting mailbox and cannot read a mailbox outside the scope.

=== "Tenant-wide access"

    Use this option only if your organization requires access to all mailboxes.

    1. In the Microsoft Entra app registration, go to **API permissions**.
    2. Click **Add a permission**.
    3. Select **Microsoft Graph**.
    4. Select **Application permissions**.
    5. Add the corresponding Graph permission.
    6. Grant administrator consent for the tenant.

## Create the intake in Sekoia

1. Go to [Intakes](https://app.sekoia.io/operations/intakes).
2. Click **+ Intake**.
3. Select **Microsoft 365 User-Reported Emails**.
4. Enter an intake name and select the entity.
5. Select or create a **Microsoft Outlook** account using the tenant ID, client ID and client secret value from the application registration.
6. In **Fetch user-reported emails**, enter the reporting mailbox's user principal name (UPN) or user ID in **User**. For example, use `reports@contoso.com` if that is the mailbox UPN.
7. Set **Folder** to `inbox` unless reports arrive in a different folder.
8. Review the [connector settings](#connector-settings) and save the intake.

### Connector settings

| Setting | Default | Description |
| --- | --- | --- |
| User | Required | Reporting mailbox UPN or user ID. Use the same mailbox you selected in Microsoft Defender. |
| Folder | `inbox` | Microsoft Graph folder ID or well-known name. For a custom folder, use its ID. Display names and folder paths are unsupported. |
| Offset Hours | 24 | Hours to look back on first collection, from 1 to 2160. Changing this value does not rewind an existing checkpoint. |
| Page Size | 25 | Maximum reports per Graph page, from 1 to 100. The connector fetches additional pages automatically. |
| Polling Interval | 60 | Seconds to wait between polls, from 10 to 3600. |
| Overlap Seconds | 300 | Seconds to recheck for late arrivals, from 0 to 3600. The connector skips previously collected IDs in this window. |
| Mark As Read | Off | After Sekoia acknowledges receipt, the connector attempts to mark the report as read in the reporting mailbox. This requires write access. |

## Verify collection

1. Send a harmless test email with a unique subject to a test user. Ask the user to report that message as phishing in Outlook.
2. Confirm that the report reaches the configured mailbox and folder with the original email attached.
3. In the intake, check **Connector logs** for a processed submission. Open **Events** and look for the original subject in the reporting time window.
4. Verify that `user.email` identifies the sender of the report and `email.from.address` identifies the sender of the original email. For a fully extracted message, `microsoft_outlook.extraction.status` is `complete`.

To find reports across intakes, run this query on the [Events page](https://app.sekoia.io/operations/events).

```text
events
| where event.dataset == 'microsoft_outlook.phishing_report'
| where event.action == 'user_reported_email'
| select timestamp, user.email, email.from.address, email.subject,
         email.message_id, microsoft_outlook.extraction.status
```

## Interpret the events

| Extraction status | Meaning |
| --- | --- |
| `complete` | The connector extracted the original email without reporting an extraction error. |
| `partial` | The connector extracted the original email with incomplete evidence. Check `microsoft_outlook.extraction.errors`. |
| `no_embedded_email` | The report contained no embedded email that the connector could identify. |
| `failed` | Processing failed. Inspect `microsoft_outlook.extraction.errors` for details. |

When enabled, **Microsoft 365 — Reported Email Requires Investigation** matches `complete` and `partial` events with a non-empty original `email.message_id`. Reports with the same original Message-ID and entity can be grouped into an existing open alert. Other events remain searchable.

Use `email.message_id` to correlate the original email with [Office 365 Message Trace (Graph API)](/integration/categories/email/message_trace_graph_api.md) delivery records. Message Trace requires a separate intake. The recipients listed in a reported email alone do not establish delivery.

For [Microsoft Outlook playbook actions](/integration/action_library/microsoft-outlook.md), distinguish the report's Graph item ID (`microsoft_outlook.report.id`) from the original Internet Message-ID (`email.message_id`). To act on a recipient's copy, search the authorized recipient mailbox using the original Internet Message-ID and use the Graph item ID returned for that copy.

## Event samples

In a report with a single original email, the connector records the sender of the report in `from_address` and the original message in `eml_parsed_data`. Compare these values with `user.email` and the `email.*` fields in the transformed event.

{!_shared_content/operations_center/integrations/generated/bf9b4d59-b31d-5778-82d9-d7b7663343e1_sample.md!}

{!_shared_content/integration/detection_section.md!}

{!_shared_content/operations_center/detection/generated/suggested_rules_bf9b4d59-b31d-5778-82d9-d7b7663343e1_do_not_edit_manually.md!}

{!_shared_content/operations_center/integrations/generated/bf9b4d59-b31d-5778-82d9-d7b7663343e1.md!}

## Troubleshooting

### No reports appear in Sekoia

Check the delivery destination in Microsoft Defender, then confirm that the report reached the monitored folder. Check quarantine and mailbox rules if the report is missing. For older reports, check the first collection window. The connector uses the time the reporting mailbox received the report.

### Microsoft Graph rejects the request

Check the reporting mailbox UPN for extra spaces or tabs. Verify the folder ID and the application's effective mailbox permissions. For authentication errors, check the tenant ID, client ID and client secret value and expiration date.

### Reports remain unread after collection

By default, the connector leaves the reports unchanged. If **Mark As Read** is enabled, verify write access. A mailbox update can fail after Sekoia receives the event. Use **Events** to confirm collection.

## Related articles

- [Office 365 Message Trace (Graph API)](/integration/categories/email/message_trace_graph_api.md) for instructions on how to collect delivery records.
- [Microsoft Outlook](/integration/action_library/microsoft-outlook.md) for a reference to the available playbook actions.
