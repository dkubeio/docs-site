# Application Management

Install and manage applications from the admin console under **Applications**. Applications are
installed as declarative Kubernetes resources (an `Application` custom resource that the platform
reconciles into a Helm release), so you never run Helm by hand.

The **Applications** page has three tabs — **Applications** (installed), **Browse Catalog**, and
**Access Requests** — plus a **Manage Repositories** button.

## View installed applications

On the **Applications** tab, each installed application shows its name, **version**, and **CRD** name,
with an **Actions** menu. The status filters on the left group applications by state:

| Filter | Meaning |
|---|---|
| **Installed** | Running applications. |
| **Failed** | Installations that did not complete. |
| **Trial / Licensed / Expired** | Licensing state (see [Licensing](licensing.md)). |

Search installed applications by name with the search box.

## Install an application

1. Open the **Browse Catalog** tab.
2. Narrow the list if needed:
   - **Use Case** filter (AI/ML, Developer Tools, Machine Learning, Monitoring).
   - **Upgrade available** — show only applications with a newer version.
   - **Sort by** — Default, Name (A–Z / Z–A), or Category.
3. On the application's card, click **Install**.
4. Track progress on the **Applications** tab — the status moves through **Installing → Starting →
   Ready**.

If an install fails, the application appears under the **Failed** filter, where you can review the
reason and retry. See [When an install fails](#when-an-install-fails).

## When an install fails

A failed install appears on the **Applications** tab under the **Failed** filter, with the reason. Open
**Actions** on the application and choose:

- **View logs** to see the details.
- **Retry install** to try again.
- **Edit Values & Retry** to change the Helm values first, then try again.

Applications the platform installs for you can't be retried here. Fix them by applying their
configuration again under **Config** (see [Configuration](configuration.md)). Platform tools, such as
pgAdmin and MinIO, also show **Failed** when their route is missing. They can't be retried or
uninstalled from the admin console.

### Reasons for a failed install

Each reason is a label in the application's status timeline.

| Reason | Meaning |
|---|---|
| **ProvisioningFailed** | The application's database, MinIO bucket or Redis user couldn't be created. On a managed PostgreSQL, this is typically because the platform's database user lacks `CREATEROLE` or `CREATEDB` (see [External PostgreSQL](../install/installation.md#external-postgresql)). |
| **HelmInstallFailed** | The chart was rejected during deployment, for example because of repository authentication, an admission webhook, a quota, or a resource that already exists. |
| **RoutingSetupFailed** | The application is running, but its address couldn't be worked out. This is a problem in the application's chart, so retrying won't help. |
| **Cancelled** | The install was cancelled. This shows briefly, then the application is removed. |
| **Installation error** | A generic error. Use **View logs** for the details. |

### Installs that stay in Installing

Some problems don't fail an install. If the application's images can't be pulled, or the cluster
doesn't have enough CPU, memory or GPU for it, the application stays **Installing**. DKubeX keeps
waiting for its pods for up to 48 hours. Check **View logs**, and use **Cancel install** to stop the
install.

### Expired licenses

A license never fails an install. An application whose license has expired shows under the
**Expired** filter, and users are blocked when they open it. See [Licensing](licensing.md).

### Retrying a failed install

Retrying is safe. A retry reinstalls the application in place and reuses the database, bucket and
credentials already created for it, so the data in its database is kept. Anything stored only inside
the application's own deployment is removed and recreated. Clicking **Install** on a failed
application retries it the same way.

### Cancelling an install or upgrade

To stop an install or upgrade in progress, click **Cancel install** on the application's card, or
open **Actions** → **Cancel installation**. A cancelled install is removed. A cancelled upgrade returns
the application to its previous version.

### Who can do what

| Action | Who |
|---|---|
| Retry an install | Any user who can open the application catalog. |
| Retry with changed values (**Edit Values & Retry**) | Administrators. |
| See the reason (**View logs**) | Administrators. |
| Uninstall | Administrators. |
| Cancel an install | Administrators, or the user who started the install. |

(manage-users-and-roles-for-an-application)=
## Manage users and roles for an application

1. On the **Applications** tab, open **Actions** on the installed application → **Manage Users & Roles**.
2. Assign users and set each user's role (**User** or **Admin**).
3. Save.

The assigned users can open the application through single sign-on on their next sign-in.

## Upgrade or reconfigure an application

1. On the **Applications** tab, open **Actions** on the installed application → **Edit Values & Update**.
2. Change the version and/or the Helm values.
3. Apply the update. The application updates in place and stays available.

If an update fails, the application keeps running on its previous version, so you can review the logs
and try again.

## Uninstall an application

1. On the **Applications** tab, open **Actions** on the installed application → **Uninstall**.
2. Confirm.

The application is removed and returns to the catalog with an **Install** button.

## Manage repositories

The catalog aggregates applications from the registered Helm repositories.

1. On the **Applications** page, click **Manage Repositories**.
2. Add or remove Helm repositories.

Newly added repositories' applications appear in **Browse Catalog** (the catalog refreshes
periodically; use the refresh control to update immediately).

## Next steps

- [Access Requests](access-requests.md): approve or dismiss requests for access to an application
- [Licensing](licensing.md): add and manage the licenses applications need
- [Configuration](configuration.md#rotate-credentials): rotate the Helm Repository Token used to pull application charts
