# Konfiwear MCP tool reference

One connection is for one workspace, so no tool takes an account ID. Start with `get_workspace_setup`.

The scope says what an API key needs. A `write` scope includes `read` for the same area. No `write` scope includes `delete`. With **Read and change**, an assistant that signed in can use every tool your role allows, with two exceptions. It gets the shop settings only if you also tick **Shop settings**, and of the tools that delete, it can use only `delete_products`.

| Tool | Scope | What it does |
| --- | --- | --- |
| `get_workspace_setup` | Any of `read:colors`, `read:categories`, `read:fonts`, `read:patterns`, `read:designs`, `read:products`, `read:graphics`, `read:fabrics`, `read:storefront` | The workspace name, the shop link, the number of items per area, the empty areas in `missing`, and `nextSteps`: what to do next, why, and with which tool or dashboard page. |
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
| `list_products` | `read:products` | Products with categories, prices, sizes, visibility and what each one still needs in `missing`, 100 at a time. `search` finds a part of the name or code; `missing` lists only the products that need it. |
| `save_products` | `write:products` | Creates or updates 1–50 products. |
| `delete_products` | `delete:products` | Deletes 1–100 products that nothing uses. |
| `list_print_zones` | `read:graphics` | Print zones, the places for a logo or a text, with type, size, price, limits, visibility and where they show, 100 at a time. |
| `save_print_zones` | `write:graphics` | Changes 1–50 print zones. |
| `copy_print_zones` | Both `write:graphics` and `write:products` | Copies the print zones of one product to 1–20 others. |
| `list_fabrics` | `read:fabrics` | Fabrics with composition, weight, price, visibility and products, 100 at a time. |
| `save_fabrics` | `write:fabrics` | Creates or updates 1–50 fabrics. |
| `list_brand_logos` | `read:graphics` | The workspace's own logos, which are on a product from the start, with versions, place, products and visibility, and the places a logo can have. |
| `save_brand_logos` | `write:graphics` | Creates or updates 1–20 brand logos. |
| `create_artwork_upload` | Any of `write:patterns`, `write:designs`, `write:products`, `write:fabrics`, `write:graphics` | A link where the user uploads up to 20 files of one kind. It works for 30 minutes. |
| `list_artwork_uploads` | Any of `write:patterns`, `write:designs`, `write:products`, `write:fabrics`, `write:graphics` | The files uploaded through that link that are not saved yet. |
| `list_patterns` | `read:patterns` | Patterns with their image, visibility and products. |
| `save_patterns` | `write:patterns` | Creates or updates 1–20 patterns. |
| `delete_patterns` | `delete:patterns` | Deletes 1–100 patterns that nothing uses. |
| `list_design_zones` | Any of `read:designs`, `read:colors` | The color zones: the parts of a design that customers can recolor, with the colors each one allows. |
| `save_color_zones` | `write:colors` | Creates or updates 1–50 color zones. |
| `list_designs` | `read:designs` | Designs with tag, price, visibility and products, 100 at a time. |
| `save_designs` | `write:designs` | Creates or updates 1–20 designs. |
| `delete_designs` | `delete:designs` | Deletes 1–100 designs that nothing uses. |
| `get_storefront_settings` | `read:storefront` | Currency, VAT, language, units, page title, colors, layout and features of the shop, and the features that the plan does not have. |
| `update_storefront_settings` | `write:storefront` | Changes shop settings. The answer lists each change with its old value. |

New print zones and new places for brand logos are made in the dashboard. In the settings of an API key, print zones and brand logos belong to the area **Graphics and print zones**, and the shop settings to **Shop settings**. No ready-made key has the shop settings: choose them when you create a key.

## Saving

A field that is left out keeps its value. Sending the same call again changes nothing, except for a new pattern, design or fabric: the repeat is refused, because the name now exists. Letter case does not matter when items are matched, except for the key of a color zone.

