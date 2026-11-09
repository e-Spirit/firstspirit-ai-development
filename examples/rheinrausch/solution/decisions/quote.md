# quote (section template) — 2026-11-04, decided by the assistant (own recommendation)

Fragment quote.html, key `quote` in site.json. The blockquote with a highlighted part and a caption.

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| st_before | CMS_INPUT_TEXTAREA | yes (RELEASE) | quote.before (text up to the highlight, with the opening quote mark) |
| st_highlight | CMS_INPUT_TEXT | no | quote.highlight (rendered in `<mark>`) |
| st_after | CMS_INPUT_TEXT | no | quote.after (text after the highlight, here only the closing quote mark) |
| st_cite | CMS_INPUT_TEXT | no | quote.cite |

Choices: three text parts instead of a rich text with a format template, because the highlight is exactly one span and editors should not need a DOM editor for it. Quote marks stay content (they are in the package texts), not template. The English original is not a field.
