# Administrator features

Only users whose DKubeX role is `admin` can start jobs. Other users see results only.

## Start scans

- **Run full scan** (Overview): refresh the inventory, scan every image and check every image for updates.
- **Refresh inventory** (Overview): re-read the three sources without scanning.
- **Scan / Check updates** (Images): scan or update-check the images shown. Select rows to act on just those images.
- **Scan now / Check updates** (image details): one image.

Only one job runs at a time; later jobs wait in a queue. A running job can be cancelled from its progress bar or from the Activity page.

## Export

On the **Images** page, **Export** offers:

- **CSV report:** each image with its origin, sources, components, findings, last scan and update status.
- **Image list (.txt):** one image per line, ready to feed to the DKubeX air-gap mirroring script.

Both respect the **Source** filter.

## Configuration

Settings come from the app's values and are shown read-only on the **Settings** page.

| Value | Default | Meaning |
|---|---|---|
| `sources.apps.ref` | `dev` | Branch of the app catalogue to scan (`dev` or `main`) |
| `sources.platform.from` | `cluster` | `cluster`: read the platform definition from the DKubeX image the cluster runs (no GitHub access needed). `github`: read `dkubeio/dkubex` at `sources.platform.ref` |
| `sources.platform.image` | empty | Read the platform definition from this image instead, e.g. `ghcr.io/dkubeio/dkubex-backend:3.1.5` |
| `sources.cluster.excludeNamespaces` | empty | Namespaces to leave out of the live-cluster inventory |
| `scan.scheduleHours` | `24` | Hours between automatic full scans; `0` turns the schedule off |
| `scan.concurrency` | `2` | Images scanned at the same time |
| `scan.timeout` | `30m` | Time limit per image |
| `github.token` / `github.existingSecret` | empty | GitHub token for the private app catalogue |
| `registryAuth.secretName` | `dkubex-registry-secret` | Registry login used to scan private DKubeX images |
| `adminRoles` | `admin` | Roles allowed to start jobs |

## Troubleshooting

| Message | Cause and fix |
|---|---|
| *App charts: not found or no access (no GitHub token is configured)* | Add a GitHub token (see [Getting started](./getting-started.md)). |
| *Platform: … built on the node, not pulled from a registry* | The platform runs a locally built image (typical on development clusters). Set `sources.platform.image` to the installed release's published image, or use `sources.platform.from: github`. |
| *Not in registry* on an image | The image exists only on a node, so it cannot be scanned. Expected on development clusters. |
| *Scan failed* | Open the image to read the error. Network errors on very large images are retried once automatically; scan the image again if it still fails. |
