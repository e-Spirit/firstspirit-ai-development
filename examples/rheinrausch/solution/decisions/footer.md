# footer (global content page template) — 2026-11-04, defaults taken

Global content page `footer`, fragments footer.html and detail-dialog.html: the footer bar and the booking dialog (same on every page).

| Field | Editor | Mandatory | Source |
|---|---|---|---|
| pt_logo | FS_REFERENCE (FILE) | yes (RELEASE) | logo `rheinrausch-horizontal-dark` by file name |
| pt_note | CMS_INPUT_TEXT | no | footer.note |
| pt_mail | CMS_INPUT_TEXT | no | footer.mail (rendered as mailto link) |
| pt_dialog_placeholder | CMS_INPUT_TEXT | no | booking.namePlaceholder |
| pt_dialog_button | CMS_INPUT_TEXT | no | booking.button |
| pt_dialog_done | CMS_INPUT_TEXT | no | booking.done |
| pt_dialog_fallback | CMS_INPUT_TEXT | no | booking.nameFallback |

Fixed: the dialog markup and ids the page script expects; the close, clock, euro and check icons (FILE media by file name). Empty texts fall back to the package texts in the output.
