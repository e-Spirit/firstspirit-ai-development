# When stuck: symptoms, causes, fixes

For Guides A, B and C, sorted by what you see. Look up the symptom, apply the fix, carry on where you were. Nothing here needs
a secret printed. Two rules first. **Do not start a step again** because one prompt failed: what it created is in the project,
and a second run makes it twice. **Do not let the assistant try random things**: ask for the status code and the cause, fix one
thing, read back.

---

## 1. Try this first, in any step

- **A prompt ended with an error, or the preview shows one.** Copy the error text (never the password) into the same session:
  > This failed. Find the cause and fix it, then read it back.
- **A prompt has run for minutes with no new line.** Do not paste it again: that builds everything twice. Ask:
  > Where are you, what was the last request and its status code?

  If it repeats a failing request, tell it to stop and name the error.
- **HTTP 429, "too many requests", or the assistant says it is throttled.** The server limits requests per minute and per
  user. Stop the assistant, wait one to two minutes, then paste this in the build terminal. A 401 right before it can be a
  login limit: do not retry the login more than twice.
  > That stopped on a 429. Wait one minute. Then list what exists for what we were doing, tell me what is missing or
  > incomplete, create only what is missing (never an object twice), and read each back once.
- **The connection test failed.** This finds the cause without printing a secret and changes nothing:
  > The connection test failed. Find out why, step by step, without printing any secret. First check that the file is
  > readable and that the four variables are set (names only). Then repeat the request and read the status code and the
  > response text (never my password). Tell me which of these it is: server address wrong or not reachable, login wrong
  > (401), no permission on this project (403), project ID wrong or not found (404), network, VPN or certificate problem.
  > Propose one fix, wait until I have applied it, then test again. Change nothing in the project.
- **A prompt went into the wrong terminal.** Stop that assistant (Esc, then "Stop, ignore the last prompt, change nothing").
  Check with `ls decisions` that no file was written twice. Paste the prompt in the right terminal.
- **The assistant wants to do something the prompt did not ask.** Say no. Typical: export or import the project, put the
  password somewhere else, add a template or a field. The decision files are the specification; the password stays in
  `connection.env`.

---

## 2. Repository, assistant, connection file

- **The clone asks for a user name and password, then refuses them.** GitHub does not accept passwords for Git. Use SSH with a
  key added to your account, sign in once with the GitHub CLI (`gh auth login`), or download the ZIP from the repository page.
- **"cd: no such file or directory" after a clone that worked.** The clone ran without the folder at the end and went into the
  folder your terminal was in. Move it, or clone again with the full command.
