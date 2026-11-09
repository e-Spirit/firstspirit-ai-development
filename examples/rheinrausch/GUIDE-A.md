# Guide A: the RheinRausch page, built with your assistant

Twelve steps, about two hours of planned time and three to four the first time, in as many sessions as you like. You build the RheinRausch one-pager in your own FirstSpirit
project with an AI assistant and the FirstSpirit AI Toolkit, and learn the loop that makes this work: decide, build, read back,
look, keep. Steps 9, 10 and 12 are optional. Steps 1 to 3 are setup: do them in a session of their own, before you build. The guide comes
from a workshop; the pace is now yours, and each step says how long it took there.

Three lanes, marked on every task. **Build**: the assistant with your connection; it creates everything over REST. **Design**:
a second assistant in the same folder, from step 4 on; it only reads and decides and writes the files in `decisions/`. **By
hand**: the FirstSpirit client or your browser. The two assistants never talk; the decision files keep them in step. Do not wait
for a build to finish before you start the design task next to it: the order of the tasks inside a step does not matter when
they are in different lanes. Commands are for bash or zsh; on Windows use Git Bash or
WSL.

Prompts are pasted as they are. "My session name" is the name you give the assistant in step 1. When something fails, open
`WHEN-STUCK.md`: the symptoms, the causes and the three prompts that fix most of it. Do not start a step again because one
prompt failed, and do not let the assistant try random things.

Prefer a page? `GUIDE-A.html` next to this file is the same text with one drop-down per step and a Copy button on every prompt.

---

## 1. The repository and the assistant

**Time.** About 10 minutes with the toolkit installed. Installing it is in `START-HERE.md`; count 20 more the first time.

**Goal.** The repository is on your machine, your assistant has the FirstSpirit skills and has read the rules.