| Item | How it is matched | Needed for a new one | Other fields |
| --- | --- | --- | --- |
| Color | `id`, otherwise `hex` | `name`, `hex` (#RGB or #RRGGBB) | `pantone`, `cmyk` (null clears), `enabled` |
| Palette | `id`, otherwise `name` | `name`, `colors` (1–200 hexes that already exist) | `description` (null clears), `enabled` |
| Category, by path | `path` of 1–5 names | `path`. Missing parents are created | `code` (1–10 letters or digits, null clears), `enabled` |
| Category, one | `id` | Not possible | `name`, `parentId` (null moves to the top), `code`, `enabled` |
| Font | `family` | `family`, exactly as `search_google_fonts` returns it | `name`, `previewText` (null clears), `enabled` |
| Product | `code`, which only the dashboard can change | `code` (letters, numbers, hyphens, underscores), `name` | `description` (null clears), `categories`, `priceTiers`, `sizes`, `photoUploadId`, `modelUploadId`, `enabled` |
| Print zone | `id` | Not possible | `name`, `price`, `printMethod`, `enabled`, `productIds`, `categoryIds`, `designIds`, `limits`, `version` |
| Fabric | `id` | `name` | `composition`, `weightGsm`, `construction`, `finish`, `supplierRef`, `careInstructions` (null clears each), `certifications`, `price`, `imageUploadId`, `enabled`, `productRule`, `productIds` |
| Brand logo | `slot` (1–20) | `name`, `positionId` and `lightUploadId` or `customUploadId` | `darkUploadId`, `scale`, `opacity`, `productIds`, `categoryIds`, `colorIds`, `enabled` |
| Color zone | `key` | `key`, `label` | `aliases`, `defaultColor`, `allowedColors`, `is3d`, `garmentPart` (null clears), `solidOnly` |
| Pattern | `id` | `name` and artwork | `enabled`, `productRule`, `productIds` |
| Design | `id` | `name`. Without artwork it stays hidden | `description`, `tag` (null clears), `price`, `enabled`, `productRule`, `productIds` |

To change a pattern, design, print zone or fabric, send its `id`.

**New items are visible at once** unless you send `enabled: false`. Products, fabrics and brand logos are the exception: a new one is hidden until you send `enabled: true`. A new pattern, design or fabric is offered on every product, and a new design or fabric has price 0, unless you say otherwise.

### Changes worth previewing

- **Print colors.** CMYK is what gets printed. Use only values the user supplied. To change the hex of a color with a CMYK recipe, send the recipe too: the same one, a new one, or null to remove it.
- **Prices.** `priceTiers` replaces the whole price list: up to 10 steps with `min`, `max` (null for no upper limit) and `pricePerUnit`, the net price of one piece. An empty list removes the prices. Before changing the prices of a visible product, show the old and the new ones and wait for a yes. The answer holds the old ones in `previousPriceTiers`. A new price also goes to linked WooCommerce products and to Shopify products that Konfiwear created; Shopify gets the price of the first step only.
- **Prices of print zones and fabrics.** Both are added to the price of each piece: that of a print zone for every zone the customer uses, that of a fabric once. Show the old and the new price first when customers see it.
- **Shop settings.** Customers see every change at once, and VAT and currency change what they pay. Show the old and the new values first and wait for a yes. A new currency does not convert prices: 40 USD becomes 40 EUR. A feature that the plan does not have is refused, and then nothing is saved.
- **Photos and 3D models.** An upload replaces the stored file, and customers see it at once on a visible product. A new 3D model does not move the print zones, so check them in the Product Studio.
- **Brand logos.** Empty `productIds` and `categoryIds` mean every product. A change to a visible logo is live at once and is printed on orders.
- **Places of a print zone.** `productIds`, `categoryIds` and `designIds` each replace the whole list, and taking a zone off a product deletes its size corrections there. Send the `version` from the list, so that a change made in between is not overwritten. Products and categories also need `write:products`, designs `write:designs`, and `categoryIds` also `read:categories`.
- **Copying print zones.** Send a new random UUID as `requestId`, and the same one when you repeat a call. A product that already has print zones is skipped unless you send `addToExisting: true`.
- **Categories of a product.** `categories` replaces the whole list. Name each one by its path or `id`.
- **Allowed colors of a zone.** `allowedColors` replaces the whole list, and an empty list allows every color.
- **Palette order.** `colors` replaces the whole list. Leave it out to change only the name or description.
- **Category visibility.** Hiding or showing a category does the same to everything below it, also to what was hidden before.
- **Products of a pattern, design or fabric.** `productRule` is `all`, `include` (only `productIds`) or `exclude` (all but `productIds`). `productIds` replaces the whole list, up to 200 products. `all` clears the stored list. Switching between `include` and `exclude` without `productIds` keeps the list, which then means the opposite.
- **Hiding a pattern or design.** It is then also missing when someone opens an old quote or saved design that uses it.
- **Hiding a print zone or taking it off a product.** When someone opens an old quote or saved design with a logo or text in that zone, it is no longer on the garment, and a logo there can keep them from saving or sending the design. Submitted quotes keep their picture and price. Without the size corrections of the product, new print files for earlier quotes can have the logo at another size or place.
- **Hiding a fabric or taking it off a product.** Quotes keep it, but a customer who opens such a quote or a saved design in the shop again gets another fabric.
- **Large changes.** Show the list before saving more than 20 items. Send all new color zones in one call, because each call with a new zone makes the pictures of all designs again.

`sizes` of a product are only added. A size that is left out stays, and sizes are removed in the dashboard. Color zones that are left out stay too.

`save_products`, `save_print_zones` and `save_brand_logos` check the whole call first, then save each item for itself: look at the `status` of each one and at `problems`.

Read the `warnings` in an answer and pass them on. The change is saved, but something about it may surprise the user.

## Uploads

An assistant cannot pass on a file from the chat. It calls `create_artwork_upload` with a `kind`, gives you the link, and calls `list_artwork_uploads` with the `batchId` when you are done. Each file then goes to the tool that saves it.

| For | `kind` | Files | Up to | Saved with |
| --- | --- | --- | --- | --- |
| Patterns and designs | `artwork`, also when left out | SVG | 4 MB | `save_patterns`, `save_designs` |
| Photo of a product | `product_photo` | PNG, JPG, WebP | 10 MB | `save_products` |
| 3D model of a product | `model_3d` | GLB | 100 MB | `save_products`, at most 10 models per call |
| Picture of a fabric | `fabric_image` | PNG, JPG, WebP | 10 MB | `save_fabrics` |
| Brand logo | `logo` | SVG, PNG, JPG, WebP | 4 MB for SVG, otherwise 10 MB | `save_brand_logos` |

Anyone with the link can add files for 30 minutes, so give it to the user only. A file is removed once it is saved, or after a day.

After a new 3D model, the server makes the flat print template. `printTemplate` in `list_products` is `none`, `preparing`, `ready` or `failed`.

## Artwork

Patterns and designs take SVG files of up to 4 MB. Send one of three:

| Field | Use it for |
| --- | --- |
| `uploadId` | Real files, through an [upload link](#uploads) |
| `svgUrl` | A file on a public `https` address |
| `svg` | The text of a small file, up to 400,000 characters |

In a **design**, give each part that customers can recolor the key of a color zone as its `id`. In a **pattern**, use a `viewBox` and write each fill as a hex color. White counts as background.

## Deleting

An assistant that signed in with **Read and change** can delete products that nothing uses, if your role may edit products. Everything else needs an API key with **Change and delete** for that area.

- A deletion cannot be undone. Show the user the exact names and wait for their yes.
- What is in use is skipped, with the reason. Offer to hide it instead. Palettes are the exception: they are deleted even when customers can see them.
- These scopes are for the tools here. In the Konfiwear REST API, `write:products`, `write:patterns`, `write:designs` and `write:graphics` already allow deleting (`write:graphics` only graphics of the library, not print zones), so keep every key safe.
- A product, pattern or design counts as used when a quote, saved design or cart has it. The default product and default designs are never deleted.
- A deleted product leaves the shop and the dashboard, and a Shopify listing that Konfiwear created is removed too. Links to WooCommerce and Wix end, but the products there stay. Its code can be used again.
- Colors, print zones, fabrics and brand logos cannot be deleted with these tools, only hidden. Color zones and sizes are removed in the dashboard.
- Text in artwork counts as using a font. If a file cannot be read, unused fonts are skipped too.
- A hidden font is also left out of print files made from then on.

## For your own client

Send `POST` requests to `https://konfiwear.com/api/mcp` over MCP Streamable HTTP, with the key in `x-api-key`. Send one JSON-RPC message per request, up to 512 KB, with `Content-Type: application/json` and `Accept: application/json, text/event-stream`.

Check `isError` also when the status is 200. If a call is wrong, nothing is saved. A `save_products`, `save_print_zones`, `copy_print_zones` or `save_brand_logos` call can save some items and report others as failed. After a failure on our side, part of it may be saved, so list the items before you try again.

[Sample arguments](../examples/harbor.json) · [Troubleshooting](troubleshooting.md)
