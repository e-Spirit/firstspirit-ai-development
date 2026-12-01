# The solution of Guide A

What one run of Guide A produced on 2026-11-04, built over REST by an assistant with the default answer to every question, in a
project imported from `../project-export/`. It is here for two things: the comparison at the end of Guide A (step 11, task 4),
and a starting point for Guide B or C when you have no page of your own. It is not the only right answer; your decision files may
differ from these and still be right.

**Keep it closed until step 11.** Rule 7 of the repository's `AGENTS.md` makes the assistant do the same: it opens this folder
only when you ask for the comparison in words. The guide teaches by building, and a copied solution teaches nothing.

| Folder | What |
|---|---|
| `decisions/` | One file per template with the field table and the answers given (`home`, `header`, `footer`, `button`, `nav_item`, `hero`, `card`, `grid`, `quote`, `goals`, `business`), `scope.md` (the step 5 scope), `forms.md` (the grouping of step 10) and `snippets.md` (the snippets REST cannot create, to add in the client) |
| `templates/<name>/` | What was sent for each of the thirteen templates and read back: `gom.xml` (the form), `html.txt` (the channel source), `rules.xml`; `stylesheets/` holds the three stylesheets after step 4 rewrote their asset paths to media references |

Built with toolkit 0.8.0 and REST module 0.0.25-beta against FirstSpirit 2026.11; the role prompt of today's Guide A expects
toolkit 0.9.0 or newer, so a run of yours sends the same requests through the shipped client. Nothing was released, the snippets and the
form defaults were left for the client, and the preview check found one thing to fix, which is fixed here: three channel sources
had used `cond ? a : b`, which FirstSpirit does not have; `if(cond, a, b)` is what works (the stuck page lists it). Not checked in
the client: the link template rendered through `$CMS_VALUE(st_button)$`, the `.value` and `.isEmpty` idioms on combobox
fields, the edit markers passed into catalog cards through a loop variable, and the ONLOCK preset rules.

To start Guide B or C from it: import `../project-export/`, then let the build terminal create the templates from these
decision files ("build every template in solution/decisions/ as decided there, read each back") and fill the page from the
design system's content. The two-minute replay of a finished page from its decision files is the point of Guide A.
