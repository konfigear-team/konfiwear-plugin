<img src="assets/konfiwear.svg" width="70" alt="Konfiwear">

# Konfiwear for Claude

Turn a club's brand brief into workspace colors, home and away palettes, product categories and Google Fonts. Six skills guide Claude through eleven tools on the Konfiwear Model Context Protocol (MCP) server.

[Install](INSTALL.md) · [Try a club brief](examples/README.md) · [Explore all 11 tools](docs/tools.md) · [Troubleshooting](docs/troubleshooting.md)

| Platform | Availability in v1.0 |
| --- | --- |
| [Claude web and Desktop](docs/claude.md#claude-web-and-desktop) | Connect a workspace and add the skills package |
| [Claude Code](docs/claude.md#claude-code) | Install the plugin from GitHub |
| [ChatGPT](docs/chatgpt.md) | **Coming soon** · waiting for OAuth |

**Server availability** — Both Claude options require the Konfiwear MCP rollout. Check for **Connect an AI assistant** in your workspace under **Settings → API keys**. Installing this plugin alone does not enable the server.

## Quick install for Claude Code

After [creating a workspace key](INSTALL.md#get-a-workspace-key), run the following in Claude Code 2.1.275 or later. Enter your key only in the protected plugin setting.

```text
/plugin install konfiwear --marketplace konfigear-team/konfiwear-plugin
```

For Claude web and Desktop, [connect the server and upload the skills](docs/claude.md#claude-web-and-desktop).

## Start with a read-only check

> Check my Konfiwear workspace. Show its name, what is already set up, and which areas you cannot see. Make no changes.

Then try a small change with a preview.

> Compare Harbor Navy (#102B46), Surf (#17B6AE) and Chalk (#F7F5EF) with my existing colors. Preview a Home palette in that order. Wait for my approval before saving.

## Choose a workflow

| Skill | When to use it |
| --- | --- |
| [Onboarding](skills/onboarding/SKILL.md) | Verify the workspace, access and empty areas |
| [Workspace setup](skills/workspace-setup/SKILL.md) | Plan and apply a complete brand brief in stages |
| [Color management](skills/color-management/SKILL.md) | Import screen colors and preserve supplied print recipes |
| [Palette management](skills/palette-management/SKILL.md) | Build home and away palettes or reorder existing swatches |
| [Category management](skills/category-management/SKILL.md) | Create paths, move branches and review visibility changes |
| [Font management](skills/font-management/SKILL.md) | Find Google Fonts and manage labels and previews |

## What changes in Konfiwear

Saves affect the connected workspace. A request can involve several independent writes. Ask for a preview when reviewing a brief. Claude can hide colors, categories and fonts. Deletion, font file uploads, category images and global ordering remain in the dashboard.

**Protect your key.** Enter it only in the connector or protected plugin prompt. Never share keys, customer data or unredacted logs in a chat or issue.

## License and trademarks

Copyright 2026 KONFIGEAR SP, S.L.

The plugin code and configuration, skills, examples and documentation are available under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution. The [Konfiwear logo and plugin icon](TRADEMARKS.md) are excluded from this license. All rights in those brand assets are reserved.

The hosted MCP server and Konfiwear backend remain proprietary. Access to the service requires a Konfiwear workspace with API access and is subject to the [Konfiwear terms of service](https://konfiwear.com/terms-of-service).

## Maintaining the plugin

The hosted server runs in Konfiwear. This repository contains the client configuration, shared skills, examples and documentation. Run `python scripts/check.py` to validate the release offline and build the Claude upload package. See [release checks](docs/releasing.md) and [changelog](CHANGELOG.md).
