# Guide A: working with AI on FirstSpirit templates

You build the RheinRausch one-pager in your own FirstSpirit project with an AI assistant and the FirstSpirit AI Toolkit: a page
template, shared header and footer, a hero, a grid of cards. On the way you learn the loop that makes this work: decide, build,
read back, look, keep. Two to three hours, in as many sessions as you like; the guide says where a good stopping point is.

The guide comes from a workshop day. There the steps were timed and a facilitator opened them one by one; here you set the
pace, and the "if stuck" lists carry what the helpers in the room answered. Prompts are meant to be pasted as they are. When a
prompt says "my session name", the assistant uses the name you give it in step 1.

Two terminals, two jobs, from step 3 on: the **build terminal** holds the connection and creates everything over REST; the
**design terminal** only reads and decides, and writes the decision files the build terminal builds from. The two never talk;
the files in `decisions/` are how they stay in step. One assistant, two windows, both started in this folder.

Prefer a page to a Markdown file? `GUIDE-A.html` next to this file is the same text with one drop-down per step and a Copy
button on every prompt; open it in a browser. When something fails, `WHEN-STUCK.md` (and `.html`) has the fixes sorted by
symptom.

Keep the solution closed. If a solution export or project exists next to yours, it is for step 9, when you compare. The
assistant knows this (rule 7 of the root `AGENTS.md`, rule 8 of the one in this folder).

---

## 0. Before you start

Do these once. Each is a page of its own; this list only says in which order.

1. **An assistant with the toolkit.** Claude Code, Codex, Gemini CLI or Cursor with the FirstSpirit AI Toolkit 0.8.2 or newer
   installed (`github.com/e-Spirit/firstspirit-ai-toolkit`, its README). `scripts/check-skills.py` in the repository root
   shows what it finds.
2. **This repository**, cloned, with the hooks switched on (`scripts/install-hooks.sh`, once per clone), so that no connection
   file can be committed by accident. The README's quick start has the commands.
3. **A development project on a FirstSpirit server you may write to.** Never production, never a project with customer data.
   The quickest way is the starting project in `project-export/`: its README says how to import it and what to do right after
   (the group that builds, the project apps your route needs, then the rights with `scripts/project-rights.py`). An empty
   project of your own works too; then the Hello World page of step 2 is one you create first (prompt at the end of step 2).
4. **Your connection file**, `connection.env` in the repository root, filled in for that project, checked:
   ```bash
   python3 scripts/check-connection.py
   ```
   PASS on every line, the project name at the end, and no value printed. Keep the single quotes around every value and put no
   comment after a value. The check also warns when the file lies in a Git repository that does not ignore it.
5. **Read `BRIEF.md`**, five minutes. The design system in `design-system/` is what you build; `reference/index.html` is the
   visual target, `fragments/` the markup you cut into templates, `content/` the texts and the six experiences.

---

## 1. Start the assistant, check the rules

**Goal.** Your assistant has the FirstSpirit skills, has read the rules, and knows what to call you.

Start your assistant in this folder (`examples/rheinrausch`), not in the repository root, and paste:

> Which FirstSpirit skills do you have? Then read AGENTS.md in the repository root and in this folder, and tell me in three
> lines what they ask of you. Then ask me what name to call me in this session, and use that name wherever a later prompt says
> "my session name".

**You should see** a list of FirstSpirit skills, three lines on the rules (development project only, create over REST, read
back after every write, no names or secrets in the run log, decisions as specification) and the question for your name.

**If stuck.**
- The assistant lists no FirstSpirit skills: the toolkit is not installed in this assistant. Install it, restart, ask again.
- The assistant does not know `AGENTS.md`: it was not started in this folder. Quit, change into `examples/rheinrausch`, start
  again.

---

## 2. Connect, test, debug

**Goal.** The assistant reads your project and writes your name on the Hello World page. If something fails, you find the cause
without showing a secret.

