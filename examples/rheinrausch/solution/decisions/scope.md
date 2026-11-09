# Scope for day 1 — decided 2026-11-04, default answers taken

Build order (dependencies first):
1. button — link template; renders `<a class="rr-btn [rr-btn--sm]">text [arrow]</a>` (fragments hero, header, business)
2. nav_item — section template, only as a card of the header navigation; renders one `<li><a>` (header.html)
3. header — global content page template; renders the whole `<header>`: logo, navigation (catalog of nav_item), button
4. footer — global content page template; renders the `<footer>` and the booking dialog (its four texts)
5. home — page template (decisions/home.md): shell, places `#global.gca("header")`, content area `body`, `#global.gca("footer")`
6. hero — section template (decisions/hero.md)
7. experience_card — section template, only as a card of the grid (decisions/card.md)
8. experience_grid — section template with a catalog of experience_card (decisions/grid.md)
Step 9 adds quote, goal_card + goals and business; step 10 forms and snippets.

Same on every page: navigation, header logo and button, footer note and mail, the dialog texts (placeholder, button, done, name fallback).
Where they live: **a** global content pages `header` and `footer`, each rendered by its own page template; the page template only places them.

Languages: the project has DE (master) and EN. Every field is language-neutral (useLanguages="no"); the content is German only.

Questions and answers (default = recommendation):
1. Same-on-every-page values? **a** two global content pages (header, footer); the dialog texts go with the footer because the dialog is rendered after it.
2. Cut or add? **a** nothing: the filter chips and the empty text stay fixed in the grid template (the page script's tags are fixed too).
