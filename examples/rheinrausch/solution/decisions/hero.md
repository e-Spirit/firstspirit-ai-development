# hero (section template) — 2026-11-04, defaults taken

Fragment hero.html, content key `hero` in site.json. One per page, first in the content area `body`.

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| st_badge | CMS_INPUT_TEXT | no | hero.badge |
| st_headline | CMS_INPUT_TEXT | yes (RELEASE) | hero.headline (the h1) |
| st_script | CMS_INPUT_TEXT | no | hero.script (accent in the h1, class rr-script) |
| st_lead | CMS_INPUT_TEXTAREA | no | hero.lead |
| st_button | CMS_INPUT_LINK (button) | no | hero.button (style arrow) |
| st_image | FS_REFERENCE (PICTURE) | yes (RELEASE) | hero.backgroundImage by file name |
| st_side_image | FS_REFERENCE (PICTURE) | no | hero.sideImage by file name |
| st_sticker | CMS_INPUT_TEXT | no | hero.sticker |

Fixed: the splash sticker (FILE medium `splash`) and the wave divider at the end.
Questions and answers (default = recommendation):
1. Mandatory? **a** headline and background image; everything else optional.
2. Button? **a** the link template button (style "arrow"), not plain text, so every button looks the same.
3. Missing image? **a** background: the section renders without the image variable (the CSS keeps its colour); side image: the whole visual column is left out, sticker included.
