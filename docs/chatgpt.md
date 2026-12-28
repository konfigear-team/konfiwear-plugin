# Connect ChatGPT

ChatGPT connects by signing in. It needs ChatGPT Business, Enterprise or Edu, on the web.

1. In ChatGPT, open **Plugins** and add a custom MCP server.
2. Enter the server address `https://konfiwear.com/api/mcp` and choose **OAuth**.
3. [Sign in and allow access](../INSTALL.md#connect-by-signing-in).
4. Start a new chat and [verify the connection](../INSTALL.md#verify-the-connection).

An admin or owner of the ChatGPT workspace adds the server. On Enterprise and Edu, members they allow can add it too.

## Good to know

- ChatGPT cannot connect with a Konfiwear API key. Never paste a key into a chat.
- The only thing ChatGPT can delete in Konfiwear is a [product that nothing uses](tools.md#deleting). It can hide other items.
- The skills in this repository are packaged for Claude. In ChatGPT, use the [example prompts](../examples/README.md).
- When Konfiwear gets new tools, an admin refreshes the tool list in the workspace settings of ChatGPT. For tools in a new area, connect again as well.

[Troubleshooting](troubleshooting.md) · [All tools](tools.md)
