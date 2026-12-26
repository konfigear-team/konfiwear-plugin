# Troubleshooting

| Symptom | What to check |
| --- | --- |
| No setup card or HTTP 404 | Check that the workspace has API access and the MCP rollout is enabled. Copy the full server path from Settings → API keys. Installing a plugin cannot deploy the server. |
| No tools after ZIP upload | The upload contains skills only. Add the [Claude connector](claude.md#claude-web-and-desktop) and enable it in the conversation. |
| Duplicate tools or wrong workspace | Stop before saving. Disable duplicate connections, choose the intended key and check the returned workspace name again. |
| HTTP 401 | Check expiry, revocation and the exact header name `x-api-key`. Re-enter the standard key using the protected field. |
| HTTP 403 | Confirm plan access and key type. An Illustrator key cannot authenticate this server. Use the connector instead of calling from another website. |
| Missing area or permission error | Ask the owner for the indicated scope only. Palettes use color permissions. A write permission includes read access for that resource. |
| HTTP 405, 406 or 415 | A browser visit cannot test the endpoint. Use an MCP client with POST, JSON and both JSON and event-stream response formats. |
| HTTP 413 or 429 | Keep requests under 512 KB and within the [tool limits](tools.md). For throttling, wait for the Retry-After interval. |
| A palette is missing colors | List workspace colors, verify the hex values and check that custom palettes are available on the plan. Save missing colors before sending the full ordered palette. |
| A font cannot be added | Search Google Fonts again and copy the exact family. If the catalog is unavailable, retry later. Upload licensed font files in the dashboard. |
| A write timed out or failed | List the affected resources before retrying. Compare the saved state with the intended change. Retry only missing changes. |
| ChatGPT cannot connect | [Coming soon, pending OAuth](chatgpt.md). Keep your key private. |

A tool error may arrive with HTTP 200 and `isError: true`. For support, provide the tool name, time, plugin version and redacted error. Remove API keys and private workspace details.
