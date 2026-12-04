---
og:description: "Install DKubeX on a cluster with no internet access: a Harbor registry with mirrored images, K3s installed offline, Helm, and the DKubeX installer chart."
myst:
  html_meta:
    description: "Install DKubeX on a cluster with no internet access: a Harbor registry with mirrored images, K3s installed offline, Helm, and the DKubeX installer chart."
---

# Air-gapped installation

An air-gapped installation runs DKubeX on a cluster with no internet access. The cluster pulls every
image from a container registry on your own network instead of from the public registries. The setup
has four parts:

1. [Set up the container registry](#1-set-up-the-container-registry): install Harbor and mirror the DKubeX images into it.
2. [Install K3s offline](#2-install-k3s-offline).
3. [Install Helm](#3-install-helm).
4. [Install DKubeX](#4-install-dkubex).

Values in angle brackets, such as `<version-tag>`, are placeholders: replace them with your own values.

## What you need

- **Docker and docker compose.** See [Install Docker Engine on Ubuntu](https://docs.docker.com/engine/install/ubuntu/).
- **python3.**
- **A node for the registry** that the cluster can reach.

## 1. Set up the container registry

### Install Harbor

1. Copy the Harbor installation script out of the DKubeX backend image:

   ```bash
   sudo docker run --rm -it -v $PWD:/copy ghcr.io/dkubeio/dkubex-backend:dev \
    cp /dkubex/install_harbor.sh /copy/
   ```

2. Run the Harbor installation:

   ```bash
   sudo ./install_harbor.sh
   ```

3. The script writes the registry credentials to `harbor-registry-credentials.env`. Show them:

   ```bash
   cat harbor-registry-credentials.env
   ```

### Mirror the images

The `pull_push_images.sh` script in the backend image pulls the DKubeX images and pushes them to your
registry. By default it mirrors the platform images. To mirror the application images, or all
images, add the `--images-file` argument to the command:

- Application images: `--images-file /dkubex/images/images-apps.txt`
- All images: `--images-file /dkubex/images/images-all.txt`

Run the command that matches your registry.

**A registry with a valid certificate:**

```bash
sudo docker run --rm -it --group-add "$(getent group docker | cut -d: -f3)" -v /var/run/docker.sock:/var/run/docker.sock ghcr.io/dkubeio/dkubex-backend:<version-tag> /dkubex/pull_push_images.sh --target-registry <target-registry> --target-user '<username>' --target-password <password/token> --source-password <token for dkubeio container repo>
```

**A registry with a self-signed certificate**, whose CA certificate is in `/etc/docker/certs.d`
(`install_harbor.sh` places the CA certificate there for you):

```bash
sudo docker run --rm -it --group-add "$(getent group docker | cut -d: -f3)" -v /var/run/docker.sock:/var/run/docker.sock -v /etc/hosts:/etc/hosts -v /etc/docker/certs.d:/etc/docker/certs.d ghcr.io/dkubeio/dkubex-backend:<version-tag> /dkubex/pull_push_images.sh --target-registry <target-registry> --target-user '<username>' --target-password <password/token> --source-password <token for dkubeio container repo>
```

**For example, with the Harbor registry from [Install Harbor](#install-harbor):**

```bash
sudo docker run --rm -it --group-add "$(getent group docker | cut -d: -f3)" -v /var/run/docker.sock:/var/run/docker.sock -v /etc/hosts:/etc/hosts -v /etc/docker/certs.d:/etc/docker/certs.d ghcr.io/dkubeio/dkubex-backend:dev /dkubex/pull_push_images.sh --target-registry registry-server.dkubex.io:8443/dkubex --target-user 'robot$dkubex+dkubex' --target-password <harbor-token> --source-password <dkubeio-registry-token>
```

## 2. Install K3s offline

For the full K3s procedure, see the
[K3s air-gap installation documentation](https://docs.k3s.io/installation/airgap).

### Point K3s at the registry

1. Create the registry configuration file:

   ```bash
   sudo mkdir -p /etc/rancher/k3s
   sudo vim /etc/rancher/k3s/registries.yaml
   ```

2. Give it this content:

   ```yaml
   mirrors:
     "registry-server.dkubex.io:8443":
       endpoint:
         - "https://registry-server.dkubex.io:8443"

   configs:
     "registry-server.dkubex.io:8443":
       tls:
         insecure_skip_verify: true
   ```

3. Add the registry to `/etc/hosts`:

   ```text
   <harbor-node-ip> registry-server.dkubex.io
   ```

### Load the K3s air-gap images

1. Download the air-gap images:

   ```bash
   curl -L -o k3s-airgap-images-amd64.tar.zst \
    "https://github.com/k3s-io/k3s/releases/download/v1.36.3%2Bk3s1/k3s-airgap-images-amd64.tar.zst"
   ```

2. Create the image directory:

   ```bash
   sudo mkdir -p /var/lib/rancher/k3s/agent/images/
   ```

3. Copy the images into it:

   ```bash
   sudo cp k3s-airgap-images-amd64.tar.zst \
    /var/lib/rancher/k3s/agent/images/k3s-airgap-images-amd64.tar.zst
   ```

### Get the K3s binary and install script

1. Download the K3s binary:

   ```bash
   curl -Lo k3s \
    https://github.com/k3s-io/k3s/releases/download/v1.36.3%2Bk3s1/k3s
   ```

2. Make it executable and copy it into place:

   ```bash
   chmod +x k3s
   sudo cp k3s /usr/local/bin/
   ```

3. Download the install script:

   ```bash
   curl -Lo install.sh https://get.k3s.io
   chmod +x install.sh
   ```

### Default route

````{note}
Set up a default route if the node doesn't already have one. Check with `ip r | grep default`:

```bash
sudo ip link add dummy0 type dummy

sudo ip link set dummy0 up

sudo ip addr add 203.0.113.254/31 dev dummy0

sudo ip route add default via 203.0.113.255 dev dummy0 metric 1000
```
````

### Install the cluster

1. Install the server node:

   ```bash
   INSTALL_K3S_SKIP_DOWNLOAD=true \
    ./install.sh \
    --disable traefik \
    --disable metrics-server
   ```

2. Set up the kubeconfig:

   ```bash
   sudo chmod +r /etc/rancher/k3s/k3s.yaml
   mkdir -p ~/.kube
   cp /etc/rancher/k3s/k3s.yaml ~/.kube/config
   ```

3. Install each worker node:

   ```bash
   INSTALL_K3S_SKIP_DOWNLOAD=true \
   K3S_URL=https://<SERVER_IP>:6443 \
   K3S_TOKEN=<YOUR_TOKEN> \
   ./install.sh
   ```

### Uninstall K3s

To remove K3s from a node:

```bash
sudo /usr/local/bin/k3s-uninstall.sh
```

## 3. Install Helm

```bash
curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-4
chmod 700 get_helm.sh
./get_helm.sh
```

## 4. Install DKubeX

1. Edit the values file:

   ```bash
   vim values.yaml
   ```

   Set the registry, turn on air-gap mode, and set the storage class. Add other fields, such as NFS or
   the database, if you need them (see [Production recommendations](installation.md#production-recommendations)
   and [External PostgreSQL](installation.md#external-postgresql)). Every value is listed in the
   [Helm Values Reference](../reference/helm-values.md).

   ```yaml
   registry:
     server: "registry-server.dkubex.io:8443/dkubex"
     username: "robot$dkubex+dkubex"
     token: "<harbor token>" # Generated in harbor-registry-credentials.env by install_harbor.sh script
   airgap:
     enabled: true
   storageClassName: <storage-class-name>
   ```

   For example:

   ```yaml
   registry:
     server: registry-server.dkubex.io:8443/dkubex
     username: "robot$dkubex+dkubex"
     token: "<harbor token>" # Generated in harbor-registry-credentials.env by install_harbor.sh script
   airgap:
     enabled: true
   ```

2. Install DKubeX:

   ```bash
   helm install -n dkubex --create-namespace \
    dkubex-installer helm/installer \
    -f values.yaml --timeout 900s
   ```

## Related pages

- [Installation](installation.md): the standard install, with hardware requirements and production recommendations.
- [Helm Values Reference](../reference/helm-values.md): every value of the installer chart, with its default.
- [Uninstall DKubeX](uninstall.md): remove DKubeX from the cluster.
