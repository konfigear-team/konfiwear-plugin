# Troubleshooting

| What you see | What to do |
| --- | --- |
| No **Connect** button in **Settings → API and MCP** | The workspace needs a plan with API access: Pro or Enterprise on hosted plans. Signing in needs it too. If the plan is right, your role does not manage API keys: ask an owner. |
| Claude has the skills but no tools | The upload contains the skills only. Add the [connector](claude.md#claude-web-and-desktop) and enable it in the chat. |
| Claude Code asks you to sign in | Enter `/mcp`, choose `plugin:konfiwear:konfiwear` and sign in. Version 1.0 used a key; [see what changed](claude.md#updating-from-version-10). |
| "This request is no longer valid" | The page was open for more than 15 minutes or in another browser. Connect again from your assistant. |
| "Your role does not allow this" | Ask an owner of the workspace to change your role. |
| "This connection was not given access to this" | It was connected as **Read only**, or before the tool existed. Disconnect it and connect again with **Read and change**. |
| "An assistant connected by signing in cannot delete this" | Signing in allows deleting unused products only. Delete it in the dashboard, or use [an API key that can delete](../INSTALL.md#connect-with-an-api-key). |
| An assistant cannot save or delete products, or does not see print zones, fabrics and brand logos | It was connected before this was possible. Connect it again with **Read and change**, then disconnect the earlier connection if it is still listed. |
| An assistant cannot see or change the shop settings | They are off unless you choose them. Connect again and tick **Shop settings**, or choose the access under **Shop settings** when you create a key. Only owners and developers can give it. |
| A new product is not in the shop | New products are hidden. Ask the assistant to show it. |
| A new print zone cannot be added | Place it on a product in the Product Studio. The assistant can then copy it to similar products. |
| A print zone cannot be shown or copied | The plan limits how many can be enabled. Hide the ones you do not need, also those on no product. |
| A new fabric or brand logo is not in the shop | New ones are hidden. Ask the assistant to show it. |
| A brand logo has no place | Make one under **Brand logos** in the dashboard, by clicking on the 3D product. |
| A new photo or 3D model is not in the shop | Check that the product is visible, then reload the page. |
| The print template of a product failed | Start it again in the dashboard, at the product under **UV template**. |
| A shop feature is refused | The plan does not have it. Nothing was saved, so send the other settings without it. |
| A size cannot be removed | Sizes are only added here. Remove one in the dashboard. |
| "This API key needs the scope…" | Ask an owner for a new key with that area. |
| ChatGPT does not show a new tool | An admin refreshes the tool list in the workspace settings of ChatGPT. |
| Two sets of tools, or the wrong workspace | Stop before saving. Keep one connection and check the workspace name again. |
| HTTP 401 | With a key: check that it is not expired, paused or revoked, and that the header is `x-api-key`. After signing in: connect again. |
| HTTP 403 | Check the plan. A key of the Illustrator plugin does not work here, and neither does a request from a page of another website. |
| HTTP 405, 406 or 415 | The address does not open in a browser. Use an MCP client. |
| HTTP 413 or 429 | Keep a request under 512 KB. When over a limit, wait for the `Retry-After` seconds. |
| An upload link does not work | It works for 30 minutes, for 20 files of one [kind](tools.md#uploads). Ask for a new one. |
| "Customers cannot recolor" a design | Its parts lack the keys of the color zones. Compare the ids in the file with `list_design_zones`. |
| A new design stays hidden | It has no artwork yet. Save its SVG file, then show it. |
| A palette is missing colors | Save the missing colors first, then send the full list. New palettes need a plan with custom colors. |
| A font cannot be added | Search Google Fonts again and use the exact family. Upload your own font files in the dashboard. |
| "Another change to this workspace is still running" | Wait a moment, then try again. |
| Some products or print zones failed and others were saved | Each one is saved for itself. Fix what `problems` names and send those again. |
| A save failed or timed out | List the items first. Repeat only what is missing. |

For support, send the tool name, the time, the plugin version and the error. Remove keys and private details first.
