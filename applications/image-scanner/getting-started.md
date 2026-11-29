# Getting started

## Install

1. Sign in to DKubeX as an administrator.
2. Open the **App Store**, find **Image Scanner** (category *Security*), and click **Install**.
3. When the status shows **Ready**, open the app. It is served at `/image-scanner/`, behind your normal DKubeX sign-in.

### Access to the app catalogue

The **App charts** source reads the DKubeX app catalogue (`dkubeio/helm-charts`), which is a private repository. Give the app a GitHub token that can read it:

- either set `github.token` in the app's values,
- or create a Secret named `image-scanner-github` in the `dkubex-apps` namespace with the token under the key `token` (the app picks it up automatically).

Without a token, the **App charts** source shows an error, and the **Platform** and **Live cluster** sources still work.

## Run the first scan

1. On the **Overview** page, click **Run full scan**.
2. A progress bar shows each phase:
   - refresh the inventory from all three sources,
   - scan every image for vulnerabilities,
   - check every image for newer tags.
3. When it finishes, the Overview shows totals by severity, the most vulnerable images and the number of available updates.

The first scan downloads the Trivy vulnerability database (about 3 GB) and takes longest. Large model-server images (vLLM, Triton and others) take several minutes each. Later scans reuse cached results and are faster.

## Next steps

- Browse [Images and Components](./user-features.md) to see what each app and platform component ships.
- See [Administrator features](./admin-features.md) to scan selected images, change the schedule, or export the image list.
