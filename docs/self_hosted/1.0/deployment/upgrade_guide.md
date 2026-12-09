## Upgrade the platform

Keep separate configurations for the current and target versions. Run `Install` to apply the target release through all installation steps.

## Prepare the upgrade

Upgrade one minor at a time, and complete that minor successfully before moving to the next. For example, `v1.1.3` to `v1.2.4` is allowed; `v1.1.3` to `v1.3.2` is not.

To change major, first complete the current major's last minor successfully, then install minor `0` of the next major. For example, `v1.3.2` to `v2.0.6` is allowed if `1.3` is the last minor of major `1`.

1. Follow the [archive preparation steps](/self_hosted/1.0/deployment/deployment_guide.md#preparation) using your target version for `SH_VERSION` (`v1.1.0` here). Download and extract that release, then load its SHC image.
2. Copy the current configuration and select the new file:

    ```bash
    cp "$HOME/config-v1.0.2.yaml" "$HOME/config-v1.1.0.yaml"
    export SEKOIA_CONFIG_FILE="$HOME/config-v1.1.0.yaml"
    ```

3. In the new file, remove `global.version.platform.version` if the current configuration sets it. The SHC image from the target release archive supplies the platform version. Apply any configuration changes required by the release notes.

    Keep the same site, node addresses, storage, Git repository, branch, and history directory. Preserve inherited files and their container mounts.

## Run the upgrade

!!! warning "One SHC instance per environment"
    Confirm that the previous SHC process and installer job have stopped before starting another run.

Load your credentials as for installation, then check the target version and run the upgrade:

```bash
./run-shc.sh exec CheckVersion
./run-shc.sh exec Install
./run-shc.sh exec VersionsHistory
```

Confirm that the target version reports `success`, then complete [Post-deployment validation](/self_hosted/1.0/deployment/deployment_guide.md#post-deployment-validation).

## Diagnose and retry

Run `./run-shc.sh exec VersionsHistory --last-run --verbose` to identify the failed step of the latest attempt. Read the local SHC log or `upgrade-v1.1.0.log` for the full error and step output; these logs are not stored in Git.

If `CheckVersion` refuses the target version, read the command output or local SHC log for the reason. No installation attempt is recorded.

Fix the cause and retry `Install` with the configuration for the target version. A `check_failed` attempt leaves the minimum version unchanged. A `failed` attempt keeps the target version as the minimum: retry it or a newer patch of the same minor. You can advance to the next minor only after a run of the current minor reports `success`.

If the run remains `pending` or `in_progress` after an interruption, follow [Recover an interrupted installation](/self_hosted/1.0/troubleshooting/debug_tool.md#recover-an-interrupted-installation) before retrying.

## Related links

- [Deploy the platform](/self_hosted/1.0/deployment/deployment_guide.md): First installation and validation.
- [Installation history](/self_hosted/1.0/troubleshooting/debug_tool.md#installation-history): Statuses, version checks, reset, and purge.
