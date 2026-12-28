<img src="assets/konfiwear.svg" width="70" alt="Konfiwear">

# Konfiwear for AI assistants

Tell your assistant what your club or brand looks like, and it sets up your Konfiwear workspace: colors, palettes, color zones, categories, products with prices, print zones, fabrics, Google Fonts, patterns and designs. This repository has the Claude plugin, its skills and the guides for the 32 tools of the Konfiwear Model Context Protocol (MCP) server.

[Install](INSTALL.md) · [Try a club brief](examples/README.md) · [All 32 tools](docs/tools.md) · [Troubleshooting](docs/troubleshooting.md)

| Assistant | How it connects |
| --- | --- |
| [Claude web, Desktop and phone](docs/claude.md#claude-web-and-desktop) | Sign in. Skills as an optional upload |
| [Claude Code](docs/claude.md#claude-code) | Sign in. The plugin includes the skills |
| [ChatGPT Business, Enterprise and Edu](docs/chatgpt.md) | Sign in |
| [Cursor and others](INSTALL.md#connect-with-an-api-key) | API key |

You need a Konfiwear workspace. On hosted plans, it must be on Pro or Enterprise.

## Quick start for Claude Code

Run these commands one at a time.

```text
/plugin marketplace add konfigear-team/konfiwear-plugin
/plugin install konfiwear@konfiwear-plugins
/reload-plugins
```

Enter `/mcp`, choose `plugin:konfiwear:konfiwear` and sign in. Then start with a check that changes nothing.

> Check my Konfiwear workspace. Show its name, what is already set up, and which areas you cannot see. Make no changes.

Next, try a small change with a preview.

> Compare Harbor Navy (#102B46), Surf (#17B6AE) and Chalk (#F7F5EF) with my existing colors. Preview a Home palette in that order. Wait for my approval before saving.

## Skills

| Skill | When to use it |
| --- | --- |
| [Onboarding](skills/onboarding/SKILL.md) | Check the connection, the workspace and what is still empty |
| [Workspace setup](skills/workspace-setup/SKILL.md) | Apply a complete brand brief in stages |
| [Color management](skills/color-management/SKILL.md) | Import colors and keep supplied print recipes |
| [Palette management](skills/palette-management/SKILL.md) | Build, reorder, hide or delete palettes |
| [Category management](skills/category-management/SKILL.md) | Create, move, hide or clean up categories |
| [Font management](skills/font-management/SKILL.md) | Find Google Fonts, change labels, clean up unused fonts |
| [Product management](skills/product-management/SKILL.md) | Add products, set prices and sizes, find what is missing |
| [Print zones](skills/print-zones/SKILL.md) | Price, limit, hide and copy the places for logos and texts |
| [Fabrics](skills/fabrics/SKILL.md) | Add fabrics with composition, weight, price and products |
| [Color zones](skills/color-zones/SKILL.md) | Name the parts of a garment customers can recolor, and their colors |
| [Pattern management](skills/pattern-management/SKILL.md) | Add repeating SVG artwork and choose its products |
| [Design management](skills/design-management/SKILL.md) | Add SVG designs that customers can recolor, with price and products |

## What an assistant can and cannot do

- **It changes your live workspace.** Ask for a preview first when you are not sure. One request can lead to several saves.
- **It hides rather than deletes.** The one thing an assistant that signed in can delete is a product that nothing uses. With these tools, only an API key that you allow to delete can also remove palettes, empty categories and unused fonts, patterns and designs. Colors, color zones, print zones and fabrics are never deleted.
- **It can change prices that customers see.** The skills show you the old and the new prices first and wait for your yes.
- **It cannot add product photos, 3D models or fabric pictures**, place new print zones, remove sizes, upload font files, or change category images and sort order. Use the dashboard for these.
- **It cannot see quotes, orders or customers.**

Never share API keys, upload links or customer data in a chat or an issue.

## License and trademarks

Copyright 2026 KONFIGEAR SP, S.L.

The plugin code and configuration, skills, examples and documentation are available under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attribution. The [Konfiwear logo and plugin icon](TRADEMARKS.md) are excluded from this license. All rights in those brand assets are reserved.

The hosted MCP server and Konfiwear backend remain proprietary. Access to the service requires a Konfiwear workspace with API access and is subject to the [Konfiwear terms of service](https://konfiwear.com/terms-of-service).

## Maintaining the plugin

The hosted server runs in Konfiwear. This repository contains the connection settings, skills, examples and documentation. Run `python scripts/check.py` to validate the release offline and build the Claude upload package. See [release checks](docs/releasing.md) and [changelog](CHANGELOG.md).
