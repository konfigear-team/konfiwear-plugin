# Konfiwear MCP tool reference

One standard workspace key selects one workspace. Never supply an account ID. A write scope includes the corresponding read scope. Start every workflow with `get_workspace_setup`.

| Tool | Required scope | Arguments and result |
| --- | --- | --- |
| `get_workspace_setup` | Any resource read scope below | `{}` returns workspace name, accessible counts and the names of empty areas in `missing`. |
| `list_colors` | `read:colors` | Optional `enabled` boolean filters visible or hidden colors. Returns colors and total. |
| `save_colors` | `write:colors` | `colors` array of 1–200 rows. Returns counts and saved colors. |
| `list_palettes` | `read:colors` | `{}` returns palettes and each palette's ordered swatches. |
| `save_palette` | `write:colors` | One palette object. Returns status and the saved palette. |
| `list_categories` | `read:categories` | `{}` returns product and asset categories, parents first, with paths and IDs. |
| `save_categories` | `write:categories` | `categories` array of 1–100 rows. Returns counts and target categories. |
| `update_category` | `write:categories` | One category ID and changes. Returns status and the resulting category. |
| `list_fonts` | `read:fonts` | `{}` returns workspace font families, names, sources, previews and visibility. |
| `search_google_fonts` | `read:fonts` | `query` of 2–100 characters. Up to 20 matches with family, category and styles. |
| `save_fonts` | `write:fonts` | `fonts` array of 1–50 rows. Returns counts and saved fonts. |

## Write arguments

Omitted fields keep their values. The IDs below are UUIDs returned by list tools. Use case-insensitive matching for natural keys. Never guess which duplicate the user meant.

| Resource | Match and create | Optional changes |
| --- | --- | --- |
| Color | Match by `id`, otherwise `hex`. New rows need `name` and `hex` (#RGB or #RRGGBB). | `name`, `hex`, `enabled`, `pantone`, `cmyk`. Null clears Pantone or CMYK. |
| Palette | Match by `id`, otherwise `name`. New palettes need a name and `colors` of 1–200 existing hexes. | `description` (up to 500 characters, null clears), `colors`, or `name` with an ID to rename. |
| Category batch | A `path` array of 1–5 names. Missing ancestors are created. | `code` (1–10 letters or digits, stored uppercase, null clears), `enabled`. |
| Single category | Required `id`. | `name`, `parentId` (null moves to root), `code`, `enabled`. |
| Font | Required `family`. Use the exact Google Fonts result for a new family. | `name`, `previewText` (up to 500 characters, null clears), `enabled`. |

### Changes worth previewing

- **Print colors.** Use only supplied CMYK and Pantone values. If a color has a print recipe, changing its hex requires an explicit recipe decision. Resend the saved recipe to retain it, send the supplied replacement, or use null to clear it.
- **Palette order.** Sending `colors` replaces the full list. Omit the field for a metadata-only change. Creation requires custom color support on the workspace plan.
- **Category visibility.** Showing a parent can reveal previously hidden descendants. A deeper row in the same batch can override a parent. A move changes the path. A rename retains the category slug.
- **Large changes.** Show the list before saving more than 20 items. Submit one write at a time. Check the returned counts (`created`, `updated`, `unchanged`) or single-item status.

## Transport and recovery

Use Streamable HTTP at `POST /api/mcp` with a standard key in `x-api-key`. The server also accepts a bearer key. Send one JSON-RPC message per request, up to 512 KB. Use `Content-Type: application/json` and `Accept: application/json, text/event-stream`. Requests count against the key's API limits.

Inspect `isError` even on HTTP 200. Validation errors reject the call before writes. An interrupted operation can leave partial changes. Re-read state before retrying. See the [sample arguments](../examples/harbor.json) and [error guide](troubleshooting.md).