This terminal is your **build terminal**. Paste the role prompt once; the later prompts can then be short.

> This terminal is my BUILD terminal for this session. You create and change things in my FirstSpirit project over REST, with
> the FirstSpirit REST API skill and the connection file that `python3 ../../scripts/check-connection.py --path` names. Use
> the client the REST skill ships (`scripts/fs-rest.sh`) for every call; write no client of your own. Never print the password
> or any other value from the connection file.
> Build from the files in decisions/ and the fragments in design-system/fragments/; the decision file wins. If they contradict
> each other or my prompt, tell me in one line and ask, and update the decision file with the answer.
> Work at a steady pace: one request at a time, one line per object ("created <name>, read back ok"), no waiting for me
> between objects. On HTTP 429 wait as long as Retry-After says and try once more, then stop and tell me what exists. If
> something fails, give me the status and the likely cause; do not guess.
> Later I open a second terminal, the DESIGN terminal. It only reads and decides, and writes the files in decisions/. You never
> talk to it: the decision files are how you stay in step.

Then the read-only test:

> Make one read-only request to my project and tell me: the project name, the HTTP status, and which page templates and
> section templates exist. Change nothing.

**You should see** your project's name, a 200, three page templates (`hello_world`, `project_settings`, `metadata`) and no
section templates yet. The name must be your project's. A name you do not expect means the wrong project id in the connection file: fix it, test again.

If it works, two more prompts:

> Find the Hello World page in my project and set its form field pt_name to my session name. Change nothing else. Read it back
> and show me the result.

> Update STATE.md in this folder (create it if it is missing): Done, Open (anything that failed or you were unsure about),
> Next (build the templates, starting with the design assets). No secret and nothing else.

**You should see** the value read back with your name, and a `STATE.md` with Done, Open and Next. Open the Hello World page in
the ContentCreator preview: it greets you by name.

**If the test failed**, do not let the assistant try random things. Paste this; it finds the cause without printing a secret and
changes nothing:

> The connection test failed. Find out why, step by step, without printing any secret. First check that the file is readable
> and that the four variables are set (names only). Then repeat the request and read the status code and the response text
> (never my password). Tell me which of these it is: server address wrong or not reachable, login wrong (401), no permission on
> this project (403), project ID wrong or not found (404), network, VPN or certificate problem. Propose one fix, wait until I
> have applied it, then test again. Change nothing in the project.

**If stuck.**
- 401: wrong user name or password, or the quotes in the file were lost. Every value needs single quotes; a `$` in an unquoted
  password is expanded to nothing.
- 403: your login may not write to this project. The group that builds needs its rights (`project-export/README.md`, after
  the import; `scripts/project-rights.py`).
- 404 or "project not found": the project id or the REST address is wrong. Check both; the address ends in `/rest/v1`.
- No connection, timeout, certificate error: network, VPN or proxy. Open the REST address in a browser first.
- The assistant says it cannot read the file: run `python3 ../../scripts/check-connection.py --path` and give it the path that
  prints. Never commit the file.
- The assistant offers to put the password in a shell profile or a file in the repository: decline. It stays in
  `connection.env` and nowhere else.
- The assistant wants to import or export the project: not in this guide. The steps only read and write over REST. Say no.
- HTTP 429, "too many requests": the server limits requests per minute and per user. Stop, wait a minute or two, then paste:

  > That stopped on a 429. Wait one minute. Then list what exists for what we were doing, tell me what is missing or
  > incomplete, create only what is missing (never an object twice), and read each back once.

**Empty project instead of the starting project?** Then there is no Hello World yet. Before the test prompt, paste:

> Create a page template hello_world with one text field pt_name (label "Name") and a channel source that prints "Hello" and
> the field. Then a page Hello World from it and a page reference for it in the site store, so that it shows in the
> ContentCreator. Read everything back.

---

## 3. Images and stylesheets

