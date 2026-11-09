# Snippets — 2026-11-04. Not created: snippets cannot be set over REST. Add them in the client (ContentCreator: Template Development, Section templates, template, Snippets; SiteArchitect: Snippet tab).

Snippet tab per template (label | extract | thumbnail). Empty = leave the field empty.
| Template | Label | Extract | Thumbnail |
|---|---|---|---|
| home (page) | pt_title | if(!pt_description.isEmpty, truncate(pt_description, 65), "") | – |
| header (global) | "Header" | pt_nav.snippets.map(x->x.header).toString(" · ") | if(!pt_logo.isEmpty, pt_logo) |
| footer (global) | "Footer" | if(!pt_note.isEmpty, pt_note, pt_mail) | if(!pt_logo.isEmpty, pt_logo) |
| button (link) | if(!lt_text.isEmpty, lt_text, "Beschriftung eintragen") | lt_target | – |
| nav_item | st_label | st_target | – |
| hero | if(!st_headline.isEmpty, st_headline + " " + st_script, "Hero") | if(!st_lead.isEmpty, truncate(st_lead, 65), "") | if(!st_image.isEmpty, st_image) |
| experience_card | st_title | if(!st_teaser.isEmpty, st_teaser, "") + if(!st_price.isEmpty, " · " + st_price, "") | – |
| experience_grid | if(!st_headline.isEmpty, st_headline, "Erlebnisse") | st_cards.snippets.map(x->x.header).toString(", ") | – |
| quote | if(!st_highlight.isEmpty, st_highlight, truncate(st_before, 40)) | st_cite | – |
| goal_card | st_title | st_num + " · " + st_eyebrow | if(!st_icon.isEmpty, st_icon) |
| goals | "Ziele" | st_cards.snippets.map(x->x.header).toString(" / ") | – |
| business | st_headline | if(!st_text.isEmpty, truncate(st_text, 65), "") | if(!st_image.isEmpty, st_image) |

Starting points an editor would want (form defaults, also set by hand in the client, "Edit form defaults" on the Form tab):
- hero: badge "Neu in Köln", headline "Erlebe Köln.", accent "Ganz neu.", button "Erlebnis finden" → #erlebnisse (arrow); images left empty.
- experience_card, one per line with the line preset: rides / river / nights / kolsch / quest / business, highlight hook (price for kolsch and quest), status "Heute frei" grün.
- button: style standard; header button compact "Buchen" → #erlebnisse.
Expression syntax after firstspirit-templating-reference, templates/snippets.md; the catalog shapes are [observed] from exports, not run live here.
