# Install Konfiwear for Claude

| Where you work | What to install |
| --- | --- |
| Claude web or Desktop | [Custom connector and six skills](docs/claude.md#claude-web-and-desktop) |
| Claude Code | [GitHub marketplace plugin](docs/claude.md#claude-code) with the server connection included |
| ChatGPT | [Coming soon](docs/chatgpt.md) |

## Get a workspace key

1. Open the intended Konfiwear workspace. On hosted plans you need Pro or Enterprise with API access. The deployment must have MCP enabled.
2. As a workspace owner, open **Settings → API keys → Connect an AI assistant**. Check the address against the one in [the Claude guide](docs/claude.md). If the card is missing, see [troubleshooting](docs/troubleshooting.md).
3. Select **Create key for an assistant**. The preset grants read and write access to colors (including palettes), categories and fonts for 90 days. Reduce permissions for narrower tasks. For a read-only trial, use a standard key with just the relevant read scopes.
4. Save the key in a password manager when shown. Choose one connection method above. Enter the key only in the protected setup field. Never paste it into a prompt, terminal command, repository or screenshot.

## Verify the connection

Start a fresh conversation and ask the following.

> Use get_workspace_setup. Show the workspace name, counts and missing areas. Do not write anything.

Check the workspace name against the dashboard. A missing count means the key cannot see that area. A zero count means the area is empty. If anything is unexpected, stop and [check the connection](docs/troubleshooting.md).

Try the [sample workspace](examples/README.md) only after confirming the destination. To disconnect, remove the connector or disable the plugin and revoke the key in Konfiwear.
