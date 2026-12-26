# A first workspace for Harbor FC

Use an empty test workspace. The sample names and values are fictional. [harbor.json](harbor.json) contains individual tool calls in sequence for review. Do not send the array as a JSON-RPC batch. Run the first six read calls before deciding whether to save. Confirm that Bebas Neue is available.

## Preview the brief

> Check my Konfiwear workspace and preview this setup. Make no changes. Use Harbor Navy #102B46, Surf #17B6AE and Chalk #F7F5EF. Order the Home palette Navy, Surf, Chalk and the Away palette Chalk, Navy. Under Football add Home shirts (FBHOME) and Away shirts (FBAWAY). Find Bebas Neue and use HARBOR 24 as the preview. Flag any existing labels or palette members that would change.

## Apply and verify

> Apply the reviewed plan in this test workspace. Save colors before palettes. Stop if anything conflicts. Read the results back and check the palette order.

| Area | Expected in an initially empty workspace |
| --- | --- |
| Colors | 3, with no supplied print recipes |
| Palettes | 2, with three swatches in Home and two in Away |
| Categories | 3, including the Football parent |
| Fonts | 1, Bebas Neue with the preview HARBOR 24 |

Repeat the preview. It should propose no additional changes. If a step failed, check what was saved before retrying.

## Other prompts

- “Which of my colors have a print recipe? Leave missing recipes blank.”
- “Preview appending Surf to Away without dropping existing swatches.”
- “What would become visible if I showed Football? List affected descendants first.”
- “Rename Football → Home shirts to Match shirts using its existing ID. Keep the existing code.”
- “Find Google Fonts matching Bebas and show their available styles without adding them.”