- **The assistant lists no FirstSpirit skills, or check-skills.py reports them missing.** The toolkit is not installed in this
  assistant. Install it (the toolkit's README), restart, ask again. If the skills are installed but not found, the search
  path may need `FS_SKILLS_PATH`. If the toolkit is installed but its session-start hook did not load the skills, set
  `FIRSTSPIRIT_PROJECT=1` in the terminal before starting the assistant.
- **The assistant does not know `AGENTS.md`.** It was not started in the example folder. Quit, change into
  `examples/rheinrausch`, start again.
- **The check says a value "has a comment after the value".** Move the comment to its own line above the value, or delete it:
  `FS_PROJECT_ID='123456'` with nothing after the closing quote.
- **The check says FS_STAGE is empty.** Add `FS_STAGE='development'`; it is in the template, your file may lack it.
- **The check says the GET answered 400.** The request did not reach the REST module: the address is wrong or points at
  another web page. It must be the server's REST address and end in `/rest/v1`.
- **401 Unauthorized.** Wrong user name or password, or the quotes in the file were lost. Every value needs single quotes; a
  `$` in an unquoted password is expanded to nothing. If the password has a single quote itself, change it.
- **403 Forbidden on a write.** Your login may not write to this project, or the group that builds has no rights on that
  store: global content pages need the Global Store, templates the Template Store. `scripts/project-rights.py` gives the group
  what it needs (`project-export/README.md`, after the import).
- **404 or "project not found".** The project id or the REST address is wrong. Check both.
- **A project name you do not expect.** The wrong project id. Fix it and test again before anything is written.
- **The project does not show in the client, or cannot be opened.** The group is missing or your user is not in it. Without a
  valid group a project cannot be opened in SiteArchitect or ContentCreator, and server-admin rights are needed to see
  projects one is not configured for.
- **No connection, timeout, certificate error.** Network, VPN or proxy. Open the REST address in a browser first.
- **The check says the file does not exist, but you created it.** It is in the wrong place. It belongs in the repository
  root next to `connection.env.example`, not in `examples/rheinrausch`. To keep it elsewhere, set `FS_CONNECTION_FILE` to its
  full path before you start the assistant; `python3 scripts/check-connection.py --path` shows which file is taken and why.
- **The assistant says it cannot read the file.** Give it the path that `check-connection.py --path` prints.
- **You committed or pushed `connection.env`.** Change the password now. Then remove the file from the repository; do not
  try to rewrite the history alone if the repository is shared.
- **Prompt 2 of step 2, or any prompt, shows a value.** Stop. Change the password if it was printed. The assistant must show
  names only.
- **The assistant offers to put the password in a shell profile, a script or a file in the repository.** Decline.
- **The assistant wants to import or export the project.** Not in the guides. The steps only read and write over REST.
- **The assistant waits for an approval nobody gives.** It wants to write outside the folders the repository allows. The
  scratch folder for its own files is `tmp/` (the README, safe mode); tell it to write there, or approve that one write.

---

## 3. The two terminals and the decision files

- **The design terminal starts to build or calls an API.** Stop it. It only writes decision files. Paste its role prompt
  again.
- **The build terminal asks which fields to use.** Answer briefly, or "take the smallest set the fragment needs". If the
  decision file is missing, let the build terminal write it from the fragment first.
- **The assistant proposes a field that is not in the decision file.** Remove it. The decision file wins over the fragment
  and over the prompt; if they contradict each other, the assistant says so in one line and asks.
- **The scope file has other templates than the prompt names.** The names are fixed. Ask it to remove the others.
- **You do not understand a question.** Ask the assistant to explain the options in two sentences with an example from the
  page.
- **The assistant asks questions although the prompt said not to (step 9).** Answer "take your own recommendation for
  everything and carry on".
- **The assistant built everything twice.** A prompt was pasted twice or a step started again. Ask it to list what exists,
  remove the duplicates, and read the rest back.

---

## 4. Media and stylesheets

- **The upload says a medium already exists.** The starting project has it. Leave it; the six images are the only new ones.
- **The upload over REST fails.** Add the six images by drag and drop in the client, then run prompt B; it finds the media by
  file name.
- **The assistant uploads SVG files as PICTURE or tries to create a media folder.** Folders cannot be created over REST,
  upload flat; SVG files are FILE media. The REST skill says so.
- **The assistant cannot find a stylesheet or a media file.** Ask it to list the media of the project and look for the file
  name. If it is missing, add it from `design-system/` by drag and drop.
- **After prompt B a stylesheet is no longer a CSS file.** Ask the assistant to restore it as the prompt says; if that fails,
  add the original from `design-system/css/` by drag and drop and repeat prompt B for that one file.
- **The assistant also rewrote `extras.css`, `tailwind-theme.css` or the JavaScript.** They have no relative paths. Ask it to
  undo.
- **A re-uploaded stylesheet lost Parse file.** Switch it on in SiteArchitect (a setting of the medium in the media store);
  the ContentCreator and REST cannot.
- **The preview shows plain text, no fonts or colours.** A stylesheet still has relative paths, or Parse file is off on it.
  Back to step 4, prompt B, then reload the preview.
- **A logo or image is missing in the preview.** Ask which media uid the markup uses and whether it exists (list by file
  name). Never a file name in place of a uid.

---

## 5. Templates, pages and the preview

- **The page does not show up in the ContentCreator.** Ask the assistant to read the page and the page reference back and say
  where the reference sits in the site store. Do not create them again.
- **The logos are broken or the navigation is empty** after step 6. A global content page is missing or empty, or the logo
  uids do not exist. Read the global content pages back and compare the uids with the media list.
- **The preview reports errors in its log.** Paste the log to the build terminal: "this is the template error log, find the
  cause". That is a normal way to work.
- **No background image in the hero.** The image field is empty or the uid is wrong. Read the field back.
- **A mandatory field has no effect.** The rules were not written. "Write the rules for the mandatory fields and read them
  back."
- **The grid template cannot be saved.** The card template does not exist yet or has another name. The card comes first.
- **The content area refuses to save a section.** The restriction was set before the templates existed or lists the wrong
  ones; after step 9 it must also allow the new templates. Read the content area back.
- **Cards appear outside the grid.** A card was created on the page instead of inside the grid. Remove it, create it inside.
- **A card has no colour or icon.** The class `rr-line--<line>` is missing or the line value is wrong. Read the card's line
  field and its channel back.
- **The dialog has no icon.** The page script takes the icon from the card's line class, so the card needs the class too.
- **The filter hides everything or nothing.** The chip labels must be exactly the tags the page script knows: Draußen,
  Abends, Gruppen, Team. Compare the chips with `design-system/js/page.js`.
- **Hook and price both show on a card.** The channel must show one or the other. Check it against `decisions/card.md`.
- **A quote in a text breaks a card.** The data attributes are not escaped (a known limit of the example). Remove the quote.
- **The page prints `$CMS_` tags as text.** A tag the template language does not know, often a ternary: FirstSpirit has
  `if(cond, a, b)`, not `cond ? a : b`. Paste the line to the assistant; the `firstspirit-templating-reference` skill has the
  syntax.
- **Image fields are empty although the images were uploaded.** The sections were filled before the media existed. Run the
  fill prompt of that step again; it looks the uids up by file name.
- **A link field answers 400 on PATCH.** `CMS_INPUT_LINK` needs the language in the path and its combobox values as key and
  value; the `firstspirit-rest-api` skill has the shape per editor. Give the assistant the response text.
- **The sections are in the wrong order (step 9).** Ask whether the assistant can move sections over REST; if not, reorder
  them in the client.
- **A goal card has no icon (step 9).** The icon is a FILE medium (sparkle, search, ticket). Look the three up by file name
  and read the field back.
- **A field is missing after the forms were tidied (step 10).** "Compare the old and the new form of <template>, find the
  field that is gone and restore it with the same name and type." Then read the page back again.
- **A rule no longer works after the grouping.** Paste the message and ask the assistant to check that the rule's target
  still exists.
- **You do not know how to create a snippet.** ContentCreator: Template Development, Section templates, your template,
  Snippets. SiteArchitect: the Snippet tab of the template.
- **The page differs a lot from the reference (step 11).** Look at the order: foundation, hero, card, grid. Ask the assistant
  to compare the page with the package and list the differences.

---

## 6. Logs and feedback (step 12)

- **There is no `logs/session.log`.** The assistant did not log. The role prompt of step 3 asks for it; it is optional.
- **There is no `.firstspirit-feedback` folder or note.** `FIRSTSPIRIT_FEEDBACK` was not set before the assistant started,
  the session used no toolkit skill, or your assistant's hooks do not write it (built for Claude Code; Cursor, Gemini CLI and
  Windows may not). Write a short note by hand: what happened, what you expected.
