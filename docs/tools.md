# Konfiwear MCP tool reference

One connection is for one workspace, so no tool takes an account ID. Start with `get_workspace_setup`.

The scope says what an API key needs. A `write` scope includes `read` for the same area. No `write` scope includes `delete`. With **Read and change**, an assistant that signed in can use every tool your role allows, except those that delete.

| Tool | Scope | What it does |
| --- | --- | --- |
| `get_workspace_setup` | Any of `read:colors`, `read:categories`, `read:fonts`, `read:patterns`, `read:designs` | The workspace name, the total and visible number of items per area, and the empty areas in `missing`. |
| `list_colors` | `read:colors` | Colors with hex, Pantone, CMYK and visibility. `enabled` lists only visible or only hidden ones. |
| `save_colors` | `write:colors` | Creates or updates 1–200 colors. |
| `list_palettes` | `read:colors` | Palettes with their colors in order. |
| `save_palette` | `write:colors` | Creates, updates, hides or shows one palette. |
| `delete_palettes` | `delete:colors` | Deletes 1–100 palettes. Their colors stay. |
| `list_categories` | `read:categories` | Categories with path, code, visibility and how many products and assets they hold. |
| `save_categories` | `write:categories` | Creates or updates 1–100 categories by path. |
| `update_category` | `write:categories` | Renames, moves, hides or shows one category. |
| `delete_categories` | `delete:categories` | Deletes 1–100 empty categories. |
| `list_fonts` | `read:fonts` | Fonts with source, preview text, visibility and how often each is used. |
| `search_google_fonts` | `read:fonts` | Up to 20 Google Fonts families whose name contains a query of 2–100 characters. |
| `save_fonts` | `write:fonts` | Adds Google Fonts or changes 1–50 fonts. |
| `delete_fonts` | `delete:fonts` | Deletes 1–50 fonts that nothing uses. |
| `list_products` | `read:products` | Products with name, code and visibility, 100 at a time. `search` finds a part of the name or code. |
| `create_artwork_upload` | Any of `write:patterns`, `write:designs` | A link where the user uploads up to 20 SVG files. It works for 30 minutes. |
| `list_artwork_uploads` | Any of `write:patterns`, `write:designs` | The files uploaded through that link that are not saved yet. |
| `list_patterns` | `read:patterns` | Patterns with their image, visibility and products. |
| `save_patterns` | `write:patterns` | Creates or updates 1–20 patterns. |
| `delete_patterns` | `delete:patterns` | Deletes 1–100 patterns that nothing uses. |
| `list_design_zones` | `read:designs` | The color zones: the parts of a design that customers can recolor. |
| `list_designs` | `read:designs` | Designs with tag, price, visibility and products, 100 at a time. |
| `save_designs` | `write:designs` | Creates or updates 1–20 designs. |
| `delete_designs` | `delete:designs` | Deletes 1–100 designs that nothing uses. |

Products and color zones can be read here and are changed in the dashboard.

## Saving

A field that is left out keeps its value. Sending the same call again changes nothing, except for a new pattern or design: the repeat is refused, because the name now exists. Letter case does not matter when items are matched.

| Item | How it is matched | Needed for a new one | Other fields |
| --- | --- | --- | --- |
| Color | `id`, otherwise `hex` | `name`, `hex` (#RGB or #RRGGBB) | `pantone`, `cmyk` (null clears), `enabled` |
| Palette | `id`, otherwise `name` | `name`, `colors` (1–200 hexes that already exist) | `description` (null clears), `enabled` |
| Category, by path | `path` of 1–5 names | `path`. Missing parents are created | `code` (1–10 letters or digits, null clears), `enabled` |
| Category, one | `id` | Not possible | `name`, `parentId` (null moves to the top), `code`, `enabled` |
| Font | `family` | `family`, exactly as `search_google_fonts` returns it | `name`, `previewText` (null clears), `enabled` |
| Pattern | `id` | `name` and artwork | `enabled`, `productRule`, `productIds` |
| Design | `id` | `name`. Without artwork it stays hidden | `description`, `tag` (null clears), `price`, `enabled`, `productRule`, `productIds` |

To change a pattern or design, send its `id`.

**New items are visible at once** unless you send `enabled: false`. A new pattern or design is offered on every product, and a new design has price 0, unless you say otherwise.

### Changes worth previewing

- **Print colors.** CMYK is what gets printed. Use only values the user supplied. To change the hex of a color with a CMYK recipe, send the recipe too: the same one, a new one, or null to remove it.
- **Palette order.** `colors` replaces the whole list. Leave it out to change only the name or description.
- **Category visibility.** Hiding or showing a category does the same to everything below it, also to what was hidden before.
- **Products of a pattern or design.** `productRule` is `all`, `include` (only `productIds`) or `exclude` (all but `productIds`). `productIds` replaces the whole list, up to 200 products. `all` clears the stored list. Switching between `include` and `exclude` without `productIds` keeps the list, which then means the opposite.
- **Hiding a pattern or design.** It is then also missing when someone opens an old quote or saved design that uses it.
- **Large changes.** Show the list before saving more than 20 items.

Read the `warnings` in an answer and pass them on. The change is saved, but something about it may surprise the user.

## Artwork

Patterns and designs take SVG files of up to 4 MB. Send one of three:

| Field | Use it for |
| --- | --- |
| `uploadId` | Real files. Call `create_artwork_upload`, give the user the link, then call `list_artwork_uploads` with its `batchId` |
| `svgUrl` | A file on a public `https` address |
| `svg` | The text of a small file, up to 400,000 characters |

Anyone with the upload link can add files for 30 minutes, so give it to the user only. A file is removed once it is saved, or after a day.

In a **design**, give each part that customers can recolor the key of a color zone as its `id`. In a **pattern**, use a `viewBox` and write each fill as a hex color. White counts as background.

## Deleting

Deleting needs an API key with **Change and delete** for that area. An assistant that signed in cannot delete.

- A deletion cannot be undone. Show the user the exact names and wait for their yes.
- What is in use is skipped, with the reason. Offer to hide it instead. Palettes are the exception: they are deleted even when customers can see them.
- These scopes are for the tools here. In the Konfiwear REST API, `write:patterns` and `write:designs` already allow deleting, so keep every key safe.
- Colors cannot be deleted, only hidden. A default design is never deleted.
- Text in artwork counts as using a font. If a file cannot be read, unused fonts are skipped too.
- A hidden font is also left out of print files made from then on.

## For your own client

Send `POST` requests to `https://konfiwear.com/api/mcp` over MCP Streamable HTTP, with the key in `x-api-key`. Send one JSON-RPC message per request, up to 512 KB, with `Content-Type: application/json` and `Accept: application/json, text/event-stream`.

Check `isError` also when the status is 200. If a call is wrong, nothing is saved. After a failure on our side, part of it may be saved, so list the items before you try again.

[Sample arguments](../examples/harbor.json) · [Troubleshooting](troubleshooting.md)
