# A first workspace for Harbor FC

Use an empty test workspace. The sample names and values are fictional. [harbor.json](harbor.json) contains individual tool calls in sequence for review. Do not send the array as a JSON-RPC batch. Run the first eight read calls before deciding whether to save. Confirm that Bebas Neue is available.

## Preview the brief

> Check my Konfiwear workspace and preview this setup. Make no changes. Use Harbor Navy #102B46, Surf #17B6AE and Chalk #F7F5EF. Order the Home palette Navy, Surf, Chalk and the Away palette Chalk, Navy. Under Football add Home shirts (FBHOME) and Away shirts (FBAWAY). Add two hidden products in sizes S, M, L and XL: Harbor home shirt (harbor-home-shirt) and Harbor away shirt (harbor-away-shirt), each in its category, at 45 per piece and 39 from 10 pieces. Find Bebas Neue and use HARBOR 24 as the preview. Draw a small tile of vertical navy and white stripes as the hidden pattern Harbor Stripes. Flag any existing labels or palette members that would change.

## Apply and verify

> Apply the reviewed plan in this test workspace. Save colors before palettes and categories before products. Stop if anything conflicts. Read the results back and check the palette order.

| Area | Expected in an initially empty workspace |
| --- | --- |
| Colors | 3, with no supplied print recipes |
| Palettes | 2, with three swatches in Home and two in Away |
| Categories | 3, including the Football parent |
| Products | 2, hidden, with two price steps and four sizes each |
| Fonts | 1, Bebas Neue with the preview HARBOR 24 |
| Patterns | 1, Harbor Stripes, hidden |

Repeat the preview. It should propose no additional changes. In the file, only `save_patterns` is not safe to send again as it is: a pattern is matched by its ID, so a second one with the same name is refused. If a step failed, check what was saved before retrying.

## Other prompts

- “Which of my colors have a print recipe? Leave missing recipes blank.”
- “Preview appending Surf to Away without dropping existing swatches.”
- “What would become visible if I showed Football? List affected descendants first.”
- “Rename Football → Home shirts to Match shirts using its existing ID. Keep the existing code.”
- “What is still missing before my shop can take a quote?”
- “Which products have no price? Make a list I can fill in.”
- “Raise the price of Harbor home shirt to 47 per piece. Show me the old and the new prices first.”
- “Which print zones does Harbor home shirt have, and what does each one cost?”
- “Copy the print zones of Harbor home shirt to Harbor away shirt.”
- “Here is the list of our mill. Preview it as fabrics and tell me which data is missing.”
- “I have photos and GLB files for both shirts. Give me the upload links, then add each file to the right shirt.”
- “Put our crest on all jerseys. Tell me which files you need for dark and light garments.”
- “Show me the currency, VAT and language of my shop. Change nothing.”
- “Customers may choose only Navy and Chalk for the sleeves.”
- “I have six SVG kit designs. Give me an upload link, then tell me which color zones each file lacks.”
- “Which patterns are hidden, and on which products are the others offered?”
- “Find Google Fonts matching Bebas and show their available styles without adding them.”