**Goal.** The six images are in your project and the stylesheets point at the media. In parallel your design terminal opens and
decides the page template.

The starting project already holds the stylesheets, fonts, script, icons, logos, ribbons and stickers. The images are the only
files you add. Build terminal:

> Upload the six JPEG files in design-system/assets as PICTURE media into my project. List the media first and overwrite
> nothing; media folders cannot be created over REST, so upload flat. If an upload fails, name the file and why, and stop: I
> will add the files by drag and drop. Then list uid, type and size.

While it uploads, open a **second terminal** in this folder and start your assistant there. This is the **design terminal**.
Paste its role prompt:

> This terminal is my DESIGN terminal for this session. You only read and decide. You read design-system/ and the files in
> decisions/, ask me a few short questions with lettered options (your recommendation first), and write my answers to
> decisions/<name>.md. You never build, never call an API and never open the connection file.
> My BUILD terminal builds from your decision files, so keep them short (one file per template, a field table with name,
> editor type, mandatory, source). Names follow the firstspirit-template-design skill: short, English, lower snake case, no
> type or project prefix. If an answer changes another decision file, update that one too and tell me which. I answer with
> short lines like "1 a | 2 b". Wait for my next prompt.

Then, in the design terminal, the first decision:

> Read design-system/fragments/page-shell.html. Write decisions/home.md, at most 12 lines: the page template home, its form
> fields (a title, a meta description and one content area for the sections; name the content area after where it is
> rendered, for example body), and where each field is output. Ask me at most three questions about this template, with
> lettered options and your recommendation first. Stop and wait.

Read the table, answer in one line. Back in the build terminal, once the upload is done:

> The design system's stylesheets are already in my project's media store; find them by listing the media, do not assume uids
> or folders. In every stylesheet that has relative paths (url(../fonts/...), url(../ribbons/...), url(../icons/...), the
> @import of the fonts stylesheet), replace them with $CMS_REF(media:"<uid>")$ of the medium with that file name. Before and
> after each write read the medium's metadata: it must still be a CSS file with the same file name. If not, restore it and tell
> me. Then list the replacements as "old -> new" and the stylesheets I have to switch to "Parse file" in the client, because
> REST cannot. Touch no other file.

The stylesheets of the starting project already have **Parse file** switched on (the export kept the flag), so the rewrite is
all it takes. In a project of your own, switch it on by hand in SiteArchitect on each stylesheet the assistant names (a property
of the medium): REST cannot, and without it the `$CMS_REF$` references stay text and the page comes out unstyled.

**You should see** six PICTURE media, named after the files; a list of replacements (three fonts in `fonts.css`, ribbons and
icons in `components.css`, the one `@import` in `tokens.css`; `extras.css` and `tailwind-theme.css` need nothing), each
stylesheet still a CSS file; `decisions/home.md` with your answers.

**If stuck.**
- A prompt ended with an error: copy the error text (never the password) into the same session with one line, "This failed.
  Find the cause and fix it, then read it back." Do not start the step again from scratch. This is the fix for most errors in
  every step that follows.
- The upload over REST fails: add the six images by drag and drop in the client, then run the stylesheet prompt; it finds the
  media by file name.
- The assistant uploads the SVGs as PICTURE or tries to create a folder: say that folders are not possible over REST and SVG
  files are FILE media. The REST skill says so.
- A stylesheet is no longer a CSS file after the rewrite: ask the assistant to restore it as the prompt says; if that fails,
  add the original from the repository by drag and drop and repeat the prompt for that one file.
- The assistant also rewrote `extras.css` or the JavaScript: those files have no relative paths. Ask it to undo.
- The preview shows plain text, no fonts or colours: a stylesheet still has relative paths, or (own project) Parse file is off.

---

## 4. The first look

**Goal.** A first page shows the RheinRausch design with logos, fonts and colours, in one page template, with a content area
for the sections that come later.

