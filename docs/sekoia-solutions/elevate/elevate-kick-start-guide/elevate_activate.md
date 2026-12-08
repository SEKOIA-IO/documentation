# Activate Elevate

This article explains how to enable Elevate investigation agent on your workspace so it automatically analyzes all incoming alerts.

## Prerequisites

* Your Sekoia plan includes Sekoia Elevate module. To verify, navigate to **Settings > Subscriptions** and confirm that an Elevate entry appears alongside your current plan.
* You have administrator-level access to the workspace.

## Activate the agent

The Elevate investigation agent is available as soon as the Elevate add-on is enabled on your workspace. The agent is disabled by default so you control when quota consumption begins.

{% hint style="warning" %}
**Run consumption starts immediately**

Enabling the agent triggers analysis of all new incoming alerts across all communities in the workspace. Each analysis consumes one run from your monthly run pack. Review your run pack before activating.
{% endhint %}

To activate the agent:

1. Navigate to **Settings > AI agents**.
2. Select **Alert/Case Investigation** agent under the **Workspace** section.
3. Select the **Settings** tab.
4. Toggle **Auto-analyze alerts** to enabled.

![AI agent settings panel with the Auto-analyze alerts toggle enabled](../../.gitbook/assets/auto-analyze-enabled.png)

Once enabled, the agent analyzes every new alert that arrives across all communities in the workspace.

## Add agent instructions

The **Instructions** field lets you provide contextual guidance the agent takes into account when analyzing alerts. Use it to describe environment-specific context, known legitimate behaviors, or investigation priorities specific to your organization.

For step-by-step configuration and examples, see [Add custom instructions for an Elevate agent](../tune-elevate-agents/elevate_custom_instructions.md) and [Write effective instructions for Elevate](../tune-elevate-agents/elevate_instructions_best_practices.md).

## Result

New incoming alerts are automatically analyzed by the Elevate agent. The **Verdict** column in the alert list updates as each investigation completes.

## Related articles

* [Add custom instructions for an Elevate agent](../tune-elevate-agents/elevate_custom_instructions.md): How to give the agent environment-specific context.
* [Scope auto-analysis with filters](../manage-elevate/elevate_rule_filter.md): How to limit which alerts Elevate analyzes by rule, effort level, severity or urgency.
* [Override Elevate settings for a community](../manage-elevate/elevate_community_override.md): How to enable or disable Elevate independently for a specific community.
* [Manage your Elevate runs](../manage-elevate/elevate_quota.md): How to monitor and optimize your monthly run pack.
