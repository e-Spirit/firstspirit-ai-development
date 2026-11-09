# goals (section template) + goal_card — 2026-11-04, decided by the assistant (own recommendation)

Fragment goals.html, key `goals` in site.json: a row of three goal cards. goal_card is only a card of the goals catalog.

goals:
| st_cards | FS_CATALOG, allows only goal_card | no | goals[] |

goal_card:
| Field | Editor | Mandatory | Source |
|---|---|---|---|
| st_num | CMS_INPUT_TEXT | no | n ("01"), rendered as "01 · Inspire" with the eyebrow |
| st_eyebrow | CMS_INPUT_TEXT | no | eyebrow |
| st_title | CMS_INPUT_TEXT | yes (RELEASE) | title |
| st_text | CMS_INPUT_TEXT | no | text |
| st_variant | CMS_INPUT_COMBOBOX pink/cyan/gelb, default pink | no | variant (class rr-goal--<variant>) |
| st_icon | FS_REFERENCE (FILE) | no | icon: FILE medium by file name (sparkle, search, ticket) |

Choices: a catalog, not three fixed slots, so a fourth goal costs nothing; the variant is a choice like the card line; the icon is a reference, not a choice, because the icons are media the editor can swap. No heading on the section (the fragment has none).
