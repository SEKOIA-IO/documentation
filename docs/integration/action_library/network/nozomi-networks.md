---
uuid: fca9d3d3-a252-467b-8735-0fd0ff17e07f
name: "Nozomi Networks"
type: playbook
description: "Nozomi Networks is a leader in industrial cybersecurity and operational visibility, specializing in protecting critical infrastructure and IoT environments. Their innovative solutions offer real-time threat detection, monitoring, and response, ensuring the security and resilience of operational technology (OT) systems. With a focus on enhancing safety and operational efficiency, Nozomi empowers organizations to safeguard their assets in an increasingly connected world."
---

# Nozomi Networks

<img src="../../.gitbook/assets/library/nozomi-networks.png" alt="Nozomi Networks" width="150" align="right">

## Configuration

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `key_name` | `string` | Name of the Nozomi Networks API key, created in the console of the Vantage, Guardian or CMC instance set in the base URL |
| `key_token` | `string` | Token of the Nozomi Networks API key |
| `base_url` | `string` | Base URL of the Nozomi Networks instance: Vantage for the Vantage intake, Guardian or CMC for the Nozomi Devices asset connector |
| `verify_certificate` | `boolean` | Verify the TLS certificate of the Guardian or CMC. Disable it only for a self-signed certificate |

## Actions

### Synchronize Nozomi assets with Sekoia.io

Run one fetch cycle of the Nozomi Networks device asset connector as an action. Reads devices from a Guardian or CMC and pushes them as assets to the matching asset connector configuration in Sekoia.io. Designed to run on an on-premise runner so the Guardian or CMC is never exposed to Sekoia.io.

**Arguments**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `asset_connector_uuid` | `string` | UUID of the asset connector configuration to push the assets to, and that owns the checkpoint and the logs |
| `connector_configuration_token` | `string` | Token used to send the connector logs to Sekoia.io |
| `sekoia_base_url` | `string` | Base URL of the Sekoia.io API of your region |
| `sekoia_api_key` | `string` | API key allowed to push assets to the asset connector |
| `batch_size` | `integer` | Number of assets to send in each batch to Sekoia.io |


**Outputs**

| Name      |  Type   |  Description  |
| --------- | ------- | --------------------------- |
| `fetched` | `integer` | Number of assets fetched from Nozomi Networks during the cycle |
| `pushed_batches` | `integer` | Number of asset batches successfully pushed to Sekoia.io |
| `failed_batches` | `integer` | Number of asset batches that could not be pushed to Sekoia.io. The cycle stops at the first failure, the run ends in error and the next scheduled run resumes from the last pushed batch |
| `has_more` | `boolean` | Whether the cycle was stopped (time limit or stop) after pushing at least one batch, so the action should run again to resume from the last pushed batch |


## Extra

Module **`Nozomi Networks` v1.3.1**