# Back up the platform

The self-hosted-controller (SHC) schedules backups of Vault, PostgreSQL, ArangoDB, and ClickHouse. When you [create a backup](#start-a-backup-now), SHC also protects eternal ExaLog events and lets you choose how to back up ordinary events.

| Goal | SHC action | Result |
| :--- | :--- | :--- |
| Back up the platform and eternal events | **Create backup** or `exec Backups -m create` | SHC backs up all four components and copies the published eternal event files. [Copy the listed ordinary files](#back-up-the-listed-files) separately. |
| Ask SHC to copy ordinary events too | **Include ordinary Quickwit events** or `exec Backups -m create --include-quickwit-splits` | SHC copies all published ordinary event files if they fit within the [copy limits](#choose-how-to-back-up-quickwit-events). Otherwise, SHC lists all of them for you to copy. |
| Start the scheduled jobs early | [`exec Backups -m run_now`](#start-the-component-jobs-only) | SHC starts the enabled jobs and returns immediately. The jobs leave the event files in platform storage. |
| Check whether backups are up to date | **Backup status** or [`exec Backups -m status`](#check-the-backup-status) | SHC compares the latest component backups in S3 with their schedules. |

## What the backups contain

| Component | Content | Default schedule | Retention | S3 prefix |
| :--- | :--- | :--- | :--- | :--- |
| Vault | Encrypted snapshot of the secrets store. | Every day at 23:00, in the time zone of the K3s server nodes | The 30 latest snapshots | `vault/` |
| PostgreSQL | A base backup and continuous write-ahead log (WAL) archiving for every CloudNativePG cluster, including the ExaLog metastore. | Every day at 00:01 UTC | 30 days | `postgres/` |
| ArangoDB | Encrypted dumps in a Borg repository. | Every day at 01:00, in the time zone of the K3s server nodes | Every archive of the last day, plus 7 daily, 4 weekly, and 1 monthly archives | `arangodb/` |
| ClickHouse | An encrypted monthly base backup and subsequent incremental backups. | Every day at 02:00, in the time zone of the K3s server nodes | 3 monthly chains | `clickhouse/` |

All four components share one S3 bucket and one set of credentials. Each component uses its own prefix. By default, SHC uses the endpoint and credentials of the platform storage. It adds `self-hosted-backups` to `modules.platform_configuration.config.storage-manager.s3_bucket_prefix` to form the bucket name. The default name is `exalog-self-hosted-backups`.

Quickwit stores indexed ExaLog events in files called splits. The PostgreSQL backup includes the metastore, which records where Quickwit stores these files. Only **Create backup** links the inventory of published splits to the matching metastore backup. Scheduled jobs and `run_now` alone cannot restore search history.

ArangoDB also uses a local Ceph volume for the Borg repository. The default size is 100 GiB. The volume remains when you disable ArangoDB backups.

## Prerequisites

- Check that SHC can retrieve the kubeconfig of the installed platform.
- Create a dedicated S3 bucket outside the cluster. Use an HTTPS endpoint that both the cluster and the orchestration node can reach.
- Give the backup account permission to list the bucket and read, write, and delete backup objects. Restrict write access to this installation. Keep the four prefixes separate. ArangoDB deletes files under its prefix when it synchronizes its repository. Reserve `_shc/` for SHC.
- Plan a maintenance window to [apply the configuration](#apply-the-configuration). Enabling ClickHouse backups restarts the server pods.

### Check the requirements for a full backup

1. Run `./run-shc.sh list` on the orchestration node. Check that the `Backups` entry includes `--include-quickwit-splits`. Use the matching platform installer and backup images.
2. Check that Quickwit already uses the in-cluster MinIO service (`support/minio`) with path-style access. SHC reads these settings from `modules.platform_configuration.config.quickwit.storage.s3`. If Quickwit uses external storage, contact Sekoia support before you continue. Changing the endpoint can make existing events inaccessible.
3. After you [apply the configuration](#apply-the-configuration), check that every CloudNativePG cluster uses Barman to archive backups and WAL files to the same backup destination.
4. Keep 5 GiB free for temporary split data in the SHC container. Allow additional space for the inventory. For splits larger than 5 GiB, the destination must support conditional multipart uploads.
5. Create a persistent directory for the private recovery files on the orchestration node. The [execution script](/self_hosted/1.1/deployment/deployment_guide.md#step-4-create-the-execution-script) mounts this directory at `/opt/sekoia/recovery`.

    ```bash
    sudo install -d -m 0700 -o 1000 -g 1000 "${SEKOIA_LOCAL_DIR:?}/recovery"
    ```

    Use a real directory without symbolic links. Give only the SHC user access. Keep the directory permissions at `0700` and the file permissions at `0600`.

## Prepare the encryption keys

Vault, ArangoDB, and ClickHouse encrypt their backups with a key that you provide in an environment variable. These keys do not encrypt the PostgreSQL or Quickwit files. Protect those files with your storage encryption and access controls.

| Variable | Component | Format |
| :--- | :--- | :--- |
| `BACKUP_VAULT_CRYPT_KEY` | Vault | At least 16 characters. |
| `BACKUP_ARANGO_CRYPT_KEY` | ArangoDB | Passphrase of the Borg repository, at least 16 characters. |
| `BACKUP_CLICKHOUSE_CRYPT_KEY` | ClickHouse | AES-256 key with exactly 64 hexadecimal characters. |

When a component is enabled, `PlatformConfigurationFile` stops if its key is missing or does not match its format. The error names the variable, not its value.

!!! warning "Keep a copy of each key outside the platform"
    The platform stores the keys in Vault, and Vault is one of the components that the backups protect. Without a copy outside the platform, you cannot decrypt the backups once the cluster is lost. Keep each key unchanged while you retain backups that use it. The SHC refuses a new ArangoDB or ClickHouse key, including after you disable and enable the backups again. It does not check the Vault key.

1. Generate the three keys only for the first setup. Save them in the protected file that holds your SHC environment variables.

    ```bash
    umask 077
    echo "BACKUP_VAULT_CRYPT_KEY=$(openssl rand -hex 32)" >> /path/to/shc.env
    echo "BACKUP_ARANGO_CRYPT_KEY=$(openssl rand -hex 32)" >> /path/to/shc.env
    echo "BACKUP_CLICKHOUSE_CRYPT_KEY=$(openssl rand -hex 32)" >> /path/to/shc.env
    ```

    `openssl rand -hex 32` returns 64 hexadecimal characters, which matches the format of every key. Copy the three keys to a secret store outside the platform.

2. Check that the `docker run` command in `run-shc.sh` includes the three keys.

    ```bash
      -e BACKUP_VAULT_CRYPT_KEY="$BACKUP_VAULT_CRYPT_KEY" \
      -e BACKUP_ARANGO_CRYPT_KEY="$BACKUP_ARANGO_CRYPT_KEY" \
      -e BACKUP_CLICKHOUSE_CRYPT_KEY="$BACKUP_CLICKHOUSE_CRYPT_KEY" \
    ```

3. Load the variables in your shell before you run SHC.

    ```bash
    set -a; . /path/to/shc.env; set +a
    ```

## Enable the backups

1. Set `BACKUP_S3_ACCESS_KEY` and `BACKUP_S3_SECRET_KEY` in your protected environment file. Load the variables in your shell.
2. Pass both variables to the SHC container. Add these options next to the other `-e` options in `run-shc.sh`.

    ```bash
      -e BACKUP_S3_ACCESS_KEY \
      -e BACKUP_S3_SECRET_KEY \
    ```

3. Merge these settings into `config.yml`. Replace the endpoint, region, and bucket name with the values for your backup storage. Set `force_path_style_access` to match your S3 service.

    ```yaml
    modules:
      platform_configuration:
        config:
          backups:
            enabled: true
            s3:
              endpoint: "https://s3.example.com"
              region: "us-east-1"
              bucket: "exalog-self-hosted-backups"
              access_key: "${env.BACKUP_S3_ACCESS_KEY}"
              secret_key: "${env.BACKUP_S3_SECRET_KEY}"
              force_path_style_access: true
    ```

The main switch sets the default value of the `enabled` field of each component. To keep one component disabled, set its field to `false`, for example `backups.arango.enabled: false`. A disabled component needs no encryption key. A full backup requires all four components.

Set these optional fields under `modules.platform_configuration.config.backups`.

| Field | Description | Default |
| :--- | :--- | :--- |
| `vault.schedule`, `postgres.schedule`, `arango.schedule`, `clickhouse.schedule` | Use five cron fields for the minute, hour, day of the month, month, and day of the week. PostgreSQL uses UTC. Other components use the K3s server time zone. | See [What the backups contain](#what-the-backups-contain) |
| `vault.retention` | Number of Vault snapshots kept. | `30` |
| `postgres.retention` | PostgreSQL retention period. Use a number followed by `d`, `w`, or `m`, for example `30d`. | `30d` |
| `clickhouse.retention_months` | Number of monthly ClickHouse chains kept, with their base and incremental backups. | `3` |
| `arango.storage.size` | Size of the local volume of the ArangoDB Borg repository. | `100Gi` |
| `s3.endpoint`, `s3.region`, `s3.access_key`, `s3.secret_key`, `s3.force_path_style_access` | Shared S3 destination and credentials of the backups. | The values of `global.platform_storage` |
| `s3.bucket` | Shared bucket of the backups. | `exalog-self-hosted-backups` |
| `vault.s3.path`, `postgres.s3.path`, `arango.s3.path`, `clickhouse.s3.path` | Prefix of each component in the bucket. Two prefixes must not overlap. | `vault/`, `/postgres/`, `arangodb/`, `clickhouse/` |

`PlatformConfigurationFile` rejects a schedule that is not a five-field cron expression, such as `@daily` or an expression with seconds. To list every backup field, run `config help modules.platform_configuration.config.backups`. See [Check the backup status](#check-the-backup-status) for the monitoring settings and PostgreSQL server list.

### Apply the configuration

For a new installation, `exec Install` applies these settings during the `platform` stage. On an existing installation, run the following modules in order from the **Controller** tab. To run a command from the shell, add `./run-shc.sh` before it.

!!! warning "ClickHouse restarts"
    When the ClickHouse backups are enabled, or when their destination or credentials change, `PlatformInstallation` restarts the ClickHouse server pods and waits until they are ready. `PlatformInstallation` also restarts the secret operator of the platform each time it runs. Apply the configuration in a maintenance window.

1. Validate the backup settings.

    ```bash
    exec PlatformConfigurationFile
    ```

    The command generates the platform configuration file without changing the platform. It stops when a key is missing or malformed, when a schedule is invalid, or when two prefixes overlap.

2. Publish the backup schedules and settings in the Argo CD stacks.

    ```bash
    exec PushArgoStacks
    ```

    `PushArgoStacks` publishes every change in the current `config.yml`, including changes to other settings.

3. Run the installer to write the keys and backup credentials to Vault, synchronize the backup applications, and configure the PostgreSQL backups.

    ```bash
    exec PlatformInstallation
    ```

Check that the `vault-backup`, `arango-backup`, and `clickhouse-backup` CronJobs exist in the `support` namespace for the components you enabled. The first backups run at their next scheduled time. You can also [start a backup now](#start-a-backup-now).

## Check the backup status

Go to **Backup & Restore > Backup status** or run the following command on the orchestration node.

```bash
./run-shc.sh exec Backups -m status
```

`exec Backups` runs the same check. SHC reads the backup bucket directly with the backup S3 settings in `config.yml`. It can check the schedule without access to Kubernetes.

!!! note "What the status checks"
    SHC checks the backup files and their sizes. It does not decrypt the backups or test a restore. [Check the catalog](#verify-the-backup-in-the-catalog) to verify a specific run.

The command prints the `S3 backup health (not a restore test)` table. It shows a row for each component and a separate row for each PostgreSQL server.

| Column | Content |
| :--- | :--- |
| `Component / server` | Component, or `PostgreSQL / <server>`. |
| `State` | State of the backups, described below. |
| `Latest completed` | Completion time of the latest valid backup, in UTC. |
| `Expected due` | Scheduled time at or after which the latest backup must have started, in UTC. |
| `Schedule timezone` | Time zone used to read the schedule. |
| `Reason` | Explanation of the state. |

SHC checks that all required files exist in S3 with the expected sizes.

- For Vault, ArangoDB, and ClickHouse, the `_backup.success.json` manifest written at the end of the backup lists its files with their size, and its start and completion times. A ClickHouse incremental backup counts only with the base backup of its month.
- For PostgreSQL, the `backup.info` file of the base backup reports `DONE`. Every required WAL segment through the end of the base backup must exist.

| State | Meaning |
| :--- | :--- |
| `fresh` | The latest valid backup started at or after the expected due time. |
| `overdue` | The latest valid backup started before the expected due time. |
| `missing` | The prefix of the component holds no valid backup. |
| `inaccessible` | The SHC cannot reach the S3 endpoint, or the storage refuses the credentials. |
| `unknown` | Check the monitoring settings, S3 settings, PostgreSQL server list, and backup layout. SHC could not determine the status. |
| `disabled` | The backups of the component are disabled. The SHC does not access S3. |

The expected due time is the latest scheduled time of the component at or before the current time minus `monitoring.grace_seconds`. Each backup therefore has one hour by default to complete before the status expects it.

The following fields are under `modules.platform_configuration.config.backups`. SHC reads them from `config.yml` each time you run `exec Backups`. You can change them without applying the configuration to the platform.

| Field | Description | Default |
| :--- | :--- | :--- |
| `postgres.servers` | PostgreSQL servers to check, one status row each. Each name uses letters, digits, `_`, and `-`, with at most 100 names. An empty list gives an `unknown` status. The `create` command discovers servers in the cluster and checks them against this list when you supply it. | `[]` |
| `monitoring.timezone` | IANA time zone used to read the Vault, ArangoDB, and ClickHouse schedules. Set it to the time zone of the K3s server nodes. The PostgreSQL schedule is always read in UTC. | `UTC` |
| `monitoring.grace_seconds` | Seconds that a backup has to complete after its scheduled time. | `3600` |
| `monitoring.not_before` | Time before which the status ignores the backups, as an ISO 8601 timestamp with a time zone offset, for example `2026-10-26T00:00:00+00:00`. | Empty |

### List the PostgreSQL servers

The status checks PostgreSQL per Barman server. Each server is a directory directly under the PostgreSQL prefix of the bucket, `postgres/` by default, that holds a `base/` directory of backups.

1. After the first PostgreSQL backups finish, list the server directories with an S3 client. This AWS CLI example uses the [backup account](#enable-the-backups) and the example bucket. Replace the endpoint, region, bucket, and prefix with your values.

    ```bash
    AWS_ACCESS_KEY_ID="$BACKUP_S3_ACCESS_KEY" \
    AWS_SECRET_ACCESS_KEY="$BACKUP_S3_SECRET_KEY" \
    AWS_DEFAULT_REGION=us-east-1 \
    AWS_REQUEST_CHECKSUM_CALCULATION=WHEN_REQUIRED \
    AWS_RESPONSE_CHECKSUM_VALIDATION=WHEN_REQUIRED \
    aws --endpoint-url https://s3.example.com s3 ls s3://exalog-self-hosted-backups/postgres/
    ```

    Each `PRE <server>/` line identifies a server. Compare this list with the CloudNativePG clusters in the installation.

2. Add every expected server to `config.yml`.

    ```yaml
    modules:
      platform_configuration:
        config:
          backups:
            postgres:
              servers:
                - <server-1>
                - <server-2>
    ```

3. Run `exec Backups` to check the status of each server.

### Ignore the backups of a previous installation

`PlatformDestroy` and `PlatformScaleDown` do not delete the backup bucket. Use a separate empty bucket and new write credentials for each installation. If installations share a bucket, the status can count previous backups. To exclude them, set `monitoring.not_before` to the start of the new installation. This setting filters the status only. Without this field, the `Reason` column reports `installation identity unknown`.

The ArangoDB backup refuses to create a new Borg repository over the repository of a previous installation. Before you enable the ArangoDB backups with a bucket that holds the backups of a previous installation, contact Sekoia support.

## Start a backup now

[Check the requirements for a full backup](#check-the-requirements-for-a-full-backup) and wait for any active backup jobs to finish.

### Choose how to back up Quickwit events

SHC always copies the published splits for `eternal-*` indexes, including events that you attach to cases. SHC stops if it cannot copy or verify one of these files.

By default, you copy ordinary event files with your storage backup tool. To have SHC copy them, select **Include ordinary Quickwit events**. SHC copies up to four files at a time. Large transfers can take days and slow down other network traffic.

| Limit | Maximum for ordinary events |
| :--- | :--- |
| Published splits | 20,000 |
| Size of one split | 15 GB (15,000,000,000 bytes) |
| Size of the ordinary split inventory | 16 MiB |

Eternal splits do not count toward these limits. If the ordinary splits exceed any limit, SHC reports the reason and lists **all** ordinary files for you to copy.

### Create the backup

!!! note "Plan for a brief pause in indexing"
    SHC blocks changes to Quickwit index and split records while it backs up the metastore. Each database has its own recovery point. If you need a period without changes across all databases, stop application writes and let ingestion finish before you start. The inventory excludes events still waiting in Kafka.

=== "SHC interface"

    1. Run `./run-shc.sh` on the orchestration node.
    2. Press `Shift+Tab` until you reach the **Backup & Restore** tab.
    3. Select **Create backup** with the arrow keys and press `Enter`.
    4. Select **Include ordinary Quickwit events** if you want SHC to copy the ordinary splits. Leave the checkbox clear if you plan to copy them separately.

        ![Create backup dialog with Include ordinary Quickwit events selected.](/assets/self_hosted/1.1/backups/confirm.png){: style="max-width:100%"}

    5. Select **Create backup** and press `Enter`.
    6. Check for **Manual event backup required**. If it appears, [back up the listed files](#back-up-the-listed-files) immediately. Other backup jobs can still be running.
    7. Wait for SHC to display **Backup ID**, **SHA-256**, and **Quickwit SHA-256**. Save all three values outside the platform.

        ![Backup result with the backup ID and the two SHA-256 digests.](/assets/self_hosted/1.1/backups/created.png){: style="max-width:100%"}

=== "Command line"

    1. Run **one** of the following commands on the orchestration node.

        To copy ordinary event files yourself, use the default command.

        ```bash
        ./run-shc.sh exec Backups -m create --json
        ```

        To ask SHC to copy ordinary event files, add `--include-quickwit-splits`.

        ```bash
        ./run-shc.sh exec Backups -m create --include-quickwit-splits --json
        ```

    2. Watch for the manual backup warning. If it appears, [back up the listed files](#back-up-the-listed-files) immediately.
    3. Check that `state` is `verified` when the command finishes. Check `quickwit.manual_backup_required` even if you requested ordinary events.
    4. Save the JSON result outside the platform. Keep `id`, `sha256`, and `quickwit.manifest_sha256` to identify the backup and its split inventory.

### Back up the listed files

!!! warning "Copy the listed files as soon as SHC shows the list"
    Quickwit can remove published splits during normal operation. A `verified` run covers only the files that SHC manages. You must also keep a verified copy of every file on the list to recover the events.

![Manual event backup required warning with the number of files and the path to the list.](/assets/self_hosted/1.1/backups/manual-notice.png){: style="max-width:100%"}

If `quickwit.manual_backup_required` is `true`, follow these steps.

1. Find the list path in the warning or in `quickwit.list_path`. With the deployment script, `/opt/sekoia/recovery/quickwit-<metastore-backup-id>.list` in the container maps to `$SEKOIA_LOCAL_DIR/recovery/` on the orchestration node.
2. Read the list with the SHC account. Each line contains one `s3://bucket/object` address in the source MinIO service.
3. Use your storage backup tool to copy every listed object outside the cluster. Keep the original bucket names and object paths.
4. Verify the contents of the copies with your storage backup tool. Keep the list and the copies with the matching backup ID.

If the field is `false`, continue with the catalog check. SHC verifies the component archives, the required PostgreSQL WAL segments, and the splits it copies. It writes the backup manifest under `_shc/runs/` in the backup bucket.

### Verify the backup in the catalog

Check the exact backup ID after creation. A [`fresh` status](#check-the-backup-status) can refer to a different backup.

=== "SHC interface"

    1. Go to **Backup & Restore > Browse backups** and press `Enter`.
    2. Find the **Run** row with the saved **Backup ID**. Check that it lists all four components and shows `verified` in the **State** column. Select the row to check for a manual backup warning.

        ![Backup catalog with a verified run and its individual component archives.](/assets/self_hosted/1.1/backups/catalog.png){: style="max-width:100%"}

=== "Command line"

    1. List the backups for all four components.

        ```bash
        ./run-shc.sh exec Backups -m list --components vault,postgres,arango,clickhouse --json
        ```

    2. Check that `issues` is empty. Find the entry in `runs` with the saved `id`.
    3. Check that `state` is `verified` and that `sha256` matches the saved digest.
    4. Check that `selections.postgres` contains every expected server. Find the entry in `components.postgres` for `quickwit-pg` with the selected backup ID. Compare `quickwit_objects.manifest_sha256` with the saved Quickwit digest.
    5. Check `quickwit.manual_backup_required` in the run. If it is `true`, confirm that your storage backup contains every file on the list.

The catalog checks stored files and their dependencies. [Check the backup status](#check-the-backup-status) to confirm that each component is up to date. Test a restore on a separate installation to confirm that the databases start and users can access the recovered data.

### Check the backup with a read-only account

By default, the catalog uses the backup S3 settings. To check the backup independently, use a separate SHC configuration with an account that can only list and read the backup bucket. You can run `list` without access to Kubernetes.

1. Pass `RESTORE_S3_ACCESS_KEY` and `RESTORE_S3_SECRET_KEY` to the SHC container with `-e` in `run-shc.sh`. Keep the backup writer credentials off the reader.
2. Set all five connection fields together in the reader configuration. Match the writer's endpoint, bucket, region, addressing style, and any custom component prefixes.

    ```yaml
    modules:
      restore:
        source:
          endpoint: "https://s3.example.com"
          bucket: "exalog-self-hosted-backups"
          region: "us-east-1"
          access_key: "${env.RESTORE_S3_ACCESS_KEY}"
          secret_key: "${env.RESTORE_S3_SECRET_KEY}"
          force_path_style_access: true
    ```

3. Set `SEKOIA_CONFIG_FILE` to the path of the reader configuration in a separate shell. [Verify the backup in the catalog](#verify-the-backup-in-the-catalog) with the same ID and digests.

### Keep the files needed for recovery

- Store the backup ID, both digests, the platform version, and a protected copy of the recovery directory outside the cluster. Keep the [encryption keys](#prepare-the-encryption-keys) in a separate secret store.
- Keep the matching encrypted Vault unseal key file with each Vault snapshot. Keep the base backup for each ClickHouse incremental backup and the WAL segments for each PostgreSQL backup.
- Retain the component archives and the contents of `_shc/` for each backup you need. The manifest does not extend the retention of the component archives. SHC does not delete shared Quickwit split objects. Keep each object while any retained inventory references it.
- Keep the original ArangoDB catalogs. During a full backup, SHC checks the catalog against the successful backup pod and saves `arango-<arango_publication_sha256>.json` in the recovery directory. A restore needs the catalogs for both the selected backup and the latest publication.

!!! warning "Keep the latest ArangoDB catalog after each scheduled backup"
    If another job updates the ArangoDB repository, save its `_backup.success.json` from the ArangoDB prefix before the next update. Compare its SHA-256 digest with `origin catalog SHA256` in the successful `arango-backup` container log. Only after the digests match, keep the file as `arango-<digest>.json` in the private recovery directory. Keep the original files from earlier backups.

### If the backup stops

| Symptom | Action |
| :--- | :--- |
| SHC reports an active backup job or the connection closes during creation. | Wait for active jobs to finish. Check the catalog for the backup ID before you start another backup. |
| A PostgreSQL WAL segment is missing. | Wait for archiving and check again. If the segment stays missing, check the CloudNativePG archiver. Take a new backup after you fix it. |
| SHC cannot verify the ArangoDB catalog. | Check the successful job log, the backup image, and the permissions on the private recovery directory. |
| The run is absent or `incomplete`. | Check bucket access, component prefixes, and retention. Use a verified run that matches the saved ID and digests for recovery. |

### Start the component jobs only

Run this command to start the enabled component jobs without waiting for them to finish.

```bash
./run-shc.sh exec Backups -m run_now
```

SHC retrieves the kubeconfig and starts the jobs.

- For Vault, ArangoDB, and ClickHouse, SHC creates a Job from the `<component>-backup` CronJob in the `support` namespace. It names the Job `<component>-backup-manual-<timestamp>`. It skips a component if a backup is running or the CronJob is missing.
- For PostgreSQL, SHC creates a CloudNativePG `Backup` resource for every cluster with backups configured.
- SHC skips disabled components and logs a warning.

[Check the backup status](#check-the-backup-status) after the jobs finish. These jobs do not copy the published ExaLog splits or publish a full backup ID.

## Restore from a backup

Select a complete backup before you schedule downtime. To plan the restore of the platform or an individual component, contact Sekoia support. Keep the original encryption keys and private recovery files available.

!!! warning "Prepare an isolated destination"
    Use a fresh installation of the same platform release. Keep incoming traffic and outgoing backups off. Use a [read-only account](#check-the-backup-with-a-read-only-account) for the source bucket. A restore replaces data and stops applications across the destination, even when you select one component.

### Prepare Quickwit files for recovery

Selecting PostgreSQL includes all protected PostgreSQL clusters and the Quickwit metastore. Use the same `storage-manager.s3_bucket_prefix` on both installations.

1. Set `modules.restore.quickwit.reference_sha256` to the saved `quickwit.manifest_sha256` in the destination configuration.
2. Restore each [manually backed up split](#back-up-the-listed-files) to the original bucket and object path in the destination MinIO service. Skip this step if SHC copied all the splits.
3. Verify the contents of the files you restored with your storage backup tool. SHC checks the presence and size of these files during planning and again before downtime.

If SHC reports a `-missing.list` file, check access to MinIO. Restore the missing or incomplete files before you request a new plan.

### Select the recovery point

1. Open **Backup & Restore > Restore backup** on the destination.
2. Select the components to recover. Select **Continue**.

    ![Restore backup dialog with all four components selected. PostgreSQL includes Quickwit.](/assets/self_hosted/1.1/backups/components.png){: style="max-width:100%"}

3. Match the **Backup ID** to your saved ID. Select the `verified` run and select **Use run**. Use **Choose archives** only if you need to select individual archives and have checked their dependencies.

    ![Select a recovery point with a verified run and its component archives.](/assets/self_hosted/1.1/backups/choose.png){: style="max-width:100%"}

4. On **Review restore**, check the destination, cluster ID, and backup ID. Save the session ID. Creating a plan does not start the restore.

    ![Restore plan with the Quickwit split and document counts and the Kafka checkpoint policy.](/assets/self_hosted/1.1/backups/review.png){: style="max-width:100%"}

5. If you selected PostgreSQL, compare the Quickwit split and document counts with the backup. Check the Kafka checkpoint policy. Each checkpoint records the last message that Quickwit processed. The default policy (`inspect`) checks that Kafka can supply the next message. It leaves the checkpoints unchanged.
6. Review the components, workloads, and warnings. Isolate the original writers before you approve any changes.

### Check the Quickwit import

1. Go to **Backup & Restore > Recovery status**. Select the saved session and select **View status**.

    ![Recovery session dialog with the saved session selected and View status in focus.](/assets/self_hosted/1.1/backups/session.png){: style="max-width:100%"}

2. Scroll to `Application check quickwit_import`. When the status is `completed`, add `copied` and `unchanged`. The sum must match the split count in the plan. Compare `documents` with the document count in the plan.

    ![Quickwit import result with two unchanged splits, two documents, and two Kafka partitions.](/assets/self_hosted/1.1/backups/import.png){: style="max-width:100%"}

    In this example, both splits were already on the destination. SHC kept them (`unchanged=2`) and had no files to copy (`copied=0`). For files that you restored yourself, SHC checks the size only. Use your storage backup tool to verify their contents.

3. Before you reopen intake, search for a known event from before the backup. If you saved events in a case, check that you can open those events from the case.

!!! warning "If the import stops"
    Keep writers and intake stopped. Save the session ID and status for Sekoia support. If the status is `needs_review`, include the `unknown` and `incompatible` Kafka partition counts. Do not repeat the import or reset Kafka positions.

## Related articles

- [Configure the deployment](/self_hosted/1.1/deployment/deployment_configuration.md#backups) · How to enable backups during installation.
- [Rotate the certificate and credentials](/self_hosted/1.1/operations/rotate_certificate_and_credentials.md) · How to change the S3 credentials while you keep the original backup encryption keys.
- [Reset or destroy the platform](/self_hosted/1.1/operations/reset_platform.md) · Overview of the data that stays in S3 after a reset.
- [Use the SHC interface](/self_hosted/1.1/operations/controller_interface.md) · How to navigate the tabs and run SHC commands.
