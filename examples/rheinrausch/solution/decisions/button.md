# button (link template) — 2026-11-04, defaults taken

Used by: header (compact), hero (with arrow), business (standard). Link templates are always language-neutral.

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| lt_text | CMS_INPUT_TEXT | yes (RELEASE) | button.label |
| lt_target | CMS_INPUT_TEXT | yes (RELEASE) | button.target (anchor like `#erlebnisse` or a URL) |
| lt_style | CMS_INPUT_COMBOBOX standard / compact / arrow | no, default standard | fixed per place: header compact, hero arrow, business standard |

Output: `<a class="rr-btn" [rr-btn--sm] href=target>text [<img class="rr-btn__icon" src=arrow icon>]</a>`; the arrow icon is the FILE medium `arrow` (fixed, not editable).
Choice: one style field instead of two toggles, so a button has exactly one look. Default is set by an ONLOCK rule and `default:` in the output.
