# Release checks

Use Python 3.10 or later. Run these from the root of the repository.

```sh
python scripts/check.py
claude plugin validate . --strict --profile directory
claude plugin validate .claude-plugin/marketplace.json --strict
```

The Python check compares the docs and skills with `tools.json`, checks links, settings and the sample, and builds the ZIP for Claude web and Desktop. That ZIP holds the skills and the license files, not the connection.

## When the server changes

`tools.json` is a copy of the tool list that the Konfiwear server writes in its own tests. Never edit it by hand.

1. Wait until the change is live.
2. Copy the new `tools.json` here and run the check. It names every tool that is missing from the docs or the skills, and every one that no longer exists.
3. Update [the tool reference](tools.md), the skills and the [sample](../examples/README.md).

## Before a release

1. Run the [sample](../examples/README.md) twice in an empty test workspace. The second run must create no duplicates.
2. Install the plugin from the branch in Claude Code, sign in and run the onboarding skill.
3. Raise the version in the plugin manifest and add it to the changelog.
4. Attach `dist/konfiwear-claude.zip` to the GitHub release. The Claude guide links to this exact name.

Never include a key, customer data or local settings.
