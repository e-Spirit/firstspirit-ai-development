# header (global content page template) + nav_item — 2026-11-04, defaults taken

Global content page `header`, fragment header.html. Rendered completely by its own template; home places it with `#global.gca("header")`.

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| pt_logo | FS_REFERENCE (FILE) | yes (RELEASE) | logo `rheinrausch-horizontal-light` by file name |
| pt_nav | FS_CATALOG of nav_item | no | nav[] |
| pt_button | CMS_INPUT_LINK (button) | no | cta (label Buchen, target #erlebnisse, style compact) |

nav_item (section template, only as a card of pt_nav; never in a content area):
| st_label | CMS_INPUT_TEXT | yes (RELEASE) | nav[].label |
| st_target | CMS_INPUT_TEXT | yes (RELEASE) | nav[].target |

Fixed: the logo link goes to `#`, the alt text is "RheinRausch". The header button is the compact one (default taken).
