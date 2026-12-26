# Release checks

Use Python 3.10 or later. Run these checks from the repository root.

```sh
python scripts/check.py
claude plugin validate . --strict --profile directory
claude plugin validate .claude-plugin/marketplace.json --strict
```

The Python check validates local links, the plugin and marketplace settings, tool coverage and the sample data. It writes a reproducible skills-only ZIP for Claude web and Desktop. Its manifest omits the Claude Code credential prompt. Both distributions include the Apache license, copyright notice and trademark guidelines. The GitHub marketplace uses the full repository with the protected connection configuration.

Before tagging a version, compare [the tool reference](tools.md) to the current Konfiwear MCP tool list. Test the [sample](../examples/README.md) twice against an empty sandbox. Confirm that the second pass creates no duplicates, palette order is preserved and the workspace counts match. Use the actual connector for a final read-only check once the server is available.

Update the version in the plugin manifest and the changelog together. Attach `dist/konfiwear-claude.zip` to the corresponding GitHub release. The installation guide links to this exact asset name. Never include a key, captured customer responses or local settings in the release.