Build terminal, three prompts, one after the other, each finished before the next. They build from `decisions/home.md`.

> Create the page template home from decisions/home.md: the form, and a minimal channel source for now. Read the form back.

> Create a page named Home from the template home, and a page reference for it in the site store, so that it shows in the
> ContentCreator. Check first that neither exists.

> Write the markup of the page into home: page-shell.html with header and footer in it, texts from design-system/content/site.json.
> Link the three stylesheets, the page script and the logos by media uid (look them up by file name). Render the content area
> where the shell has its place for the sections.

Open the page in the ContentCreator preview next to `design-system/reference/index.html`: logos, fonts, colours, header and
footer. Fix what is missing before you go on. Then open the page in the ContentCreator form: you can add a section to the
content area.

**Good enough to stop here.** You have seen the whole loop once: a decision file, a build, a read-back, a look. Everything after
this adds templates; nothing new in kind until step 7.

**If stuck.**
- A logo or image is missing in the preview: ask which media uid the markup uses and whether it exists in your project (list by
  file name). Never a file name in place of a uid.
- The page does not show up in the ContentCreator: ask the assistant to read the page and the page reference back and say
  where the reference sits in the site store. Do not create them again.
- The preview shows plain text: see step 3.

---

## 5. Scope and shared values

**Goal.** A one-page scope with the templates to build, and your decisions about it.

Design terminal only; the build terminal waits.

> Read design-system/fragments/README.md and the fragments, and design-system/content/site.json and experiences.json. Write
> decisions/scope.md, at most 25 lines: (1) the templates in build order, one line each with name, type and what it renders:
> button (link template), header and footer (global content page templates, each with its own channel source), home (already
> built), hero, experience_card, experience_grid (section templates). (2) Which values are the same on every page (navigation,
> header, footer, dialog texts) and where they could come from. Then ask me at most three questions with lettered options and
> your recommendation first: where the same-on-every-page values live, which languages, and one thing you would cut or add.
> Stop and wait; then update the file with my answers.

Answer in one line, for example "1 a | 2 b | 3 a".

**You should see** `decisions/scope.md`, about 25 lines, eight templates in build order, your answers in it. You can say why the
link template comes before the hero.

**If stuck.**
- More than eight templates: say so, the names are fixed. Ask it to remove the others.
- The assistant starts to build or calls an API: stop it. This step only writes the scope file.
- You pasted the prompt into both terminals: stop the build terminal ("Stop, ignore the last prompt, change nothing"), check
  that `decisions/` has one `scope.md`, carry on in the design terminal.

---

## 6. Header and footer move out

**Goal.** Header and footer leave the page template and become shared content every page reads. The page looks exactly as
before. While it builds, you decide the hero.

Build terminal (a few minutes; it prints a line per object):

> Build the templates and global content pages that decisions/scope.md names for header and footer (and for the dialog
> texts, where it says so), in dependency order, and fill each global page from design-system/content/site.json. Where a
> template has no decision file yet, write decisions/<name>.md first from its fragment (smallest set of fields it needs,
> mandatory flags as rules), then build from it. Do not touch home or my page yet.

Meanwhile, design terminal:

> Read decisions/scope.md, design-system/fragments/hero.html and the hero in design-system/content/site.json. Write
> decisions/hero.md, at most 15 lines: a field table with name (st_ prefix), editor type, mandatory yes or no and the source
> key. Ask me at most three questions about this template, with lettered options and your recommendation first (for example
> which fields are mandatory, whether the button is a link template or plain text, what happens when an image is missing).
> Stop and wait; then update the file. If an answer contradicts decisions/scope.md, update that too and tell me which files you
> changed.

When the build is done, build terminal:

> Change the page template home as decisions/scope.md says: header and footer (and the dialog texts) come from the global
> content pages, each through its own output. Update decisions/home.md to match. Keep my page Home and read it back: it must
> render the same header and footer as before. Show me what changed in the template in a few lines.

