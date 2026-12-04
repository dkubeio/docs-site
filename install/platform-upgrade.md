# Platform Upgrade

Upgrade DKubeX in place from the admin console under **Platform** — no reinstall. Post-install
component toggles (from [Configuration](../platform-guide/configuration.md)) are preserved across upgrades.

The **Installer** card shows the current and available versions of the `dkubex-installer` chart.

## Upgrade the platform

1. Open the admin console → **Platform**.
2. On the **Installer** card, check the **Current Version**.
3. Select the target from the **Upgrade To** selector.
4. Click **Upgrade Platform**.
5. Watch the live progress until it completes. Your installed applications stay available throughout.

When you are already on the latest version, the card shows **Up to date** and the **Upgrade Platform**
button is disabled.

```{note}
From the admin console you can upgrade only to the latest version. Upgrading to an intermediate
version isn't supported.
```

:::{warning}
A platform upgrade changes the running control plane. Run it during a maintenance window, and be ready
to recover before you start.
:::

## When an upgrade fails

### Who can do what

| Role | Can |
|---|---|
| Platform administrator (admin console) | See the failure, read the upgrade log and retry the upgrade. |
| Cluster operator (`kubectl` access to the `dkubex` namespace) | Read the logs after the page is closed, and fix problems in the cluster, such as images, storage or nodes. |

### What you see

- A **Platform upgrade failed** message appears.
- The **Upgrade Status** card shows a red failed badge, with the upgrade log below it.
- **Current Version** still shows the version you upgraded from. Some parts of the platform may
  already be on the new version until an upgrade finishes successfully.
- The version list and **Upgrade Platform** become available again.

:::{tip}
Copy the log from the **Upgrade Status** card before you leave or reload the page. It isn't shown again
afterwards.
:::

### Common causes

| What the end of the log shows | Likely cause |
|---|---|
| A component that didn't become ready, or a timeout | Images took too long to download or couldn't be downloaded, a pod kept restarting, or a storage volume couldn't be created. |
| An error while adding or reading the chart repository | The repository can't be reached, or the registry token is wrong or has expired. |
| A line starting with `ERROR:` that describes a manual step | The new version needs a one-time manual step before it can upgrade. Follow the message. |

### Find the logs

If the page was closed, a cluster operator can read the logs for up to 24 hours after the upgrade:

```bash
# List the upgrade jobs
kubectl -n dkubex get jobs | grep dkubex-installer

# Installer log: shows which component failed
kubectl -n dkubex logs job/dkubex-installer

# Upgrade log (replace the suffix with the one from the list above)
kubectl -n dkubex logs job/dkubex-installer-upgrade-1a2b3c4d

# Pods that aren't running
kubectl get pods -A | grep -vE 'Running|Completed'
```

### Fix and retry

1. Read the log and fix the cause, for example free disk space, fix network access to the registry,
   or update the registry token.
2. Open the admin console → **Platform**. On the **Installer** card, choose the same version and click
   **Upgrade Platform** again.

You don't need to run `helm rollback` after a failed upgrade. The retry continues from where the
platform is now.

The exception: if the log ends with `release dkubex-installer is still pending-upgrade`, or the page
says the previous upgrade did not finish, follow [Recover a stuck upgrade](#recover-a-stuck-upgrade)
first, then retry the upgrade from the page.

## Recover a stuck upgrade

If an upgrade is interrupted and leaves the platform in a stuck state, run the following in the
installer namespace (`dkubex`), then retry the upgrade:

```bash
helm rollback dkubex-installer -n dkubex
```

A cluster operator runs this command; then retry the upgrade from the **Platform** page.

## Next steps

- [Configuration](../platform-guide/configuration.md): enable and configure platform components
- [Helm Values Reference](../reference/helm-values.md): the installer chart's values
- [Architecture & Specifications](../getting-started/architecture-and-specifications.md): system requirements
