# Using Image Scanner

## Overview

The Overview page summarises the latest results:

- **Images:** how many images were found, split into DKubeX and third-party.
- **Components:** how many apps, platform components and workloads use them.
- **Critical:** the number of critical findings, and how many images have at least one.
- **Updates available:** images with a newer upstream tag, and images on a moving tag such as `latest`.
- **Vulnerabilities:** findings by severity, and how many have a fix available.
- **Most vulnerable images:** ranked by critical, then high findings.
- **Sources:** each source with the version it was read from (for example `dev@<commit>` for the app catalogue), when it was last refreshed, and any errors.
- **Coverage:** how many images were scanned, failed to scan, are not scanned yet, or are not in any registry.

Click any number to jump to the matching, pre-filtered list of images.

## Images

![Images page](./media/screenshot-2.png)

The Images page lists every image, sorted by severity. For each image you see:

- the image name, tag and registry,
- its origin (DKubeX or third-party),
- the components that use it,
- its vulnerability counts (C = critical, H = high, M = medium, L = low),
- whether a newer tag exists,
- when it was last scanned.

Use the search box and filters to narrow the list by source, origin, severity, update status or scan status. Click a row to open the image's details.

**Not in registry** means the image exists only on a node (for example, an image built locally on a development cluster), so there is nothing to scan.

## Components

The Components page has a tab per source: **App charts**, **Platform** and **Live cluster**. Each component shows its version, its total findings and its images. Click a component to expand it. Inside, images are grouped as:

- **Own images:** images the component's chart deploys directly.
- **Subchart:** images from a chart it bundles (for example ModelStudio › kserve).
- **Pulled at runtime:** images the component starts on demand, such as model servers.

## Image details

An image's page shows:

- **Latest scan:** severity counts, fixable findings, OS, size, build date and digest.
- **Upstream:** the newest tag of the same form, the newest within the same major version, and the list of newer tags.
- **Used by:** every component and workload that uses the image.
- **Vulnerabilities:** every finding with its severity, ID (linked to its advisory), package, installed and fixed versions. Filter by severity, search, or show fixable findings only.
- **Scan history:** past scans of this image.

## Activity

The Activity page lists every inventory refresh, scan and update check, newest first. Click a row to see its log.
