# Install Konfiwear

| Where you work | What to do |
| --- | --- |
| Claude web, Desktop or phone | [Add the connector](docs/claude.md#claude-web-and-desktop), then upload the skills if you want them |
| Claude Code | [Install the plugin](docs/claude.md#claude-code). It includes the connection and the skills |
| ChatGPT | [Add the server](docs/chatgpt.md) |
| Cursor and other assistants | [Connect with an API key](#connect-with-an-api-key) |

You need a Konfiwear workspace. On hosted plans, it must be on Pro or Enterprise.

## Connect by signing in

Claude, Claude Code and ChatGPT connect this way. There is no key to copy or keep.

1. Add the server in your assistant. The guides above show where.
2. A Konfiwear page opens in your browser. Sign in the way you always do.
3. Choose the workspace, and **Read and change** or **Read only**. For a first look, choose **Read only**.
4. Tick **Shop settings** only if the assistant may also see or change currency, VAT, language, colors and features. Only owners and developers see this box.
5. Press **Allow**.

One connection is for one workspace. The assistant can never do more than you can, and its access changes when your role does. The only thing an assistant connected this way can delete is a [product that nothing uses](docs/tools.md#deleting), and only with **Read and change**.

## Connect with an API key

Use a key for Cursor and other assistants, when several people share one connection, or when the assistant may [delete unused items](docs/tools.md#deleting).

1. As a workspace owner, open **Settings → API and MCP** and press **Connect**. Pick your assistant. If it can also sign in, choose **With an API key** first. Then press **Create key**. With this key an assistant can read and change what the tools cover, prices included, and cannot delete with these tools or reach the shop settings. It expires in 90 days.
2. Save the key in a password manager. It is shown once.
3. Follow the setup in the same window. It holds the server address and the header name `x-api-key`.

To let an assistant delete, create a key under **API keys** instead. Start from **AI assistant** and choose **Change and delete** only for the areas you want to clean up. To let it change currency, VAT and other settings of the shop, choose **Change** for **Shop settings** there.

Whoever holds a key can also use it in the Konfiwear REST API, where it can delete products, patterns, designs and the graphics of the library. Enter it only in the settings of your assistant. Never paste it into a chat, a repository or a screenshot.

## Verify the connection

Start a new conversation and ask the following.

> Use get_workspace_setup. Show the workspace name, counts and missing areas. Do not change anything.

Check the workspace name against the dashboard. An area that is not listed is one the assistant cannot see. A zero means the area is empty. If something is not as expected, stop and [check the connection](docs/troubleshooting.md).

Try the [sample workspace](examples/README.md) in a test workspace only.

## Disconnect

Remove the connector or the plugin in your assistant. Then, in the Konfiwear settings, open your profile and press **Disconnect** next to it. Whoever manages the API keys finds all connections and keys under **Settings → API and MCP**. Access ends at once.
