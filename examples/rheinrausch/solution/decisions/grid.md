# experience_grid (section template) — 2026-11-04, defaults taken

Fragment filters-and-grid.html: the filter block (#finden) and the card grid (#erlebnisse). Content keys find.eyebrow and find.headline in site.json; the cards from experiences.json.

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| st_eyebrow | CMS_INPUT_TEXT | no | find.eyebrow |
| st_headline | CMS_INPUT_TEXT | yes (RELEASE) | find.headline |
| st_cards | FS_CATALOG, allows only experience_card | no | experiences[] |

Fixed in the template: the five filter chips (Alle, Draußen, Abends, Gruppen, Team: the page script's tags) and the empty text. One grid per page.
