# Image Scanner

Image Scanner lists every container image that DKubeX ships and runs, checks each one for known vulnerabilities (CVEs), and tells you when a newer version of an image is available upstream. It gives administrators one place to answer "what are we running, how exposed is it, and what should we upgrade?"

![Image Scanner overview](./media/screenshot-1.png)

## Key features

- **Complete image inventory.** Images are collected from three places:
  - **App charts:** every app in the DKubeX App Store, at its newest version.
  - **Platform:** every component of the installed DKubeX platform (Traefik, pgAdmin, Redis, PostgreSQL, MinIO, ClickStack and so on).
  - **Live cluster:** everything running in the cluster right now.
- **Components and dependencies.** Each image is grouped under the app or platform component that uses it. Images that come from a sub-chart (for example KServe or KubeAI inside ModelStudio), and model-server images pulled only at runtime, are shown as that component's dependencies.
- **DKubeX vs third-party.** Every image is labelled as built by DKubeX or as a third-party ("outside source") image.
- **Vulnerability scanning.** Each image is scanned with [Trivy](https://trivy.dev). You see counts by severity, how many findings have a fix available, and the full CVE list with filters.
- **Update check.** For each image, Image Scanner looks for a newer upstream tag of the same form (for example a newer `-alpine` release of an `-alpine` image) and flags moving tags such as `latest`.
- **Scheduled scans.** A full scan runs automatically (every 24 hours by default). Administrators can also scan everything, or just selected images, at any time.
- **Export.** Download a CSV report, or a plain image list ready for mirroring to an air-gapped registry.

## Guides

- [Getting started](./getting-started.md): install the app and run the first scan.
- [Using Image Scanner](./user-features.md): Overview, Images, Components, image details and Activity.
- [Administrator features](./admin-features.md): starting scans, configuration and troubleshooting.

## At a glance

| Page | What it shows |
|---|---|
| Overview | Totals by severity, the most vulnerable images, available updates, and the status of each source |
| Images | Every image with its origin, the components using it, CVE counts, update status and last scan |
| Components | Images grouped by app, platform component or workload, with dependencies listed separately |
| Image details | The full CVE list, newer upstream tags, where the image is used, and scan history |
| Activity | Inventory refreshes, scans and update checks, with their logs |
| Settings | The app's configuration and tool versions (read-only) |

Everyone with access to the app can view results. Only administrators can start scans.

```{toctree}
:hidden:

getting-started
user-features
admin-features
```
