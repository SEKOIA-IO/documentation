---
title: Workspace and communities
keywords:
  - workspace
  - community
  - multi-tenant
  - single-tenant
  - mssp
  - organization
  - hierarchy
  - environment
audience: all
module: all
type: concept
description: >-
  A workspace is your organization's top-level Sekoia environment. Communities
  are subdivisions within a workspace that allow separate configurations for
  different teams or clients.
---

# Workspace and communities

A workspace is the top-level environment in Sekoia that contains all your organization's data, users, and configurations. Communities are subdivisions within a workspace that allow different teams or client organizations to operate with their own settings and data.

Understanding the relationship between workspaces and communities helps you know where to configure things and how to navigate between environments.

## Workspace

A workspace is your organization's dedicated Sekoia environment. It is the root container for all communities, users, and global settings.

At the workspace level, you manage:

* User access and authentication (SSO, security policies)
* Subscription and licensing
* Workspace-wide roles and permissions
* Community creation and structure

You access your workspace by logging into Sekoia. If your account belongs to multiple workspaces (for example, if you work with several organizations), you can switch between them from the navigation menu.

## Community

A community is an operational subdivision within a workspace. Communities let you separate detection data, intakes, alerts, playbooks, and configurations between different organizational units, clients, or environments.

A community can:

* Run independently with its own intakes, rules, and alerts
* Inherit configuration from the parent workspace
* Have its own users with community-specific role assignments

Most day-to-day security operations in Sekoia happen at the community level. When you create an alert filter, activate a detection rule, or configure an intake, you do it within a community.

## Single-tenant vs multi-tenant mode

Multi-tenancy is included in Defend Prime. See the [Defend plan comparison](subscription/understand_your_subscription.md#defend-plan-comparison).

The way you use communities depends on your organization's structure.

| Mode              | Structure                               | Typical use case                                                       |
| ----------------- | --------------------------------------- | ---------------------------------------------------------------------- |
| **Single-tenant** | One workspace with one community        | Direct customers running their own security operations                 |
| **Multi-tenant**  | One workspace with multiple communities | MSSPs managing several client environments from a single pane of glass |

In single-tenant mode, the workspace and the community effectively represent the same environment. The distinction is administrative.

In multi-tenant mode, each community represents a separate client or business unit. Workspace administrators can view and manage all communities from a centralized panel, including subscriptions, user access, and alert volumes.

{% hint style="info" %}
**Community switcher**

In multi-tenant workspaces, a **Communities** button appears in the breadcrumb at the top of the page. Use it to filter the platform based on a specific community or select multiple communities to view aggregated data for all of them.
{% endhint %}

## What you configure at each level

| Level         | Examples of what you configure                                                             |
| ------------- | ------------------------------------------------------------------------------------------ |
| **Workspace** | SSO provider, workspace security policies, inactive account rules, subscription management |
| **Community** | Intakes, detection rules, alerts, playbooks, notifications, API keys, entities             |

If you are not sure whether a setting belongs to the workspace or the community, check the **Settings** menu. Workspace-level settings appear at the top of the listing (**Workspace** label), and community-level settings appear just below it (**Communities you manage** label).

## Switching between workspaces and communities

To switch to a different workspace, click your current workspace name at the top of the navigation menu and select another workspace from the dropdown.

To filter on a specific community in a multi-tenant workspace, click the **Communities** button in the breadcrumb at the top of the page and select the community (or communities) you want to access.

## Related links

* [Navigate the platform](navigate_the_platform.md): How to use the Sekoia interface, including the workspace and community switcher.
* [Workspace setup overview](admin/workspace_setup_overview.md): Step-by-step guide for administrators to configure a new workspace.
* [Roles and permissions](admin/users-and-roles/roles_and_permissions.md): How access is controlled at the workspace and community level.
* [Invite users](admin/users-and-roles/invite_users.md): How to add users to a workspace or community.
