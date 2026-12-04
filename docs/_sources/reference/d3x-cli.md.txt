---
og:description: "The d3x command-line tool that comes with every DKubeX workspace: publish an app you built in your workspace as a tile in the DKubeX app rail, and the commands to list, check and remove it."
myst:
  html_meta:
    description: "The d3x command-line tool that comes with every DKubeX workspace: publish an app you built in your workspace as a tile in the DKubeX app rail, and the commands to list, check and remove it."
---

# d3x CLI Reference

`d3x` is the DKubeX command-line tool that comes with every workspace. Use it to publish an app you
built in your workspace as a tile in the DKubeX app rail. You don't need to rebuild an image or set
anything up on the platform.

Run `d3x` in your workspace **Terminal**.

:::{note}
`d3x` only publishes your app: it creates the URL and the tile. It does not start your server. You
start the server yourself. Until you do, opening the app shows a 502 error.
:::

## Commands

| Command | What it does |
|---|---|
| `d3x app create --name <name> --port <port>` | Publishes a new app tile on the DKubeX app rail, listening on the port you give. |
| `d3x app list` | Lists the apps published from this workspace and their status. |
| `d3x app delete --name <name>` | Removes the app's tile and route from the DKubeX app rail. |
| `d3x app status --name <name>` | Shows the details, health and route of one app. |
| `d3x version` | Prints the version of the `d3x` tool. |

For a full walk-through, where a coding agent builds an app and publishes it for you, see
[Building, Hosting, and Publishing an App with a Coding Agent](../tutorials/coding-agents/building-and-hosting-an-app-in-dkubex-workspace-with-a-coding-agent.md).