**You should see** the link template, `nav_item`, `header` and `footer` created with a line each, the two global content pages
filled, `decisions/hero.md`, and a preview that looks the same as at the end of step 4. In the client, the navigation is now
edited on the global content page.

**If stuck.**
- The logos are broken or the navigation is empty: a global content page is missing or empty, or the logo uids do not exist.
  Ask the assistant to read the global content pages back and compare the uids with the media list.
- The first write to a global content page answered 403: the group has no rights on the Global Store. `scripts/project-rights.py`
  gives them (step 0).
- The preview reports errors in its log: paste the log to the assistant, "this is the template error log, find the cause".
  That is a normal way to work.
- The build terminal asks which fields to use: answer briefly, or "take the smallest set the fragment needs".
- A prompt has run for minutes with no new line: do not paste it again, that builds everything twice. Ask "Where are you, what
  was the last request and its status code?"

---

## 7. The hero

**Goal.** The hero section template, and your page with a filled hero. While it builds, you decide the card and the grid.

Build terminal:

> Build the hero section template from decisions/hero.md and design-system/fragments/hero.html: form, channel source and
> rules. Do not touch my page yet. Read the template back.

Design terminal:

> Read decisions/scope.md, the fragments experience-card and filters-and-grid, design-system/content/experiences.json, the
> filter chips under "find" in site.json and what the page script in design-system/js/ reads from a card and from the chips.
> Write decisions/card.md and decisions/grid.md, each at most 12 lines, with a field table (name with st_ prefix, editor type,
> mandatory, source key). The card's colour and icon come from one choice, the line (the "id" of an experience: rides, river,
> nights, kolsch, quest, business), because the CSS class rr-line--<line> fixes both, and the script maps the line to the
> filter tags; so the card has no icon, colour or tag fields. The grid holds its cards as a list; say which template the list allows. Ask me at
> most three questions about card and grid together, with lettered options and your recommendation first. Stop and wait; then
> update both files. If an answer contradicts another decision file, update that too and tell me which.

Build terminal, when the template is there:

> Add a hero section to the content area of my page Home, filled from the hero in design-system/content/site.json, with both
> images by media uid (look them up by file name). Read the page back and show me each field you set.

**You should see** the hero in the preview with photo, headline, accent, button, side image and sticker, like the reference;
`decisions/card.md` and `decisions/grid.md` with your answers. Change the headline in the form and watch the preview.

**Good enough to stop here** for a second session.

**If stuck.**
- No background image: the image field is empty or the uid is wrong. Ask the assistant to read the field back.
- A mandatory field has no effect: the rules were not written. "Write the rules for the mandatory fields and read them back."
- The assistant proposes a field that is not in `decisions/hero.md`: the decision file is the specification. Remove it.

---

## 8. The experience grid and its cards

**Goal.** The card and grid section templates, six cards inside one grid on your page, a restricted content area, a working
filter and dialog. Then the forms tidied for an editor, and the snippets written down.

Build terminal, inside out:

