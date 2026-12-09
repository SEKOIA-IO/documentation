# Connector

A connector collects raw events from an external service and ingests them into Sekoia. It does not start a playbook run, unlike a playbook trigger.

A connector is implemented with Python code based on the Sekoia automation SDK and registered in the module entrypoint.

## Python code

Create a Python class that inherits from [`Connector`](https://github.com/SEKOIA-IO/sekoia-automation-sdk/blob/main/sekoia_automation/connector.py) in the `sekoia-automation-sdk` package.

The class must implement `run`. Use the `self.running` property to keep collecting events until Sekoia stops the connector. Send collected events to Sekoia with `push_events_to_intakes`.

Pass the collected events as the `events` argument. Each event must use the format expected by the intake associated with the connector.

```python
import json
import time

import requests
from sekoia_automation.connector import Connector


class TesthttpConnector(Connector):
    def run(self):
        self.log(message="Start fetching events", level="info")

        while self.running:
            response = requests.get("https://example.com/events")
            response.raise_for_status()

            events = [json.dumps(event) for event in response.json()]
            if events:
                self.push_events_to_intakes(events=events)

            time.sleep(60)
```

!!! note "Connector behavior"
    A connector collects and forwards events. Use a [trigger](/integration/develop_integration/automation/trigger.md) when the component must start a playbook run by calling `send_event`.

## Entrypoint registration

Declare the connector in `main.py` at the root of the module. Import the connector class and register it with the command name used to run the connector.

```python
from testhttp_modules import TesthttpModule
from testhttp_modules.connector import TesthttpConnector


if __name__ == "__main__":
    module = TesthttpModule()
    module.register(TesthttpConnector, "TesthttpConnector")
    module.run()
```

## Related articles

[Automation modules](/integration/develop_integration/automation/overview.md): Overview of module structure and automation components.

[Module](/integration/develop_integration/automation/module.md): Reference for the files and entrypoint in an automation module.

[Create a module](/integration/develop_integration/automation/create_a_module.md): How to create a module with an action, connector, or trigger.

[Integrations](/xdr/features/collect/integrations_hub.md): Overview of integrations and custom connectors.
