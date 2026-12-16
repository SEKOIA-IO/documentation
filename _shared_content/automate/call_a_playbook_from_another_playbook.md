# Call a playbook from another playbook

The **Call a playbook** operator runs an on-demand playbook as one step of another playbook. The calling playbook passes the inputs, waits for the on-demand playbook to end, and uses the values that its **Return** sends back.

!!! note "Early Access"
    This feature is currently in Early Access and is only available for Beta testers.

## Prerequisites

- A role with the permissions related to playbooks, such as the built-in `Analyst` or `Admin` role.
- An on-demand playbook in the same community: a playbook that starts with the **On-demand** trigger and whose every path ends on a **Return**. See [Create an on-demand playbook](/xdr/features/automate/create_an_on_demand_playbook.md).
- The on-demand playbook is active.

## Add a call to a playbook

To call an on-demand playbook:

1. Open the calling playbook and select the **Workflow** tab.
2. In the module menu, click **Operators**.
3. Click **Call a playbook**.
4. Connect the block after which the call must run.
5. In **Playbook**, select the on-demand playbook. The list shows the on-demand playbooks of the community.
6. Fill in the inputs of the on-demand playbook. You can use values from the previous blocks.
7. Save the playbook.

If the on-demand playbook declares no input, the panel shows "This playbook needs no input".

If the selected playbook does not start with the **On-demand** trigger, the panel shows "This playbook does not start with an "On-demand" trigger: it cannot be called."

> 📸 [SCREENSHOT SUGGESTION: A calling playbook with a Call a playbook block selected, and its panel showing the Playbook select and the input fields of the on-demand playbook. | ALT TEXT: Panel of the Call a playbook operator.]

## Use the returned values

The output variables of the **Return** reached become the results of the **Call a playbook** block. To use one in the next blocks, pick it with the variable picker, or use its key in a Jinja expression such as `{{ node.4.case_id }}`, where `4` is the ID of the **Call a playbook** block and `case_id` the key of an output variable.

When the paths of the on-demand playbook end on different **Return** blocks, the next blocks only get the output variables of the **Return** reached.

## How a call runs

When the run reaches the **Call a playbook** block:

1. Sekoia.io checks the values against the inputs of the on-demand playbook, then starts a run of the on-demand playbook.
2. The calling run waits. The run of the on-demand playbook appears in the **Runs** tab of the on-demand playbook.
3. The first **Return** reached ends the call. Its output variables become the results of the **Call a playbook** block.
4. The calling run continues with the next block.

If the values do not match the inputs, or if the run of the on-demand playbook fails, the **Call a playbook** block is in error.

## Rules and limits

- A playbook can only call an on-demand playbook of its own community.
- An on-demand playbook can call another on-demand playbook. A playbook cannot call itself, directly or through other playbooks: such a playbook cannot be saved.
- To activate a calling playbook, the on-demand playbooks it calls must be active. If you deactivate or delete an on-demand playbook later, the calls to it fail.
- Every active playbook that uses the configuration of the on-demand playbook starts on each call. Keep one configuration per on-demand playbook.
- The **Call a playbook** block has no timeout of its own. The calling run, including the time spent waiting for the on-demand playbook, stays within the maximum duration of a run.

## Related articles

* [On-demand playbooks](/xdr/features/automate/on_demand_playbooks.md): Overview of on-demand playbooks and of internal and external calls.
* [Create an on-demand playbook](/xdr/features/automate/create_an_on_demand_playbook.md): How to add the On-demand trigger, declare the inputs, and end every path with a Return.
* [Operators](/xdr/features/automate/operators.md): Reference for the operators, including Call a playbook and Return.
* [Ask an analyst for a decision](/xdr/features/automate/ask_an_analyst_for_a_decision.md): How to pause a run until an analyst chooses what happens next.
