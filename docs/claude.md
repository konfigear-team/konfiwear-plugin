# Connect Claude

[Create a workspace key](../INSTALL.md#get-a-workspace-key) first. Use one connection per workspace to prevent duplicate tool sets. The hosted endpoint uses Streamable HTTP at `https://konfiwear.com/api/mcp`. Confirm that your deployment shows that address before using the bundled Claude Code configuration.

## Claude web and Desktop

1. In Claude, open **Connectors**, choose **Add** and add a custom web connector. Use the exact server address from the Konfiwear dashboard. Check the domain before entering any credentials.
2. Choose **API key** as the sign-in method and a custom header named `x-api-key`. Enter just the key in the credential field. Save and enable the connector.
3. For the six guided workflows, download [konfiwear-claude.zip](https://github.com/konfigear-team/konfiwear-plugin/releases/latest/download/konfiwear-claude.zip). In Claude's plugin settings, upload the custom plugin and enable it. This package contains the skills only. The connector from step 2 supplies access to Konfiwear.
4. Open a new chat and [verify the connection](../INSTALL.md#verify-the-connection). If plugin uploads are unavailable on your plan, the connector still provides tools. Use the [example prompts](../examples/README.md) directly.

On a managed plan, ask the administrator to review access before adding the connector. Anyone allowed to use a shared key can exercise its permissions. Prefer the narrowest suitable scopes.

## Claude Code

Use a current Claude Code with support for sensitive plugin settings. Run these slash commands one at a time in Claude Code.

```text
/plugin marketplace add konfigear-team/konfiwear-plugin
/plugin install konfiwear@konfiwear-plugins
/reload-plugins
```

Enter the key only in the masked **Konfiwear workspace API key** prompt. The plugin uses Claude Code's credential store. If no prompt appears, open `/plugin`, select the installed plugin and configure it. Stop if your version lacks a protected field. Do not edit the header in the repository.

Open `/mcp` to check the connection, then run `/konfiwear:onboarding`. The plugin bundles the six skills and the hosted MCP configuration. Skip the separate upload and manual connector. For another deployment, use its own connector following the web instructions above.

## Maintain access

- Rotate the key before expiry. Update the protected setting, confirm the workspace with a read-only check, then revoke the old key. Revoke a suspected leak immediately.
- To update Claude Code, refresh the marketplace in `/plugin`, update the installed plugin and reload. For a manual upload, replace the package with the latest release.
- For help, see [Anthropic's connector guide](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) and [plugin guide](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).
