# How to forward logs to Sekoia.io using Syslog

## Overview

To push your events to Sekoia.io, you can use also use the syslog protocol.

Before processing, you have to:

- Connect to [Sekoia.io SOC Platform with a Defend Plan](https://app.sekoia.io/intakes)
- Add an Intake to the relevant Entity
- Keep trace of the automatically generated Intake key

{% include "../../.gitbook/includes/integration-forwarder_configuration.md" %}