# Connect Claude

The server address is `https://konfiwear.com/api/mcp`. If your Konfiwear runs on another domain, ask an owner for the address under **Settings → API and MCP → Connect**. Signing in may not be available there; then [use an API key](../INSTALL.md#connect-with-an-api-key). Use one connection per workspace.

## Claude web and Desktop

1. In Claude, add a custom connector with the server address and choose **Connect**.
2. [Sign in and allow access](../INSTALL.md#connect-by-signing-in).
3. For the guided workflows, download [konfiwear-claude.zip](https://github.com/konfigear-team/konfiwear-plugin/releases/latest/download/konfiwear-claude.zip). In Claude's plugin settings, upload it and enable it. It contains the skills only; the connector from step 1 gives access to Konfiwear.
4. Open a new chat and [verify the connection](../INSTALL.md#verify-the-connection).

If you cannot upload plugins on your plan, the connector works without them. Use the [example prompts](../examples/README.md).

On Claude Team and Enterprise, an owner adds the connector, and each person signs in with their own Konfiwear account.

## Claude Code

Run these commands one at a time in Claude Code.

```text
/plugin marketplace add konfigear-team/konfiwear-plugin
/plugin install konfiwear@konfiwear-plugins
/reload-plugins
```

Then enter `/mcp`, choose `plugin:konfiwear:konfiwear` and [sign in](../INSTALL.md#connect-by-signing-in). To check the workspace, run `/konfiwear:onboarding`.

The plugin includes the skills and the connection, so skip the upload above. It connects to `konfiwear.com`. For another domain, or [with an API key](../INSTALL.md#connect-with-an-api-key), add the server with the command from the dashboard, and turn off the plugin's own server in `/mcp` so that only one is active.

### Updating from version 1.0

Version 1.0 asked for an API key. From 1.1 the plugin asks you to sign in instead.

1. Enter `/plugin`, open Konfiwear under **Installed** and choose **Update now**. Then run `/reload-plugins`.
2. Enter `/mcp`, choose `plugin:konfiwear:konfiwear` and sign in once.
3. If nothing else uses your old key, revoke it under **Settings → API and MCP**.

## Keep access

- A connection ends after 90 days without use, or when you leave the workspace. Changing your password does not end it.
- When Konfiwear gets tools for a new area, connect again to allow them. Until then the assistant says that it was not given access.
- An API key ends on its own date. Create a new one before that, change it in your assistant, then revoke the old one.

[Anthropic's connector guide](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) · [Anthropic's plugin guide](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
