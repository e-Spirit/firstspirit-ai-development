# home (page template)  — decided 2026-11-04, default answers taken

The page shell of every RheinRausch page (fragment: page-shell.html). Header, footer and dialog texts come from the global content pages `header` and `footer` (step 6, 2026-11-04): the template places them with `#global.gca("header")` and `#global.gca("footer")` and holds no markup of theirs. The page script is linked after the footer.

| Field | Editor | Mandatory | Source | Output |
|---|---|---|---|---|
| pt_title | CMS_INPUT_TEXT | yes (rule, RELEASE) | shell `<title>`: "RheinRausch – Erlebe Köln. Ganz neu." | `<title>` |
| pt_description | CMS_INPUT_TEXTAREA | no | none in the package, left empty | `<meta name="description">` |
| body | content area | – | the sections of the page | inside `<main>` |

Questions and answers (default = recommendation):
1. Title required? **a** as a RELEASE rule (page saves, release is blocked until filled).
2. Where is the title shown? **a** only in `<title>`; the visible h1 belongs to the hero section.
3. Name of the content area? **a** `body`, after where it renders (inside `<main>`).
All fields language-neutral (useLanguages="no"); content German only.
