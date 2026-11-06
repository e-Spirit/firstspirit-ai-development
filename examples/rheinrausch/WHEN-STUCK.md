# When stuck: symptoms, causes, fixes

The same answers as the "if stuck" lists in `GUIDE-A.md`, sorted by what you see instead of by step, plus the three prompts that
sort out most trouble. Look up the symptom, apply the fix, carry on where you were. Nothing here needs a secret printed.

Two rules first. **Do not start a step again** because one prompt failed: the objects it created are in the project, and a second
run makes them twice. **Do not let the assistant try random things**: ask it for the status code and the cause, then fix one thing.

---

## 1. The three prompts that fix most of it

**Something failed.** Copy the error text (never the password) into the same session:

> This failed. Find the cause and fix it, then read it back.

**The connection test failed.** This finds the cause without printing a secret and changes nothing:

> The connection test failed. Find out why, step by step, without printing any secret. First check that the file is readable
> and that the four variables are set (names only). Then repeat the request and read the status code and the response text
> (never my password). Tell me which of these it is: server address wrong or not reachable, login wrong (401), no permission on
> this project (403), project ID wrong or not found (404), network, VPN or certificate problem. Propose one fix, wait until I
> have applied it, then test again. Change nothing in the project.

**The server answered 429 and the assistant stopped.** Wait a minute or two, then:

> That stopped on a 429. Wait one minute. Then list what exists for what we were doing, tell me what is missing or
> incomplete, create only what is missing (never an object twice), and read each back once.

**The assistant has run for minutes with no new line.** Do not paste the prompt again. Ask:

> Where are you, what was the last request and its status code?

---

## 2. Connection and rights

- **401 Unauthorized**: wrong user name or password, or the quotes in the connection file were lost. Every value needs single
  quotes; a `$` in an unquoted password is expanded to nothing. No comment after a value.
- **403 Forbidden on a write**: your login may not write to this project, or the group that builds has no rights on that store.
  Global content pages need rights on the Global Store, templates on the Template Store. `scripts/project-rights.py` in the
  repository root gives the group what it needs (`project-export/README.md`, after the import).
- **404 or "project not found"**: the project id or the REST address is wrong. Check both; the address ends in `/rest/v1`.
- **A project name you do not expect** after the first read: the wrong project id in the connection file. Fix it, test again,
  before anything is written.
- **No connection, timeout, certificate error**: network, VPN or proxy. Open the REST address in a browser first.
- **"Cannot read the connection file"**: run `python3 scripts/check-connection.py --path` in the repository root and give the
  assistant the path it prints. Never commit the file; the hooks refuse it.
- **The project does not show in the client**, or cannot be opened: the group is missing or your user is not in it. Without a
  valid group a project cannot be opened in SiteArchitect or ContentCreator, and server-admin rights are needed to see projects
  one is not configured for.
- **The assistant offers to put the password in a shell profile, a script or a file in the repository**: decline. It stays in
  `connection.env` and nowhere else.
- **The assistant wants to import or export the project**: not in the guide. The steps only read and write over REST. Say no.
- **HTTP 429, "too many requests"**: the server limits requests per minute and per user. Stop, wait, then the 429 prompt above.

---

## 3. The assistant and the two terminals

- **No FirstSpirit skills listed**: the toolkit is not installed in this assistant. Install it, restart, ask again.
  `scripts/check-skills.py` in the repository root shows what is installed where.
- **The assistant does not know `AGENTS.md`**: it was not started in `examples/rheinrausch`. Quit, change there, start again.
- **A prompt went into both terminals**: stop the build terminal ("Stop, ignore the last prompt, change nothing"), check that
  `decisions/` has one file per template, carry on in the design terminal.
- **The design terminal starts to build or calls an API**: stop it. It only writes decision files. Paste its role prompt again.
- **The build terminal asks which fields to use**: answer briefly, or "take the smallest set the fragment needs". The decision
  file is the specification; if it is missing, let the build terminal write it from the fragment first.
- **The assistant proposes a field that is not in the decision file**: remove it. The decision file wins over the fragment and
  over the prompt; if they contradict each other, the assistant says so in one line and asks.
- **The assistant builds everything twice**: a prompt was pasted twice, or a step was started again. Ask it to list what exists,
  remove the duplicates, and read the rest back.

---

## 4. Media and stylesheets

- **The upload over REST fails**: add the six images by drag and drop in the client, then run the stylesheet prompt; it finds the
  media by file name.
- **The assistant uploads SVG files as PICTURE or tries to create a media folder**: folders cannot be created over REST, upload
  flat; SVG files are FILE media. The REST skill says so.
- **A stylesheet is no longer a CSS file after the rewrite**: ask the assistant to restore it as the prompt says; if that fails,
  add the original from `design-system/css/` by drag and drop and repeat the prompt for that one file.
- **The assistant also rewrote `extras.css`, `tailwind-theme.css` or the JavaScript**: those have no relative paths. Ask it to undo.
- **The preview shows plain text, no fonts or colours**: a stylesheet still has relative paths, or (in a project of your own)
  Parse file is off on it. The starting project has it on; REST cannot set it, SiteArchitect can (a property of the medium).
- **A logo or image is missing in the preview**: ask which media uid the markup uses and whether it exists in your project
  (list the media by file name). Never a file name in place of a uid.

---

## 5. Templates, pages and the preview

- **The page does not show up in the ContentCreator**: ask the assistant to read the page and the page reference back and say
  where the reference sits in the site store. Do not create them again.
- **The logos are broken or the navigation is empty** after header and footer moved out: a global content page is missing or
  empty, or the logo uids do not exist. Read the global content pages back and compare the uids with the media list.
- **The preview reports errors in its log**: paste the log to the build terminal, "this is the template error log, find the
  cause". That is a normal way to work, not a failure.
- **No background image in the hero**: the image field is empty or the uid is wrong. Read the field back.
- **A mandatory field has no effect**: the rules were not written. "Write the rules for the mandatory fields and read them back."
- **The grid template cannot be saved**: the card template does not exist yet or has another name. The card comes first; the
  grid's list names it.
- **The content area refuses to save a section**: the restriction was set before the templates existed or lists the wrong
  ones. Read the content area back.
- **Cards appear outside the grid**: a card was created on the page instead of inside the grid. Remove it, create it inside.
- **A card has no colour or icon**: the class `rr-line--<line>` is missing or the line value is wrong. Read the card's line
  field and its channel back.
- **The filter hides everything or nothing**: the chip labels must be exactly the tags the page script knows. Compare the chips
  with `design-system/js/page.js`.
- **Hook and price both show on a card**: the channel must show one or the other. Check the card channel against
  `decisions/card.md`.
- **A quote in a text breaks a card**: the data attributes are not escaped (a known limit of the example). Remove the quote.
- **A field is missing after the forms were tidied**: "Compare the old and the new form of <template>, find the field that is
  gone and restore it with the same name and type." Then read the page back again.
- **A rule no longer works after the grouping**: paste the message and ask the assistant to check that the rule's target still
  exists.
- **More than eight templates in the scope**: the names are fixed. Ask it to remove the others.

---

## 6. When nothing here matches

Ask the build terminal for the last request, its status code and the response text, and give it the error with one line:
"This failed. Find the cause and fix it, then read it back." If it is a limit of the REST API, the assistant should say so and
hand that step over to you in the client; the REST skill knows what the API cannot do. Write what blocked you into `STATE.md`
under Open, and if it took long, into an issue of this repository: that list is the most useful feedback it can get.
