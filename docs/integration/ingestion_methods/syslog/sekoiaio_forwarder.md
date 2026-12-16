# Configure the Sekoia.io Forwarder

The Sekoia.io Forwarder is a Docker-based collector that receives events from multiple sources and forwards them to the matching Sekoia intake. It maps each listening port to an intake key, so each technology normally requires its own port.

!!! warning "Use a distinct port for each intake"

    Configure every technology to send its logs to a distinct forwarder port. The forwarder uses the port-to-intake mapping to route events correctly. If several technologies must use the same port, follow [Route multiple technologies through one port](/integration/ingestion_methods/syslog/route_multiple_technologies_through_one_port.md).

## Prerequisites

Before you deploy the forwarder, prepare the following:

- An x86-64 Linux host.
- Docker Engine with Docker Compose support.
- An intake key for each technology that you want to collect.
- Inbound TCP or UDP traffic from your log sources to the ports exposed by the forwarder.
- Outbound TCP traffic from the forwarder host to the Sekoia regional endpoint on port `10514`, and to `relp.intake.sekoia.io` on port `11514` for intakes that send events with RELP (FRA1 only).

### Select the host size

Use the following recommendations as a starting point. Actual resource requirements depend on your event volume and message size.

| Number of assets | vCPUs | RAM (GB) | Disk size (GB) | `MEMORY_MESSAGES` | `DISK_SPACE` |
| --- | ---: | ---: | ---: | ---: | --- |
| 1,000 | 2 | 4 | 200 | 2,000,000 | 180g |
| 10,000 | 4 | 8 | 1,000 | 5,000,000 | 980g |
| 50,000 | 6 | 16 | 5,000 | 12,000,000 | 4,980g |

Disk type does not affect forwarder throughput. An SSD can reduce recovery time when the forwarder catches up with messages stored in the disk queue.

### Select the regional endpoint

Set the `REGION` environment variable to the region that hosts your Sekoia environment.

| Region | Syslog host and port | RELP host and port |
| --- | --- | --- |
| FRA1 | `intake.sekoia.io:10514` | `relp.intake.sekoia.io:11514` |
| FRA2 | `intake.fra2.sekoia.io:10514` | Not available |
| MCO1 | `intake.mco1.sekoia.io:10514` | Not available |
| UAE1 | `intake.uae1.sekoia.io:10514` | Not available |
| USA1 | `intake.usa1.sekoia.io:10514` | Not available |
| SGP1 | `intake.sgp1.sekoia.io:10514` | Not available |

RELP output is only available in FRA1. In the other regions, keep `RELP_OUTPUT` unset and leave `relp_output` out of `intakes.yaml`: the forwarder would otherwise keep the events in its queues.

## Install Docker Engine

The following commands install Docker Engine from Docker's official Debian repository. For another Linux distribution, follow the [official Docker Engine installation instructions](https://docs.docker.com/engine/install/).

1. Remove conflicting packages:

    ````bash
    sudo apt-get remove docker docker-engine docker.io containerd runc
    ````

2. Update the package index and install the repository dependencies:

    ````bash
    sudo apt-get update
    sudo apt-get install ca-certificates curl gnupg lsb-release
    ````

3. Add Docker's GPG key:

    ````bash
    sudo mkdir -m 0755 -p /etc/apt/keyrings
    curl -fsSL https://download.docker.com/linux/debian/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
    ````

4. Add the Docker repository:

    ````bash
    echo \
         "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/$(lsb_release -is) \
         $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
    ````

5. Install Docker Engine and Docker Compose:

    ````bash
    sudo apt-get update
    sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
    ````

6. Verify the installation:

    ````bash
    sudo docker run hello-world
    ````

## Deploy the forwarder

### Create the working directory

Create a directory for the forwarder configuration and move into it.

````bash
mkdir sekoiaio-concentrator && cd sekoiaio-concentrator
````

Create the two configuration files used by the deployment.

````bash
touch docker-compose.yml intakes.yaml
````

### Configure `intakes.yaml`

The `intakes.yaml` file maps a listening port to an intake key. Add one entry for each technology.