> Build experience_card and experience_grid from decisions/card.md, decisions/grid.md and their fragments, inner template
> first (the grid's list of cards names the card template and cannot be saved without it). Then restrict the content area of
> home to the hero and the experience grid. Do not touch my page yet.

> On my page Home: add a grid section to the content area and create the six cards in it from
> design-system/content/experiences.json. List the sections and cards of the page when done.

> Read only: read my page back and compare it with site.json (hero, filter) and experiences.json. List what is missing, empty
> or different, per section and per card. Change nothing.

Open the page in the preview. Click a card, use a filter.

**You should see** six cards in a grid, each in its colour with its icon; the dialog opens with the icon; a filter hides cards;
the comparison lists nothing missing.

Now the forms, in the build terminal (no second terminal in this part):

> Use the firstspirit-template-design skill (make the form clear, guiding and safe) and read all my templates back. Write
> decisions/forms.md, at most 30 lines: per template the current order of its fields and your proposal (what belongs in one
> group, a tab only for forms with many fields, the order an editor expects, where a label or description helps). Names and
> editor types stay as they are. Ask me at most three questions with lettered options and your recommendation first. Stop and
> wait; then update the file. If an answer contradicts another decision file, update that too and tell me which. Change
> nothing in the project.

> Apply decisions/forms.md, one template at a time: groups, tabs, order, labels and descriptions only. Never rename, remove or
> retype a field, and every rule must still find its field. Read each form back and check that every old field is there. Then
> read my page back and confirm its content is unchanged.

> Snippets cannot be created over REST, so do not try. Write decisions/snippets.md, at most 20 lines: ready-made starting
> points an editor would want (for example a hero with headline and button filled, one card per line), each with a name, the
> template and the field values. Say in one line that you did not create them and that I add them in the client. Do not call
> any API.

Open the hero, a card and the page in the ContentCreator form: related fields grouped, a sensible order, the preview unchanged.
Create the snippets yourself in SiteArchitect, in the template store.

**If stuck.**
- A card has no colour or icon: the class `rr-line--<line>` is missing or the line value is wrong. Ask the assistant to read
  the card's line field and its channel back.
- The filter hides everything or nothing: the chip labels must be exactly the tags the page script knows. Ask the assistant to
  compare the chips with the script.
- Hook and price both show: the channel must show one or the other. Check the card channel against `decisions/card.md`.
- The grid template cannot be saved: the card template does not exist yet or has another name. The card comes first.
- The content area refuses to save a section: the restriction was set before the templates existed or lists the wrong ones.
  Ask the assistant to read the content area back.
- Cards appear outside the grid: a card was created on the page instead of inside the grid. Remove it, create it inside.
- A quote in a text breaks a card: the data attributes are not escaped (a known limit of the example). Remove the quote.
- A field is missing after the forms were applied: "Compare the old and the new form of <template>, find the field that is
  gone and restore it with the same name and type." Then read the page back again.
- A rule no longer works after the grouping: paste the message and ask it to check that the rule's target still exists.

---

## 9. Look, compare, keep

**Goal.** You compare your page with the reference, read what the template log says, and leave the folder in a state a next
session can pick up.

Open the page in the ContentCreator preview and `design-system/reference/index.html` next to each other. Small differences are
fine; you can say what differs and why.

Open the template error log of the preview (Template Developer in SiteArchitect) and paste it to the build terminal:

> This is the template error log of the preview of my page. Group the entries, tell me which are errors and which are warnings
> about empty values, and for each error say which template and which field it comes from. Do not change anything.

**Only now the solution**, if you have one next to yours (a second project, or an export): tell the assistant in words that you
want the comparison. Rule 7 of `AGENTS.md` keeps it closed until you do.

> Compare my templates and my page with the solution project <name or export path>: per template the fields, the editor
> types, the rules and the channel source; per section the values. List what differs, and say for each whether mine is a
> choice recorded in decisions/ or a gap. Change nothing in either project.

Then close the session properly: the build terminal updates `STATE.md` (Done, Open, Next) and keeps a copy of what it sent in
`templates/<name>/`, as `AGENTS.md` asks. Write down what blocked you or took longest: that list is the most useful feedback
this repository can get.

**Optional: hand in your run log.** `scripts/runlog.py summary` in the repository root shows time per step, errors and how they
were handled; `scripts/runlog.py check` says whether anything identifiable is left. The log is redacted as it is written, but
read it yourself before you share it, and take out anything that could still identify you or anyone else. Then open an issue
with the session-report template in this repository.

---

## What you have now

Eight templates built from decision files, a page that matches the reference, global content for the shared parts, forms an
editor can use, and the trail of every decision in `decisions/`. The same loop works on your own project: a brief, a design
package, decision files, build, read back, look. The next guide adds headless delivery to this project.
