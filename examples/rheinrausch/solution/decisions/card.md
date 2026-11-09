# experience_card (section template) — 2026-11-04, defaults taken

Fragment experience-card.html, one entry of experiences.json. Only as a card of the grid's catalog, never directly in a content area. The page script reads title, text, duration, price, status and status tone from data attributes and the line from the class rr-line--<line>.

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| st_line | CMS_INPUT_COMBOBOX rides/river/nights/kolsch/quest/business, default rides | no | id (fixes colour, icon and filter tags) |
| st_title | CMS_INPUT_TEXT | yes (RELEASE) | title |
| st_teaser | CMS_INPUT_TEXT | no | teaser (text on the card) |
| st_highlight | CMS_INPUT_COMBOBOX hook/price, default hook | no | hero |
| st_hook | CMS_INPUT_TEXT | no | hook (yellow line, only with highlight hook) |
| st_text | CMS_INPUT_TEXTAREA | no | text (in the dialog) |
| st_duration | CMS_INPUT_TEXT | no | duration |
| st_price | CMS_INPUT_TEXT | no | price |
| st_status | CMS_INPUT_TEXT | no | status |
| st_status_tone | CMS_INPUT_COMBOBOX gruen/pink/navy, default gruen | no | statusTone |

No icon, colour, tag or image field (the line fixes colour and icon; image is null in the package). Defaults: an ONLOCK rule presets each option field, and the output falls back to the same value.
Questions and answers (default = recommendation): 1 mandatory? **a** only the title. 2 highlight? **a** one choice hook or price, never both. 3 cards outside the grid? **a** no: the card template is not allowed in the content area.