1. **By hand.** Clone the repository into your home folder and switch on the checks that run before every commit (once per
   clone; the README's quick start has the same). No Git? On the GitHub page choose Code, Download ZIP, unpack it into your
   home folder as `firstspirit-ai-development`, and skip the hook line.
   ```bash
   git clone https://github.com/e-Spirit/firstspirit-ai-development.git ~/firstspirit-ai-development
   ```
   ```bash
   cd ~/firstspirit-ai-development && ./scripts/install-hooks.sh
   ```
   *See:* a folder `firstspirit-ai-development` with `AGENTS.md`, `scripts/` and `examples/` in it; the hook reported as installed.
2. **By hand.** Go to the example folder and start your assistant there, not in the repository root. Set the feedback variable
   first if you want the toolkit's session note (step 12).
   ```bash
   cd ~/firstspirit-ai-development/examples/rheinrausch && export FIRSTSPIRIT_FEEDBACK=1
   ```
3. **Build.** Paste prompt 1.
   > Which FirstSpirit skills do you have? Then run scripts/check-skills.py from the repository root and show me its output.
   > Then read AGENTS.md in the repository root and in this folder, and tell me in three lines what they ask of you. Then ask
   > me what name to call me in this session, and use that name wherever a later prompt says "my session name".

   *See:* FirstSpirit skills listed and reported as found; three lines on the rules (development project only, create over
   REST, read back after every write, no names or secrets in the run log, decisions as specification); the question for your
   name. Give a short one, it goes on a page.

**Done when** the assistant answers all parts of prompt 1 and knows your name.

---

## 2. Your project and the connection file

**Time.** About 10 minutes with a project you may write to. The import of the starting project and the rights add 30 to
45.

**Goal.** You have a development project you may write to, and a connection file for it that passes the check with no value
printed.

1. **By hand.** A project on a FirstSpirit server you may write to: never production, never customer data. The quickest is the
   starting project in `project-export/`; its README says how to import it and what comes right after: the group that builds,
   the project apps your route needs, then the rights with `scripts/project-rights.py`. Write down the project id (in the
   ContentCreator URL once the project is open, and in the ServerManager).
2. **By hand.** Create the connection file in the repository root, readable only by you, and fill in the four values: the
   REST address (ends in `/rest/v1`), your user name and password, the project id. Keep the single quotes, no comment after a
   value. `FS_STAGE='development'` stays as it is.
   ```bash
   cp ~/firstspirit-ai-development/connection.env.example ~/firstspirit-ai-development/connection.env && chmod 600 ~/firstspirit-ai-development/connection.env
   ```
3. **By hand.** Run the check. It prints PASS or FAIL per line and sends one read request, never a value.
   ```bash
   python3 ~/firstspirit-ai-development/scripts/check-connection.py
   ```
   *See:* PASS on every line, ending with the GET answered 200 and the name of your project.
4. **Build.** If a line fails, or you want the assistant to read the result with you, paste prompt 2.
   > Run scripts/check-connection.py in the repository (python3 scripts/check-connection.py) and show me its output unchanged.
   > Do not open or print the file, and never print any value or the password. Then tell me in plain words what each FAIL line
   > means and what I have to change, one fix per line. If everything passes, say which project name it shows and ask me to
   > confirm that it is my own project. Change nothing.

*While it runs:* open `design-system/content/experiences.json` and read the six experiences. You build them as cards in
step 8.

**Done when** the check passes on every line with your project's name at the end, and the file is `connection.env` in the
repository root, never committed.

---

## 3. Connect, test, debug

**Time.** About 15 minutes. At the workshop steps 1 to 3 together took an hour against the 30 planned, every time for a
setup fault that `WHEN-STUCK.md` lists; do them in a session of their own.

**Goal.** The assistant reads your project and writes your session name on the Hello World page. If something fails, you find
the cause with a prompt, not by guessing.

1. **Build.** Paste the role prompt once. It tells this terminal its job and its rules, so the later prompts can be short.
   > This terminal is my BUILD terminal for this session. You create and change things in my FirstSpirit project over REST,
   > with the FirstSpirit REST API skill and the connection file that `python3 ../../scripts/check-connection.py --path`
   > names. Use the client the REST skill ships (scripts/fs-rest.sh) for every call; write no client of your own. Never print
   > the password or any other value from the connection file.
   >
   > Build from the files in decisions/ and the fragments in design-system/fragments/; the decision file wins. If they
   > contradict each other or my prompt, tell me in one line and ask, and update the decision file with the answer.
   >
   > Work at a steady pace: one request at a time, one line per object ("created <name>, read back ok"), no waiting for me
   > between objects. On HTTP 429 wait as long as Retry-After says and try once more, then stop and tell me what exists. If
   > something fails, give me the status and the likely cause; do not guess. Log every step with
   > `python3 ../../scripts/runlog.py` (start, end, error), as AGENTS.md says. Do not read the design system or the fragments
   > before a prompt asks for them.
   >
   > Later I open a second terminal, the DESIGN terminal. It only reads and decides, and writes the files in decisions/. You
   > never talk to it: the decision files are how you stay in step.

   *See:* the role confirmed in a line or two.
2. **Build.** The read-only test.
   > Make one read-only request to my project and tell me: the project name, the HTTP status, and which page templates and
   > section templates exist. Change nothing.

   *See:* your project's name, a 200, the page templates `hello_world`, `project_settings` and `metadata`, no section
   templates. A name you do not expect means the wrong project id: fix it before anything is written.
3. **Build.** The first write. The rules make the assistant run the connection check first and ask you to confirm the project
   name; say yes if it is yours.
   > Find the Hello World page in my project and set its form field pt_name to my session name. Change nothing else. Read it
   > back and show me the result.

   *See:* the field read back with your name.
4. **By hand.** Open the ContentCreator, select your project. The Hello World page is the start page and opens in the preview.
   *See:* "Hello <your name>".
5. **Build.** From now on the assistant keeps a state file, so a new session can pick up where you were.
   > Update STATE.md in this folder (create it if it is missing): Done, Open (anything that failed or you were unsure about),
   > Next (build the templates, starting with the design assets). No secret and nothing else.

*While it runs:* open `design-system/content/site.json` and read the hero and the filter texts.

**Done when** the Hello World page greets you by name in your project and `STATE.md` has Done, Open and Next.

**Empty project instead of the starting project?** There is no Hello World yet. Before task 2, paste: "Create a page
template hello_world with one text field pt_name (label Name) and a channel source that prints Hello and the field, a page
Hello World from it and a page reference for it in the site store. Read everything back."

---

## 4. Images and stylesheets

**Time.** About 12 minutes. The workshop measured 10 (median of the projects that got here).

**Goal.** The six images are in your project and the stylesheets point at the media. In parallel the design terminal opens and
decides the page template.

1. **Build.** The starting project already holds the stylesheets, fonts, script, icons, logos, ribbons and stickers; the images
   are the only files you add. Paste prompt A.
   > Upload the six JPEG files in design-system/assets as PICTURE media into my project. List the media first and overwrite
   > nothing; media folders cannot be created over REST, so upload flat. If an upload fails, name the file and why, and stop: I
   > will add the files by drag and drop. Then list uid, type and size.

   *See:* six PICTURE media named after the files, nothing overwritten.
2. **Design.** While it uploads: open a second terminal in the same folder, start your assistant there, paste its role prompt.
   > This terminal is my DESIGN terminal for this session. You only read and decide. You read design-system/ and the files in
   > decisions/, ask me a few short questions with lettered options (your recommendation first), and write my answers to
   > decisions/<name>.md. You never build, never call an API and never open the connection file.
   >
   > My BUILD terminal builds from your decision files, so keep them short (one file per template, a field table with name,
   > editor type, mandatory, source). Names follow the firstspirit-template-design skill: short, English, lower snake case,
   > no type or project prefix. If an answer changes another decision file, update that one too and tell me which. I answer
   > with short lines like "1 a | 2 b". Wait for my next prompt.

3. **Design.** Decide the page template. Read the lines and the questions, answer in one line, for example "1 a | 2 b".
   > Read design-system/fragments/page-shell.html. Write decisions/home.md, at most 12 lines: the page template home, its
   > form fields (a title, a meta description and one content area for the sections; name the content area after where it is
   > rendered, for example body), and where each field is output. Ask me at most three questions about this template, with
   > lettered options and your recommendation first. Stop and wait.

   *See:* `decisions/home.md` with the fields, the content area and your answers.
4. **Build.** When prompt A is done, paste prompt B. It rewrites the asset paths in the stylesheets to media references and
   checks that each is still a CSS file.
   > The design system's stylesheets are already in my project's media store; find them by listing the media, do not assume
   > uids or folders. In every stylesheet that has relative paths (url(../fonts/...), url(../ribbons/...), url(../icons/...),
   > the @import of the fonts stylesheet), replace them with $CMS_REF(media:"<uid>")$ of the medium with that file name.
   > Before and after each write read the medium's metadata: it must still be a CSS file with the same file name. If not,
   > restore it and tell me. Then list the replacements as "old -> new" and the stylesheets I have to switch to "Parse file"
   > in the client, because REST cannot. Touch no other file.

   *See:* the replacements (three fonts in `fonts.css`, ribbons and icons in `components.css`, one `@import` in
   `tokens.css`; `extras.css` and `tailwind-theme.css` need nothing), each stylesheet still a CSS file.
5. **By hand.** Parse file is already on for the stylesheets of the starting project, so nothing to do. In a project of your
   own, switch it on in SiteArchitect on each stylesheet the assistant named (a setting of the medium); REST and the
   ContentCreator cannot.

*While it runs:* open `design-system/css/components.css` and find a ribbon and the card icons. Which file does each use?

**Done when** six images are in the media store, the stylesheets are rewritten and still CSS files, and `decisions/home.md`
exists with your answers. You can say in one sentence what REST could do here and what it could not.

---

## 5. The first look and the scope

**Time.** About 15 minutes. The workshop measured 13.

**Goal.** A first page shows the RheinRausch design with logos, fonts and colours, in one page template with a content area for
the sections. While it builds, the design terminal writes the scope and you take two decisions about it.

1. **Build.** The page template from `decisions/home.md`.
   > Create the page template home from decisions/home.md: the form, and a minimal channel source for now. Read the form back.

2. **Design.** While it builds: the scope. Answer in one line.
   > Read design-system/fragments/README.md and the fragments, and design-system/content/site.json and experiences.json.
   > Write decisions/scope.md, at most 25 lines: (1) the templates in build order, one line each with name, type and what it
   > renders: button (link template), header and footer (global content page templates, each with its own channel source),
   > home (already decided in decisions/home.md), hero, experience_card, experience_grid (section templates). (2) Which values
   > are the same on every page (navigation, header, footer, dialog texts) and where they could come from. The project has
   > German and English: every field is language-neutral and the content is German only; write that into the file. Then ask
   > me at most two questions with lettered options and your recommendation first: where the same-on-every-page values live,
   > and one thing you would cut or add. Stop and wait; then update the file with my answers.

   *See:* `decisions/scope.md`, at most 25 lines, the templates in build order, your answers in it.
3. **Build.** When task 1 is done: the page and its page reference.
   > Create a page named Home from the template home, and a page reference for it in the site store, so that it shows in the
   > ContentCreator. Check first that neither exists.

4. **Build.** Then the markup and the stylesheets. Header and footer sit inside the page template for now; they move out in
   step 6.
   > Write the markup of the page into home: page-shell.html with header and footer in it, texts from
   > design-system/content/site.json. Link the three stylesheets, the page script and the logos by media uid (look them up by
   > file name). Render the content area where the shell has its place for the sections.

5. **By hand.** Open the page in the ContentCreator preview and `design-system/reference/index.html` in a browser, side by
   side. Compare logos, fonts, colours, header and footer. Fix what is missing before you go on.
   *See:* the header with the logo, the navigation and the footer in the RheinRausch fonts and colours, like the reference.

*While it runs:* look at `design-system/reference/index.html`: which parts are the same on every page, which are content?

**Done when** your page looks like the reference's frame, its form has a content area you can add a section to in the
ContentCreator, and `decisions/scope.md` holds your answers. You can say why the link template comes before the hero.

**Good enough to stop here.** You have seen the whole loop once: a decision file, a build, a read-back, a look.

---

## 6. Move header and footer out

**Time.** 15 to 25 minutes. The build prompt alone runs 3 to 4; the workshop planned 15 and nobody was done then.

**Goal.** Header and footer leave the page template and become shared content every page reads. The page looks exactly as
before. You decide the hero while it builds.

1. **Build.** Runs a few minutes and prints a line per object. Do not wait: go to the design task.
   > Build the templates and global content pages that decisions/scope.md names for header and footer (and for the dialog
   > texts, where it says so), in dependency order, and fill each global page from design-system/content/site.json. Where a
   > template has no decision file yet, write decisions/<name>.md first from its fragment (smallest set of fields it needs,
   > mandatory flags as rules, a default for every option field: the header button is the compact one), then build from it.
   > Do not touch home or my page yet.

   *See:* the link template, `nav_item`, `header` and `footer` created with a line each, the two global content pages filled.
2. **Design.** The hero. Read the table, answer in one line.
   > Read decisions/scope.md, design-system/fragments/hero.html and the hero in design-system/content/site.json. Write
   > decisions/hero.md, at most 15 lines: a field table with name (st_ prefix), editor type, mandatory yes or no and the
   > source key. Ask me at most three questions about this template, with lettered options and your recommendation first (for
   > example which fields are mandatory, whether the button is a link template or plain text, what happens when an image is
   > missing). Stop and wait; then update the file. If an answer contradicts decisions/scope.md, update that too and tell me
   > which files you changed.

3. **Build.** When task 1 is done: the page template reads the shared parts.
   > Change the page template home as decisions/scope.md says: header and footer (and the dialog texts) come from the global
   > content pages, each through its own output. Update decisions/home.md to match. Keep my page Home and read it back: it
   > must render the same header and footer as before. Show me what changed in the template in a few lines.

4. **By hand.** Open the preview and compare with the end of step 5. Nothing may have changed. The navigation is edited on the
   global content page of the header from now on: in SiteArchitect under Global Store, in the ContentCreator through the edit
   markers in the preview.

*While it runs:* in the client, open the global content page of the header and look at the navigation items. Who edits
them later?

**Done when** the preview looks the same as before, header and footer come from their own global content pages, and
`decisions/hero.md` holds your answers.

---

## 7. The hero

**Time.** 12 to 20 minutes. Planned 12 at the workshop.

**Goal.** The hero section template and your page with a filled hero. You decide the card and the grid while it builds.

1. **Build.** The template only.
   > Build the hero section template from decisions/hero.md and design-system/fragments/hero.html: form, channel source and
   > rules. Do not touch my page yet. Read the template back.

2. **Design.** Card and grid, two files this time.
   > Read decisions/scope.md, the fragments experience-card and filters-and-grid, design-system/content/experiences.json, the
   > filter chips under "find" in site.json and what the page script in design-system/js/ reads from a card and from the
   > chips. Write decisions/card.md and decisions/grid.md, each at most 12 lines, with a field table (name with st_ prefix,
   > editor type, mandatory, source key). The card's colour and icon come from one choice, the line (the "id" of an
   > experience: rides, river, nights, kolsch, quest, business), because the CSS class rr-line--<line> fixes both, and the
   > script maps the line to the filter tags; so the card has no icon, colour or tag fields. The grid holds its cards as a
   > list; say which template the list allows. Every option field (line, highlight, status) gets a default, so a new card
   > looks right before anything is chosen. Ask me at most three questions about card and grid together, with lettered
   > options and your recommendation first. Stop and wait; then update both files. If an answer contradicts another decision
   > file, update that too and tell me which.