| Field | Description |
| --- | --- |
| `name` | A label for the intake. Sekoia does not use this value for routing. |
| `protocol` | `tcp`, `udp`, or `tls`. |
| `port` | The port on which the forwarder listens for this technology. |
| `intake_key` | The key associated with the Sekoia intake. |
| `debug` | Optional. Set to `True` to print received and forwarded messages for this intake. |
| `queue_size` | Optional. Sets a custom in-memory queue size for this intake. |
| `relp_output` | Optional. Set to `true` to send the events of this intake with RELP over TLS, or `false` to send them with syslog over TLS. Defaults to the `RELP_OUTPUT` environment variable. |
| `relp_window_size` | Optional. Maximum number of RELP messages sent before the forwarder waits for an acknowledgment. Defaults to `1024`. |
| `relp_sessions` | Optional. Maximum number of RELP sessions the intake opens in parallel to drain a backlog. Defaults to `8`. |
| `stats` | Optional. Set to `True` on a dedicated entry to send the forwarder health metrics. See [Monitor the Sekoia.io Forwarder](/integration/ingestion_methods/syslog/monitor_the_sekoiaio_forwarder.md). |

The following example configures three technologies:

````yaml
---
intakes:
  - name: Techno1
    protocol: tcp
    port: 20516
    intake_key: INTAKE_KEY_FOR_TECHNO_1
  - name: Techno2
    protocol: udp
    port: 20517
    intake_key: INTAKE_KEY_FOR_TECHNO_2
  - name: Techno3
    protocol: tcp
    port: 20518
    intake_key: INTAKE_KEY_FOR_TECHNO_3
````

By default, the forwarder divides `MEMORY_MESSAGES` between all configured intakes. To reserve a specific queue size for an intake, add `queue_size`:

````yaml
- name: Techno1
  protocol: tcp
  port: 20516
  intake_key: INTAKE_KEY_FOR_TECHNO_1
  queue_size: 100000
````

Intakes without an explicit `queue_size` keep the default calculated from `MEMORY_MESSAGES`.

!!! note "Enable debug logging only while investigating"

    Add `debug: True` to the relevant intake when you need to confirm that the forwarder receives and forwards events. Disable it after testing because the output can be large.

#### Select the output protocol per intake

By default, the forwarder sends events to Sekoia with syslog over TLS on port `10514`. RELP over TLS, on port `11514` and only available in FRA1, waits for Sekoia to acknowledge each message and resends the messages that were not acknowledged. To send the events of one intake with RELP, add `relp_output: true` to that intake:

````yaml
- name: Techno1
  protocol: tcp
  port: 20516
  intake_key: INTAKE_KEY_FOR_TECHNO_1
  relp_output: true
````

The `protocol` field still controls how the forwarder receives events from the source. Intakes without `relp_output` follow the `RELP_OUTPUT` environment variable.

RELP waits for acknowledgments once `relp_window_size` messages are in flight, so an intake sends at most about 1,024 messages per round trip to Sekoia by default, about 4,000 messages per second at 200 ms. During a burst, an intake opens up to `relp_sessions` sessions in parallel, and goes back to one session about a minute after its queue is empty. Messages sent in parallel sessions can reach Sekoia out of order.

### Configure `docker-compose.yml`

Create a Compose file similar to the following example:

````yaml
services:
  rsyslog:
    image: ghcr.io/sekoia-io/sekoiaio-docker-concentrator:3.0.0
    hostname: sekoia-forwarder
    environment:
      - MEMORY_MESSAGES=2000000
      - DISK_SPACE=180g
      - REGION=FRA1
    ports:
      - "20516-20566:20516-20566"
      - "20516-20566:20516-20566/udp"
    volumes:
      - ./intakes.yaml:/intakes.yaml
      - ./disk_queue:/var/spool/rsyslog
    ulimits:
      nofile:
        soft: 65536
        hard: 65536
    restart: always
    pull_policy: always
````

Adjust the port ranges to match the ports in `intakes.yaml`.

#### Configure the environment variables

| Variable | Status | Description |
| --- | --- | --- |
| `MEMORY_MESSAGES` | Recommended | Maximum number of messages kept in memory across all queues. For example, `2,000,000 × 1.2 KB` uses about `2.4 GB` of RAM. |
| `DISK_SPACE` | Recommended | Disk space allocated to on-disk queues across all intakes. |
| `REGION` | Required | Sekoia region. Accepted values are `FRA1`, `FRA2`, `MCO1`, `UAE1`, `USA1`, and `SGP1`. |
| `RELP_OUTPUT` | Optional | Set to `True` to send events with RELP by default. The `relp_output` field of an intake overrides it. |

#### Expose the input ports

