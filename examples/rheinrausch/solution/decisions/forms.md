# Forms: grouping and order — 2026-11-04, defaults taken

Read back over REST (names and editor types stay as they are). Forms with up to five fields stay flat.

| Template | Current order | Proposal |
|---|---|---|
| home | pt_title, pt_description | unchanged (two fields) |
| header | pt_logo, pt_nav, pt_button | unchanged (three fields, in render order) |
| footer | pt_logo, pt_note, pt_mail, pt_dialog_* (4) | two groups: "Fußzeile" (logo, note, mail) and "Buchungsdialog" (the four dialog texts) |
| button | lt_text, lt_target, lt_style | unchanged |
| nav_item | st_label, st_target | unchanged |
| hero | badge, headline, script, lead, button, image, side_image, sticker | two groups: "Text" (badge, headline, script, lead, button) and "Bilder" (image, side_image, sticker: the sticker sits on the side image) |
| experience_card | line, title, teaser, highlight, hook, text, duration, price, status, status_tone | two groups: "Karte" (line, title, teaser, highlight, hook, duration, price) and "Dialog" (text, status, status_tone) |
| experience_grid | eyebrow, headline, cards | unchanged |
| quote | before, highlight, after, cite | unchanged (reading order) |
| goal_card | num, eyebrow, title, text, variant, icon | unchanged (six fields, reading order) |
| goals | cards | unchanged |
| business | eyebrow, headline, text, button, image | unchanged (render order) |

Labels and descriptions were written with the templates (German, with an example value where it helps); none changed here.
Questions and answers (default = recommendation):
1. Groups or tabs? **a** plain groups (boxes with a label), no tabs: no form has more than ten fields.
2. Hero order? **a** text first, button last in the text group, images after.
3. Card split? **a** what shows on the card first, what shows only in the dialog second.
Applied 2026-11-04 over REST: footer, hero, experience_card regrouped; every field read back; page content unchanged.