3. **Build.** When task 1 is done: the hero on your page.
   > Add a hero section to the content area of my page Home, filled from the hero in design-system/content/site.json, with
   > both images by media uid (look them up by file name). Read the page back and show me each field you set.

4. **By hand.** Look at the preview. Change the headline in the form and watch it follow.
   *See:* the hero with photo, headline, accent, button, side image and sticker, like the reference.

*While it runs:* change the hero headline in the preview or the form. Where does the text come from?

**Done when** the hero looks like the reference and `decisions/card.md` and `decisions/grid.md` hold your answers.

**Good enough to stop here** for a second session.

---

## 8. The experience grid and its cards

**Time.** 20 to 40 minutes. Planned 22; at the workshop steps 6 to 8 took 30 to 40 minutes more than their 49 planned, so
stop after step 7 if the time is up.

**Goal.** The card and grid section templates, six cards inside one grid on your page, a restricted content area, a working
filter and dialog. This is the Must tier of the brief.

1. **Build.** Inside out: the card first, because the grid's list names it and cannot be saved without it.
   > Build experience_card and experience_grid from decisions/card.md, decisions/grid.md and their fragments, inner template
   > first (the grid's list of cards names the card template and cannot be saved without it). Then restrict the content area
   > of home to the hero and the experience grid. Do not touch my page yet.

2. **Build.** The grid and the six cards on your page. Six cards are many requests: this is where a 429 is most likely.
   > On my page Home: add a grid section to the content area and create the six cards in it from
   > design-system/content/experiences.json. List the sections and cards of the page when done.

3. **Build.** The check against the package, read only.
   > Read only: read my page back and compare it with site.json (hero, filter) and experiences.json. List what is missing,
   > empty or different, per section and per card. Change nothing.

   *See:* a short list of differences, ideally empty.
4. **By hand.** Open the preview. Click a card, use a filter.
   *See:* six cards, each in its colour with its icon; the dialog opens with the icon; a filter hides cards.

*While it runs:* add a seventh experience of your own. Which line does it get? What would a new line cost: a CSS class, a
script entry, a template change?

**Done when** six cards sit in the grid in the right colours, the dialog opens, one filter works, and the check lists no
missing experience.

---

## 9. The rest of the page: let the assistant run (optional)

**Time.** 15 to 25 minutes, most of it the assistant's. Planned 15.

**Goal.** The reference page has three more sections: the customer quote, the three goals and the business band. This time you
do not decide first: one prompt lets the assistant decide, build and fill all three, and you review afterwards. Compare how that
feels with steps 4 to 8.

1. **Build.** Asks nothing, runs several minutes. Read the summary at the end.
   > Build three more sections of the page, without asking me anything: the quote (fragment quote.html, content key quote in
   > design-system/content/site.json), the goals (fragment goals.html, key goals: three goal cards whose variant fixes the
   > colour, with an icon that is a FILE medium looked up by file name) and the business band (fragment business.html, key
   > business, with its image by media uid looked up by file name).
   >
   > For each of the three, in this order: (1) write decisions/<name>.md, at most 12 lines: a field table with name (st_
   > prefix), editor type, mandatory yes or no and the source key, plus every choice you made with one line why; take your
   > own recommendation for every choice. (2) Build the section template with its channel source and rules. (3) Allow it in
   > the content area of home, next to the hero and the grid. (4) Add the section to my page Home and fill it from site.json.
   > If the API lets you order the sections, use the order of the reference page: hero, quote, goals, grid, business;
   > otherwise append and tell me.
   >
   > Do not change the templates that exist, except the content area restriction of home. At the end list in at most ten
   > lines: what you built, which choices you made on your own, and what you were unsure about.

   *See:* three decision files, three section templates, three sections on your page, a ten-line summary.
2. **Design.** While it builds: review what the other terminal decided, as soon as the files exist.
   > Read decisions/quote.md, decisions/goals.md and decisions/business.md (wait for me if one does not exist yet), the
   > matching fragments in design-system/fragments/ and the keys quote, goals and business in design-system/content/site.json.
   > In at most ten lines: which choices you would have made differently and why, and whether the three files follow the same
   > rules as the decision files you wrote. Change nothing.

3. **By hand.** Compare the preview with the reference. What did you lose by not deciding first, what did you gain?
   *See:* the quote, the three goal cards and the dark business band, in the right order.

**Done when** three more sections are on your page and you can name one thing the assistant decided that you would have
decided differently.

---

## 10. Tidy the forms and hand over the snippets (optional)

**Time.** 12 to 20 minutes. Planned 12; in a test run the assistant regrouped nine forms in 4.

**Goal.** The forms of your templates are grouped and ordered for an editor without losing any content, and the snippets REST
cannot create are written down for you to add by hand.

1. **Build.** Reads over REST, so it runs in Build. Read the table, answer in one line.
   > Use the firstspirit-template-design skill (make the form clear, guiding and safe) and read all my templates back. Write
   > decisions/forms.md, at most 30 lines: per template the current order of its fields and your proposal (what belongs in
   > one group, a tab only for forms with many fields, the order an editor expects, where a label or description helps).
   > Names and editor types stay as they are. Ask me at most three questions with lettered options and your recommendation
   > first. Stop and wait; then update the file. If an answer contradicts another decision file, update that too and tell me
   > which. Change nothing in the project.

2. **Build.** When you have answered: apply it.
   > Apply decisions/forms.md, one template at a time: groups, tabs, order, labels and descriptions only. Never rename,
   > remove or retype a field, and every rule must still find its field. Read each form back and check that every old field
   > is there. Then read my page back and confirm its content is unchanged.

3. **Design.** While that runs: the snippets.
   > Snippets cannot be created over REST, so nobody will try. From the decision files and the fragments, write
   > decisions/snippets.md, at most 20 lines: ready-made starting points an editor would want (for example a hero with
   > headline and button filled, one card per line), each with a name, the template and the field values. Say in one line
   > that they are not created and that I add them in the client. Do not call any API.

4. **By hand.** Open the hero, a card and the page in the ContentCreator form: related fields grouped, a sensible order, the
   preview unchanged. Then create the snippets from `decisions/snippets.md`: ContentCreator, Template Development, Section
   templates, your template, Snippets; in SiteArchitect the Snippet tab of the template.

*While it runs:* open the hero form in the ContentCreator and think: who fills this form, and in which order do they
expect the fields?

**Done when** the forms are grouped and ordered, nothing is missing on your page, and the snippets exist in the client.

---

## 11. Look, compare, release, keep

**Time.** 10 to 15 minutes. Planned 10.

**Goal.** Your page is released, you compare it with the reference and with the solution if you have one, you read what the
template log says, and you leave the folder in a state a next session can pick up.

1. **Build.** Fill what is still empty and mandatory, then release.
   > Check my page Home for mandatory fields that are still empty (the title and the description: take them from
   > design-system/content/site.json) and fill them. Then release the page Home with its page reference, the global content
   > pages header and footer, and the media the page uses. Tell me in one line per object what you released, and what still
   > cannot be released and why.

   *See:* the title set; the page, its page reference, the two global pages and the media released, one line each.
2. **By hand.** Open the page in the ContentCreator preview and `design-system/reference/index.html` next to each other.
   Small differences are fine; you can say what differs and why.
3. **Build.** Open the generation log in SiteArchitect's Template Developer (template view, Generation log), copy it, paste
   it with the prompt.
   > This is the template error log of the preview of my page. Group the entries, tell me which are errors and which are
   > warnings about empty values, and for each error say which template and which field it comes from. Do not change
   > anything.

4. **Build.** Only now the solution: `solution/` in this folder holds the decision files and templates of one run, or a
   second project or export exists next to yours. Rule 7 of `AGENTS.md` keeps it closed until you ask in words.
   > Compare my templates and my page with the solution in solution/ (or the solution project <name or export path>): per template the fields, the editor
   > types, the rules and the channel source; per section the values. List what differs, and say for each whether mine is a
   > choice recorded in decisions/ or a gap. Change nothing in either project.

5. **Build.** Close the session: `STATE.md` (Done, Open, Next) and a copy of what was sent in `templates/<name>/`, as
   `AGENTS.md` asks. Write down the three things that blocked you or took longest; the session-report issue form of this
   repository takes exactly those three, with or without the logs of step 12.

**Done when** the page is released with its title set, you can say what differs from the reference and why, and `STATE.md`
is current.

---

## 12. Share your logs (optional)

**Time.** 5 to 10 minutes. Planned 5.

**Goal.** You decide whether to hand over the logs of your session. Nothing depends on it. It helps improve the toolkit and this
repository.

1. **By hand.** Two files exist. The run log `logs/session.log` in the repository root (local, ignored by Git) records steps,
   seconds and errors and how they were handled. The toolkit's feedback note in `.firstspirit-feedback/` in the folder you
   started the assistant in exists if `FIRSTSPIRIT_FEEDBACK` was set before the start (step 1) and the session used a toolkit
   skill: toolkit version, assistant, skills and files read, empty sections for you. No prompts, answers or project names;
   nothing is sent anywhere. Read the summary, then check that nothing identifiable is left.
   ```bash
   cd ~/firstspirit-ai-development && python3 scripts/runlog.py summary && python3 scripts/runlog.py check
   ```
2. **Build.** Let the assistant look for anything that could still identify you or anyone else.
   > Read this log file: logs/session.log in the repository root, and every note in .firstspirit-feedback/ in this folder,
   > if the folder exists. List every line that could identify a person, a company, a server or one of my own projects:
   > names, user names, e-mail addresses, host names, server addresses, project or branch names, file paths with my name.
   > Give the line number and the kind of thing, not the content. If you find a password, a key or a token, give only the
   > line number and say so. Do not change the file. Then propose a cleaned copy as a new file next to it and tell me what
   > you replaced. Never print the password.

3. **By hand.** Fill in the feedback note (what happened, what you expected, the toolkit team's questions), then open an
   issue in this repository with the session-report template, or one in the toolkit's repository from the note (its README,
   section Feedback). Issues are public: no customer names, no project content, no credentials.

**Done when** you have read both files yourself and decided whether to share them, and nothing identifiable and no credential
is in a file you hand over.

---

## What you have now

Eight to eleven templates built from decision files, a released page that matches the reference, global content for the shared
parts, forms an editor can use, and the trail of every decision in `decisions/`. The same loop works on your own project: a
brief, a design package, decision files, build, read back, look. Two guides follow: `GUIDE-B.md` takes the same project
headless, a small web app that reads your content from the delivery layer and is still edited in the ContentCreator preview;
`GUIDE-C.md` makes it yours, your pitch as a section of the page and the project ready for a stranger.
