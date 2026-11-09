# business (section template) — 2026-11-04, decided by the assistant (own recommendation)

Fragment business.html, key `business` in site.json. The dark band with text, button and photo, id #business (the header navigation points at it).

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| st_eyebrow | CMS_INPUT_TEXT | no | business.eyebrow |
| st_headline | CMS_INPUT_TEXT | yes (RELEASE) | business.headline |
| st_text | CMS_INPUT_TEXTAREA | no | business.text |
| st_button | CMS_INPUT_LINK (button) | no | business.button (style standard) |
| st_image | FS_REFERENCE (PICTURE) | no | business.image by file name |

Choices: the id #business is fixed in the template because the navigation relies on it; the two dividers are fixed; without an image the photo column is left out.
