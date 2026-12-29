# Changelog

## 1.2.0

- **Products can be added and changed**: name, description, categories, quantity prices, sizes and visibility. New products stay hidden until you show them.
- Color zones can be added and changed, with their first color and the colors customers can choose.
- Print zones can be listed, changed and copied from one product to others: price, products, visibility and what customers may change. New ones are still placed in the dashboard.
- Fabrics can be added and changed, with composition, weight, price and products. New fabrics stay hidden until you show them.
- **Product photos, 3D models and fabric pictures** can be added through an upload link. The server makes the print template from a new 3D model.
- Brand logos, your own logos that are on a product from the start, can be added and changed in light, dark and recolorable versions. New ones stay hidden.
- **Shop settings** can be changed: currency, VAT, language, units, page title, colors, layout and features. This is off unless you allow it separately.
- **An assistant that signed in with Read and change can delete products** that no quote, saved design or cart uses. An API key can do it if you create it with **Change and delete** for products.
- `get_workspace_setup` now lists the next steps until the shop can take a quote.
- **Connect again to use print zones, fabrics, brand logos and shop settings.** A connection or an API key made before keeps the access it had.
- Added skills for products, color zones, print zones, fabrics, brand logos and shop settings. All 36 tools are documented.

## 1.1.0

- **Sign in instead of entering a key.** The Claude Code plugin now connects by signing in to Konfiwear. If you used version 1.0, enter `/mcp` once and sign in. [An API key](INSTALL.md#connect-with-an-api-key) still works for other assistants.
- **ChatGPT works**, on ChatGPT Business, Enterprise and Edu. See the [guide](docs/chatgpt.md).
- Added skills for patterns and designs, including uploading SVG artwork through a link.
- Documented all 24 tools. New since 1.0: patterns, designs, products (read only), and artwork uploads.
- Deleting is new and needs an API key created with **Change and delete**. Keys made for version 1.0, and assistants that signed in, cannot delete with these tools.
- Palettes can now be hidden. Categories and fonts show how much they are used.
- The release check now compares the docs and skills with the tool list of the server.

## 1.0.2

- Replaced the template icon with the official Konfiwear shirt mark in Claude Code and the Claude upload package.
- Added a release check for the approved icon. Skills, permissions and connection settings are unchanged.

## 1.0.1

- Licensed the plugin, skills, examples and documentation under Apache 2.0 and added the license identifier to the Claude manifest.
- Added copyright attribution and clarified which brand assets are reserved.
- Included LICENSE, NOTICE and TRADEMARKS.md in the Claude upload package and added automated checks for them.

The MCP connection, permissions and six workflows are unchanged.

## 1.0.0

- Added six Claude skills for onboarding, full workspace setup, colors, palettes, categories and fonts.
- Added a Claude Code marketplace plugin with protected key entry and a separate Claude upload package for use with a custom connector.
- Documented 11 MCP tools, their permissions and a sample club setup.

Claude requires a deployment with the Konfiwear MCP endpoint enabled. **ChatGPT is coming soon** after OAuth support is available.
