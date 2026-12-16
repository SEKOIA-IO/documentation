# Call a playbook from another playbook

The **Call a playbook** operator runs a callable playbook as one step of another playbook. The calling playbook passes the inputs, waits for the callable playbook to end, and uses the values that its **Return** sends back.

!!! note "Early Access"
    This feature is currently in Early Access and is only available for Beta testers. Sekoia plans to roll out this functionality to all environments soon.

## Prerequisites

- A role with the permissions related to playbooks, such as the built-in `Analyst` or `Admin` role.
- A callable playbook in the same community: a playbook that starts with the **On-demand** trigger and whose every path ends on a **Return**. See [Make a playbook callable](/xdr/features/automate/make_a_playbook_callable.md).
- The callable playbook is active.

## Add a call to a playbook

To call a callable playbook:

1. Open the calling playbook and select the **Workflow** tab.
2. In the module menu, click **Operators**.
3. Click **Call a playbook**.
4. Connect the block after which the call must run.
5. In **Playbook**, select the callable playbook. The list shows the callable playbooks of the community.
6. Fill in the inputs of the callable playbook. You can use values from the previous blocks.
7. Save the playbook.

If the callable playbook declares no input, the panel shows "This playbook needs no input".

If the selected playbook does not start with the **On-demand** trigger, the panel shows "This playbook does not start with an "On-demand" trigger: it cannot be called."

> 📸 [SCREENSHOT SUGGESTION: A calling playbook with a Call a playbook block selected, and its panel showing the Playbook select and the input fields of the callable playbook. | ALT TEXT: Panel of the Call a playbook operator.]

## Use the returned values

The output variables of the **Return** reached become the results of the **Call a playbook** block. To use one in the next blocks, pick it with the variable picker, or use its key in a Jinja expression such as `{{ node.4.case_id }}`, where `4` is the ID of the **Call a playbook** block and `case_id` the key of an output variable.

When the paths of the callable playbook end on different **Return** blocks, the next blocks only get the output variables of the **Return** reached.

## How a call runs

When the run reaches the **Call a playbook** block:

1. Sekoia.io checks the values against the inputs of the callable playbook, then starts a run of the callable playbook.
2. The calling run waits. The run of the callable playbook appears in the **Runs** tab of the callable playbook.
3. The first **Return** reached ends the call. Its output variables become the results of the **Call a playbook** block.
4. The calling run continues with the next block.

If the values do not match the inputs, or if the run of the callable playbook fails, the **Call a playbook** block is in error.

## Rules and limits

- A playbook can only call a callable playbook of its own community.
- A callable playbook can call another callable playbook. A playbook cannot call itself, directly or through other playbooks: such a playbook cannot be saved.
- To activate a calling playbook, the callable playbooks it calls must be active. If you deactivate or delete a callable playbook later, the calls to it fail.
- Every active playbook that uses the configuration of the callable playbook starts on each call. Keep one configuration per callable playbook.
- The **Call a playbook** block has no timeout of its own. The calling run, including the time spent waiting for the callable playbook, stays within the maximum duration of a run.

## Related articles

* [Callable playbooks](/xdr/features/automate/callable_playbooks.md): What callable playbooks are, and when to use internal or external calls.
* [Make a playbook callable](/xdr/features/automate/make_a_playbook_callable.md): How to add the On-demand trigger, declare the inputs, and end every path with a Return.
* [Operators](/xdr/features/automate/operators.md): The operators available in a playbook, including Call a playbook and Return.
* [Ask an analyst for a decision](/xdr/features/automate/ask_an_analyst_for_a_decision.md): How to pause a run until an analyst chooses what happens next.
