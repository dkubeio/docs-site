# Configuration

Enable and configure platform components from the admin console under **Config**. The page has six
tabs — **Auth & Certs, Storage, Services, Telemetry, Workspace, Credentials** — and an **Apply** button. The **Credentials** tab holds the **Helm Repository Token** (used to pull
application charts from the built-in dkubeio repository) and the **Container Registry Token** (used by
the cluster to pull platform and application images).

```{figure} ../images/admin-config-auth.png
:alt: The admin console Config page on the Auth & Certs tab — the tab bar (Auth & Certs, Storage, Services, Telemetry, Workspace, Credentials), the OAuth2 Proxy toggle, and the HTTPS / TLS Certificate section with Certificate (PEM) and Private Key (PEM) boxes, each with an Upload file button.
:width: 100%

**Config** → **Auth & Certs**.
```

:::{warning}
Clicking **Apply** redeploys the affected components in the background. Applying an authentication
change can affect every user's ability to sign in — confirm your values before applying, and apply
during a maintenance window. Only one platform deployment (config apply or platform upgrade) can run at
a time. If users can't sign in after an authentication change, see
[Sign-in problems after an authentication change](#sign-in-problems-after-an-authentication-change).
:::

## Configure authentication (OAuth2)

1. Open **Config** → **Auth & Certs**.
2. Turn on **OAuth2 Proxy**.
3. Enter the provider details — **Auth Provider** (**GitHub** or **OIDC**), **Client ID**, **Client
   Secret**, **GitHub Organization** (GitHub only), and **OAuth Redirect URL**.
4. Click **Apply**.

While OAuth is enabled, new users are provisioned automatically on first sign-in and admins do not
create accounts by hand (see [User Management](user-management.md)).

## Sign-in problems after an authentication change

A wrong OAuth2 Proxy setting can stop users from signing in with GitHub. The local administrator
account can still sign in with email and password, so you can undo the change:

1. On the sign-in page, choose **Sign in with email and password** and sign in with the administrator
   email and password (see [Installing DKubeX › Admin account](../install/installation.md#admin-account)).
2. Open the admin console (`/admin`) → **Config** → **Auth & Certs**.
3. Correct the settings, or turn **OAuth2 Proxy** off.
4. Click **Apply**.

## Enable HTTPS / TLS

1. Open **Config** → **Auth & Certs**.
2. Turn on **HTTPS / TLS Certificate**.
3. Provide the **Certificate (PEM)** and **Private Key (PEM)** — paste them in, or use **Upload file**.
4. Click **Apply**.

The ingress serves over HTTPS once the certificate is provisioned.

## Rotate credentials

The **Credentials** tab rotates the tokens DKubeX uses to pull application charts and container images.
The change applies in place, with no reinstall.

1. Open **Config** → **Credentials**. Each token shows **Configured** or **Not set**.
2. To rotate the **Helm Repository Token** (used to pull application charts from the built-in dkubeio
   repository; the card shows the **Repository URL**), paste the new token in **New token**. The token is
   verified against the repository before anything is saved. Applying it restarts the backend, which may
   be briefly unavailable.
3. To rotate the **Container Registry Token** (used by the cluster to pull platform and application
   images; the card shows the **Registry** and **Username**), paste the new token in **New token**. It
   updates the image pull secret.
4. Click **Apply** to save the changes.

```{note}
You can rotate one token or both: leave the **New token** field empty for any token you do not want to
update. Then click **Apply** to save the changes.
```

## Configure other components

The remaining tabs enable and configure the platform's built-in components:

| Tab | Configures |
|---|---|
| **Storage** | Object storage and shared/persistent storage. |
| **Services** | Platform services. |
| **Telemetry** | Observability components. |
| **Workspace** | Developer-workspace defaults (see [Workspace defaults](#workspace-defaults)). |
| **Credentials** | The Helm repository and container registry tokens (see [Rotate credentials](#rotate-credentials)). |

Change the settings on a tab and click **Apply**.

## Workspace defaults

The **Workspace Defaults** card on **Config** → **Workspace** sets the global default resource limits for
user workspaces: **Default CPU Limit (cores)**, **Default Memory Limit (Gi)**, **Default Number of
GPUs** and **Default GPU Memory (MiB)** (per GPU; 0 means the full GPU memory). The defaults are
prefilled when a user installs a workspace; existing workspaces are unaffected. CPU and memory are
limits: the workspace pod requests half of each.

To change the limits for one user's workspace, see
[Workspaces › Resource limits per user](workspaces.md#resource-limits-per-user).

## Follow a deployment

Clicking **Apply** (shown as **Save & Apply** while a tab has unsaved changes) opens a dialog that follows
the deployment. It shows **Applying configuration** ("Processing… This can take a few minutes. Closing
this window does not stop the deployment."), then **Deployment completed** ("The configuration was
applied successfully.") or **Deployment failed** ("The deployment did not complete. See the logs
below.").

## When a deployment fails

If the dialog shows **Deployment failed**, read the logs in the dialog, correct the value and click
**Apply** again.

| What the log shows | Likely cause | What to do |
|---|---|---|
| `Failed to save configuration: …` | A value was rejected, for example an invalid certificate or key, or a sign-in provider address that can't be reached. | Correct the value and click **Apply**. |
| `A deployment operation is already running` | Another Apply or a platform upgrade is in progress. | Wait for it to finish, then click **Apply**. |
| `timed out` or `context deadline exceeded` for a component | The component didn't start in time: its images downloaded slowly or failed to download, a wrong setting makes it keep restarting, or its storage couldn't be created. | Check the setting you changed for that component. If it's correct, ask a cluster operator to check the component's pods. |
| An error downloading a chart | The chart repository can't be reached, or the registry token is wrong or has expired. | Fix network access, or update the token under **Config** → **Credentials** (see [Rotate credentials](#rotate-credentials)), then click **Apply**. |

### What is in effect after a failure

- Your changes stay saved. They aren't reverted. To undo a change, set the previous values and click
  **Apply**.
- Components deployed before the failure already use the new settings. The component that failed may
  not be working.
- Components you switched off have already been removed.

### Fix and retry

1. Correct the setting named in the log.
2. Click **Apply** again.

## Next steps

- [User Management](user-management.md): manage user accounts and sign-in modes
- [Platform Upgrade](../install/platform-upgrade.md): upgrade DKubeX in place; component toggles are preserved
- [Application Management](application-management.md): install and manage applications