- **You are not sure whether something identifies you.** Take it out, or do not share that log. Sharing is optional.
- **The assistant printed a secret.** Change the password. The assistant must give line numbers only.

---

## 7. Headless (Guide B)

- **401 from the delivery layer.** The key is wrong, or the wrong kind, or the quotes in the file were lost. Use the read key
  of the matching state, with single quotes.
- **404 from the delivery layer.** The address is wrong. The collection name ends in `.preview.content` for preview and
  `.release.content` for release, and holds your project's id.
- **200 but no documents.** Your content has not reached the delivery layer yet. ServerManager, your project, Schedules: run
  the CaaS Connect total sync for PREVIEW (and RELEASE for the release collection), then ask again.
- **A key or password was printed.** Replace the key. The assistant must show names only.
- **The app shows no content or an error.** Paste the error text into the same session (never a key). Typical: a wrong
  address, the release key used for preview, an empty collection.
- **The preview shows the app, but nothing gets a frame or an edit button.** Open the browser console of the preview. If
  live.js answers 401, `FIRSTSPIRIT_PREVIEW_HOST` points at the CaaS address instead of the FirstSpirit server: set it to the
  REST address without `/rest/v1`, restart the app.
- **No edit buttons appear after step 4.** Paste: "No edit buttons show in the ContentCreator preview. Check that live.js
  loads from the preview host, that the preview ids are on the elements, and read the browser console."
- **The ContentCreator preview stays empty.** Check the external preview URL of the project and that you are in your own
  project. Mixed-content warnings in the console are harmless.
- **The agent has stopped or waits.** Tell it to continue with the next small step and name the result you expect.
- **The agent wants to change the project.** Say no in the headless terminal. Ask it to write the change down; do it in the
  project terminal.

---

## 8. The pitch (Guide C)

- **The section holds YOUR ANSWER 1 or another placeholder.** The prompt was pasted without your text. Write the agency name,
  the intro and the five answers, then say: "Replace the placeholder texts in the pitch section with these, nothing else."
- **The pitch intro says "Replace this skeleton with your pitch".** That is the skeleton text from `pitch.json`: the prompt
  had no intro line. Say: "Set the intro of the pitch section to: ..." with your sentence.
- **The pitch looks unstyled.** `pitch.css` is not on the page. Say: "Upload design-system/css/pitch.css as a medium and link
  it from the page template after the design-system stylesheet, then read back the page head."
- **The assistant cannot find `pitch.html`, `pitch.css` or `pitch.json`.** They are in `design-system/fragments`, `css` and
  `content` of this repository since the guides moved in; update your clone.
- **The test user cannot see the project, or cannot edit in it.** The group is not in the project or has no rights on the
  stores. `scripts/project-rights.py verify --group "<name>"` shows what it has; `apply` gives the editor rights.

---

## 9. When nothing here matches

Ask the build terminal for the last request, its status code and the response text, and give it the error with the first
prompt of section 1. If it is a limit of the REST API, the assistant should say so and hand that step over to you in the
client; the REST skill knows what the API cannot do. Write what blocked you into `STATE.md` under Open, and if it took long,
into an issue of this repository: that list is the most useful feedback it can get.