Each entry in the `ports` section follows the `HOST_PORT:CONTAINER_PORT` format. Add `/udp` for UDP traffic.

!!! warning "Keep the port mappings synchronized"

    Every port in `intakes.yaml` must be exposed by the matching `ports` entry in `docker-compose.yml`. A mismatch prevents the forwarder from receiving traffic on that port.

#### Persist the queues

The `./disk_queue:/var/spool/rsyslog` volume stores on-disk queues on the host. Keep this directory on persistent storage so that queued messages survive container recreation.

Use the following additional mounts for advanced configurations:

| Mount | Use |
| --- | --- |
| `./certs:/certs` | Certificates for [TLS input](/integration/ingestion_methods/syslog/secure_forwarder_inputs_with_tls.md). |
| `./extended_conf:/extended_conf` | Custom rsyslog configuration for [shared-port routing](/integration/ingestion_methods/syslog/route_multiple_technologies_through_one_port.md). |
| `./my-ca-bundle.pem:/etc/ssl/certs/ca-certificates.crt:ro` | Certificate authorities the forwarder trusts for the Sekoia endpoint. See [Trust other certificate authorities](#trust-other-certificate-authorities). |

#### Trust other certificate authorities

The forwarder checks the certificate of the Sekoia regional endpoint against the certificate authorities of the image, `/etc/ssl/certs/ca-certificates.crt`, which each image build updates. If the forwarder reaches Sekoia through a proxy that inspects TLS, mount a bundle that also contains the certificate authority of the proxy over that file:

````yaml
volumes:
  - ./my-ca-bundle.pem:/etc/ssl/certs/ca-certificates.crt:ro
````

The mounted bundle replaces the one of the image, so it must also contain the public root certificate authorities.

#### Set the other options

| Option | Use |
| --- | --- |
| `hostname` | The forwarder health metrics carry the container hostname in `log.hostname`. Set it to the name of the host to identify the forwarder in these events. Docker uses a random container ID otherwise. Events relayed from your log sources keep their own hostname. |
| `ulimits.nofile` | Maximum number of files and connections the forwarder keeps open. Each intake uses several of them. Docker's default of 1,024 is reached by a few dozen intakes, and the forwarder then stops sending events until it restarts. |
| `restart: always` | Restarts the container after a failure, Docker restart, or host reboot. |
| `pull_policy: always` | Checks for a newer image of the tag each time you run `docker compose up`. |

### Start the forwarder

Start the container from the directory that contains `docker-compose.yml` and `intakes.yaml`.

````bash
sudo docker compose up -d
````

Check the container status.

````bash
sudo docker compose ps
````

On the first startup, Docker downloads the image from `ghcr.io/sekoia-io/sekoiaio-docker-concentrator`. The host must have outbound internet access for this download.

## Add an intake

1. Open `intakes.yaml`.
2. Add an entry with a unique `name`, `protocol`, `port`, and `intake_key`.

    ````yaml
    - name: NewIntake
      protocol: tcp
      port: 20519
      intake_key: INTAKE_KEY_FOR_NEW_INTAKE
    ````

3. Confirm that the new port is included in the `ports` section of `docker-compose.yml`.
4. Recreate the container:

    ````bash
    sudo docker compose up -d
    ````

5. Check the startup logs:

    ````bash
    sudo docker compose logs
    ````

    The startup logs come first. They show the forwarder version, the rsyslog, RELP and TLS package versions, the open-file limit, the region, the endpoint, and the settings of each intake. If an intake key is invalid, the container stops with an error that names the intake.

## Update the forwarder

The image version is defined in the `image` field of `docker-compose.yml`.

````yaml
image: ghcr.io/sekoia-io/sekoiaio-docker-concentrator:3.0.0
````

To update the image, replace the version tag with the required one and recreate the container:

````bash
sudo docker compose up -d
````

The available image versions are listed in the [GitHub Container Registry](https://github.com/SEKOIA-IO/sekoiaio-docker-concentrator/pkgs/container/sekoiaio-docker-concentrator/versions?filters%5Bversion_type%5D=tagged).

### Upgrade from 2.x to 3.0

Version 3.0 builds the forwarder on the official rsyslog image, with the latest rsyslog and RELP releases. Check the following points before you change the image tag:

| Change in 3.0 | Action |
| --- | --- |
| The forwarder stops with an error when no `intakes.yaml` is mounted at `/intakes.yaml`. | Keep the `./intakes.yaml:/intakes.yaml` volume. |
| The forwarder no longer reads `/SEKOIA-IO-intake.pem`. | If you mounted a file at this path, mount it over `/etc/ssl/certs/ca-certificates.crt` instead. See [Trust other certificate authorities](#trust-other-certificate-authorities). |
| The templates of the Sekoia repository moved from `docker-compose/` to `deploy/`. | Update the scripts that download `docker-compose.yml` or `intakes.yaml` from GitHub. |
| The image runs another rsyslog version and no longer contains `wget`. | If you add rsyslog files in `/extended_conf` or build your own image from this one, test them on 3.0 first. |

You can upgrade while events wait in the disk queue: version 3.0.0 sends the events that version 2.7.13 saved in `./disk_queue`.

Version 2.7.13 does not read the queue files written by version 3.0.0, so it does not send those events.

To upgrade, set the image tag to `3.0.0` in `docker-compose.yml` and recreate the container with `sudo docker compose up -d`.

To go back to 2.7.13:

1. Stop the log sources from sending to the forwarder, and wait until Sekoia has received their events.
2. Stop the container with `sudo docker compose stop`. The forwarder saves to `./disk_queue` the events it still holds in memory.
3. Check that `./disk_queue` holds no `sekoia_*` file or folder. If it does, start the container again with `sudo docker compose start` to send them, and go back to step 2.
4. If you mounted a certificate bundle over `/etc/ssl/certs/ca-certificates.crt`, also mount it at `/SEKOIA-IO-intake.pem`: version 2.7.13 reads its certificate authorities from that file. Keep both mounts.
5. Set the image tag to `2.7.13` and recreate the container with `sudo docker compose up -d`.

!!! warning "Pin the image version in production"

    The `latest` tag resolves to the newest image. A major version change can affect an existing configuration. Pin a tested version in production and recreate the container regularly to receive the security updates included in that version.

## Use the Debian setup script

The setup script creates a default Debian deployment. Review this page before running it because the script applies its default settings without prompting for confirmation.

1. Download and run the script:

    ````bash
    wget https://raw.githubusercontent.com/SEKOIA-IO/documentation/main/docs/assets/operation_center/ingestion_methods/sekoiaio_forwarder/sekoiaio_docker_concentrator_autosetup.sh
    chmod +x sekoiaio_docker_concentrator_autosetup.sh
    ./sekoiaio_docker_concentrator_autosetup.sh
    rm sekoiaio_docker_concentrator_autosetup.sh
    ````

2. Edit `sekoiaio-concentrator/intakes.yaml` and replace the `name`, `protocol`, `port`, and `intake_key` values.
3. Edit `sekoiaio-concentrator/docker-compose.yml` and update the port ranges to match `intakes.yaml`.
4. Start and verify the container:

    ````bash
    sudo docker compose up -d
    sudo docker compose ps
    sudo docker compose logs -f
    ````

## Useful commands

| Action | Command |
| --- | --- |
| Start the forwarder | `sudo docker compose up -d` |
| Check the status | `sudo docker compose ps` |
| View logs | `sudo docker compose logs` |
| Stream logs | `sudo docker compose logs -f` |
| Filter logs by intake key | `sudo docker compose logs \| grep "YOUR_INTAKE_KEY"` |
| Stop the forwarder | `sudo docker compose stop` |
| Remove the container | `sudo docker compose rm` |

## Result

The forwarder is running as a Docker container, accepts events on the configured ports, and sends them to the Sekoia regional endpoint associated with `REGION`.

## Related articles

- [Route multiple technologies through one port](/integration/ingestion_methods/syslog/route_multiple_technologies_through_one_port.md): How to route several technologies that use the same input port.
- [Secure forwarder inputs with TLS](/integration/ingestion_methods/syslog/secure_forwarder_inputs_with_tls.md): How to encrypt traffic between log sources and the forwarder.
- [Monitor the Sekoia.io Forwarder](/integration/ingestion_methods/syslog/monitor_the_sekoiaio_forwarder.md): How to send forwarder health metrics to Sekoia.
- [Troubleshoot the Sekoia.io Forwarder](/integration/ingestion_methods/syslog/troubleshoot_the_sekoiaio_forwarder.md): How to investigate missing events and connectivity issues.
- [Sekoia.io forwarder logs](/integration/categories/applicative/sekoiaio_forwarder_logs.md): Overview of the forwarder health intake.
