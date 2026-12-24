---
og:description: "Security in DKubeX: who can do what, sign-in and SSO, TLS and certificates, where secrets are kept, network exposure, and the workspace SSH ports a cluster operator opens."
myst:
  html_meta:
    description: "Security in DKubeX: who can do what, sign-in and SSO, TLS and certificates, where secrets are kept, network exposure, and the workspace SSH ports a cluster operator opens."
---

# Security

This page covers who can do what on DKubeX, how users sign in, how traffic is encrypted, where secrets
are kept, and which ports the platform uses.

## Who can do what

| Role | What they do |
|---|---|
| **Platform administrator** | Uses the admin console to manage platform settings, OAuth2 and single sign-on (SSO), TLS certificates, and platform maintenance. |
| **Cluster operator** | Has direct access to the cluster (`kubectl`). Reads logs, manages secrets, and sets firewall and network access rules. |
| **Users** | Reach the platform over HTTPS, sign in with SSO or a local account, and use the workspaces and applications they are allowed to use. |

Users and their roles are managed in [User Management](user-management.md).

## Sign-in and SSO

Users sign in with a local account (email and password), or through single sign-on when **OAuth2
Proxy** is turned on. See
[Configure authentication (OAuth2)](configuration.md#configure-authentication-oauth2).

If single sign-on fails or is set up wrongly, an administrator can still sign in with the local
administrator email and password, and fix the settings under **Config** → **Auth & Certs**.

## TLS and certificates

All platform traffic uses HTTPS on port 443. Port 80 redirects to HTTPS.

Manage the certificate under **Config** → **Auth & Certs**. See
[Enable HTTPS / TLS](configuration.md#enable-https--tls).

## Where secrets are kept

| Secret | Where it is kept |
|---|---|
| OAuth2 and SSO credentials | Kubernetes Secrets in the `dkubex` namespace. |
| TLS certificates and keys | Kubernetes TLS secrets used by the ingress. |
| Database and application credentials | Created automatically for each application and stored as cluster secrets, so the application can reuse them. |

## Network exposure

The platform is reached through one address: port 443 (HTTPS), and port 80, which redirects to HTTPS.
Every page and application behind it requires sign-in.

## Workspace SSH ports

Workspace SSH uses separate ports. Each running workspace gets its own SSH port, in the range
30000–32767 on the cluster's nodes. Users find their host and port under **Settings** → **SSH
access** in their workspace (see [Workspace › SSH access](../applications/workspace/using-your-workspace.md#ssh-access)).
SSH accepts only the keys that the user has added to their workspace.

## Guidance for cluster operators

- To let users connect with SSH, allow TCP 30000–32767 to the cluster nodes, from the networks your
  users connect from. On cloud clusters (AKS, EKS), add this rule to the node security group.
- If the nodes have no public IP, users must connect from inside the cluster's network, for example
  over a VPN.
- If you don't want SSH access, keep these ports closed. Users can still use the workspace
  **Terminal** in the browser.
- Expose port 443 only to the networks that need it, and use a certificate issued for your DNS name.
- Turn on Secrets encryption at rest, the API audit log and the kubelet's `seccompDefault` on the
  cluster. See [Cluster hardening](../install/installation.md#cluster-hardening).

:::{tip}
**Can't connect?** If `ssh` times out, the SSH port is blocked by a firewall. Ask your administrator to
allow your network to reach ports 30000–32767 on the cluster.
:::
