---
og:description: "Install DKubeX on a Kubernetes cluster with Helm, upgrade it, and uninstall it. For the administrator who runs the platform."
myst:
  html_meta:
    description: "Install DKubeX on a Kubernetes cluster with Helm, upgrade it, and uninstall it. For the administrator who runs the platform."
---

# Install and upgrade

This section is for the administrator who installs DKubeX on a Kubernetes cluster and keeps it up to
date.

- **[Installation](installation.md)**: install DKubeX on your cluster with Helm, and the hardware it needs.
- **[Air-gapped installation](air-gapped-installation.md)**: install DKubeX on a cluster with no internet access, from your own container registry.
- **[Platform Upgrade](platform-upgrade.md)**: upgrade the DKubeX installer, and recover a stuck upgrade.
- **[Uninstall DKubeX](uninstall.md)**: remove DKubeX from the cluster: the command, what the uninstall job removes, and what it keeps.

## Related pages

- [Helm Values Reference](../reference/helm-values.md): every value of the installer chart, with its default.
- [Architecture & Specifications](../getting-started/architecture-and-specifications.md): the platform's subsystems.
- [Platform Guide](../platform-guide/index.md): configure the platform and manage users, applications and licenses once it is installed.
- [Troubleshooting](../reference/troubleshooting.md): every known problem in these docs, with a link to its fix.

```{toctree}
:hidden:

installation
air-gapped-installation
platform-upgrade
uninstall
```
