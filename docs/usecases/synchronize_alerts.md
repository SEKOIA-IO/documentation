# Synchronize alerts with an external tool

This use case describes how to automatically push new Alerts in an external security tool such as SIRP, SOAR or EDR etc. The playbook starts when an alert is created, retrieves the alert information, and sends selected fields to the external tool with an HTTP request.

## When an alert must reach the team that acts on it

Your SOC investigates in Sekoia, but another team works in an EDR, SOAR, ITSM, or case management platform. If analysts copy every alert manually, important context arrives late and the two systems can drift apart.

## Do it in Sekoia

Use the **Alert Created** trigger to start a playbook, **Get Alert** to retrieve the alert metadata, and **Request URL** to send selected fields to the external endpoint. The detailed example below also shows how to validate the run and test the same pattern with a Sekoia custom format intake.

## Before you start

- A Sekoia XDR licence
- The user that configures the Playbook should have a Role that contains:
	* The SYMPHONY permissions
- An API Key with a Role that contains at least the following permission:
	* View alerts

> To create your API Key, follow this [documentation](https://docs.sekoia.com/getting-started/manage_api_keys).

## Create the playbook

First create a new playbook by following those steps:

- **Go to** the [Playbook page](https://app.sekoia.io/operations/playbooks)
- **Click** on `+ PLAYBOOK`
- If multi-tenant is available, **select** the Community where the Playbook should be executed
- **Select** the option `Create a playbook from scratch`
- **Select** the block `Alert Created`

> The Playbook will automatically be executed when a new alert is created in Sekoia.

## Configure the playbook

1. Configure the `Alert Created` block

- On the right panel, under the Module Configuration section, click on `+ Create new configuration`
- Complete the form with the following information:
	* **Name**: ReadAlertContent
	* **Api_key**: TO BE REPLACED BY YOUR Sekoia API KEY
	* **Base_url**: `https://api.sekoia.io`
- Click on the `Save` button

2. Get Alert information

- On the left panel, **search for** the `Get Alert` block
- **Drag and drop** it underneath the `Alert Created` block
- On the right panel, select the **ReadAlertContent** configuration previously created
- Select the `Alert Created` block and click on `alert_uuid` **copy** icon
- Select the `Get Alert` block and **paste** the content in the Configuration section, on the `uuid` cell
- Link the trigger `Alert Created` to the action module `Get Alert`

3. Make HTTP Requests

- On the left panel, **search for** the `Request URL` block
- **Drag and drop** it underneath the `Get Alert` block
- On the right panel, **complete the form** with the following information:

	* **JSON**: `{"alert_short_id":"{{ node.0['alert_uuid'] }}", "rule_name":"{{ node.1['rule']['name'] }}","rule_severity":"{{ node.1['rule']['severity'] }}","description":"This is a description"}`
	* **Method**: `post`
	* **URL**: `YOUR_PRODUCT_EXTERNAL_URL`
	* **Headers**: `{"Authorization": "Bearer YOUR_EXTERNAL_PRODUCT_API_KEY_NOT_THE_SEKOIAIO_ONE"}`

{% hint style="info" %}
**Additional information**

Please replace the headers by following your third party product documentation.
{% endhint %}

Your playbook should look like the following:

![Playbook Use Case](assets/operation_center/playbooks/playbook_usecase_request_url.PNG)

## Activate the playbook

- **Save** your Playbook by clicking on the `SAVE` button on the center of the page
- **Activate** your Playbook by toggling the value from `Off` to `On`, on the top right of the page

## Review playbook runs

- On the top right of the page, **click** on `Runs`
- **Confirm** the displayed `Status` is `Succeeded`
- If you click on a run from the history, you will be redirected to the Graph page. Then you will be able to see the results of each block by clicking on it, as of the following picture:

![Playbook History](assets/operation_center/playbooks/playbook_history.PNG)

## Test the workflow with a Sekoia intake

To highlight this specific example, we tested to send a message with alert metadata to a simple [Custom format Intake](https://docs.sekoia.com/integrations/develop_integration/formats/create_a_format) of Sekoia made for this occasion on a personal Community.
With the same playbook logic, we only changed the `Request URL` block configuration parameters as following:
* **JSON**:
```json
{"json":"'{\"alert_short_id\":\"{{ node.0['alert_uuid'] }}\", \"rule_name\":\"{{ node.1['rule']['name'] }}\",\"rule_severity\":\"{{ node.1['rule']['severity'] }}\",\"description\":\"An HTTP request was made from a Sekoia playbook\"}'",
"intake_key":"MYINTAKEKEY"}
```
* **Method**: `post`
* **URL**: `https://intake.sekoia.io`

{% hint style="info" %}
**Additional information**

Those configuration parameters were filled-in by following this [documentation](https://docs.sekoia.com/sekoia-solutions/defend/automate/library/http#request-url).
{% endhint %}

The result is an event received on Sekoia in a dedicated Intake, with the content of the POST request that was mapped in the relevant ECS fields (thanks to the Custom Format) mandatory to display a SMART Description.

![Display the Request](assets/operation_center/playbooks/request_display.PNG)

## Result

Each new alert in Sekoia now starts the playbook, which sends the selected alert metadata to your external tool. You can check each execution and the result of each block in the playbook runs.

## Related articles

- [Triggers](https://docs.sekoia.com/sekoia-solutions/defend/automate/triggers): Reference for playbook triggers, including **Alert Created**.
- [HTTP](https://docs.sekoia.com/sekoia-solutions/defend/automate/library/http#request-url): Reference for the **Request URL** action.
- [Build playbooks](https://docs.sekoia.com/sekoia-solutions/defend/automate/build_playbooks): How to create, configure, and activate a playbook.
- [Manage API keys](https://docs.sekoia.com/getting-started/admin/manage_api_keys): How to create the API key used by the playbook.
- [Create a format](https://docs.sekoia.com/integrations/develop_integration/formats/create_a_format): How to create the custom format intake used to test the workflow.
