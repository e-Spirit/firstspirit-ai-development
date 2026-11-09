# Guide B: the same page, headless

Four steps, about an hour of your own time; the assistant works longer. The times are the workshop's plan; nobody ran this
part there, so treat them as estimates. Your page from Guide A becomes a small web app (PWA)
that reads the content from the delivery layer and is still edited in the ContentCreator preview. Most of it is the agent's
work: you connect it and let it build while you do something else.

What you need. The project from Guide A with the page built, on a server with CaaS Connect and the Navigation Service (the
FirstSpirit Cloud has both; a self-hosted server needs the modules and a CaaS platform). Without them this guide does not
apply; the `firstspirit-headless` skill of the toolkit explains the stack. Node.js for the app.

Two lanes. **Headless**: a new terminal in `examples/rheinrausch`; it builds the app and never writes to your project.
**Project**: Guide A's design terminal, now with the connection; it reads and, if a template must change, changes your project.
**By hand**: the ServerManager and your browser. When something fails, `WHEN-STUCK.md` has a headless section.

Prefer a page? `GUIDE-B.html` next to this file is the same text with one drop-down per step.

---

## 1. Where did we stop?

**Time.** About 5 minutes.

**Goal.** You know where your project stands after Guide A.

1. **Project.** Paste the prompt in Guide A's design terminal; it gives it its new job.
   > From today this terminal is my PROJECT terminal: it reads and changes my FirstSpirit project over REST with the
   > FirstSpirit REST API skill and the connection file that `python3 ../../scripts/check-connection.py --path` names (it
   > prints a path, never a value), builds from the files in decisions/, and keeps the earlier rules otherwise: log every step
   > with `python3 ../../scripts/runlog.py` (start, end, error). Never print the password.
   >
   > First: read STATE.md in examples/rheinrausch/ and its decisions/ folder. Then check my project over REST, read only: the
   > templates, the page Home and its sections. Tell me in a short list what exists, what is missing compared with STATE.md,
   > and what you would fix first. Change nothing yet.

   *See:* what exists in your project and what from Guide A is missing.

**Done when** you know whether your page and templates are in place. Restore what is missing before you go on.

---

## 2. Connect the headless side

**Time.** About 10 minutes by hand, plus the sync if the project was never synced.

**Goal.** Your connection file also holds the delivery-layer addresses and keys, and a read-only request to your preview
content works.

1. **By hand.** ServerManager, your project, Project components: add "CaaS Connect Project App", then Configure. Tab
   Endpoints, "CaaS REST API": the Preview Collection and the Release Collection each have a Copy button. Tab API Keys: under
   "Access to preview state" the key "REST API Collection read", under "Access to release state" the key "REST API Collection
   read". Take the read keys, one per state, never the read/write keys: a frontend only reads. Then add the project component
   "Navigation Project Configuration": Navigation URL (Preview) and Navigation URL (Release), each with a Copy button.
2. **By hand.** Add the lines to your connection file and fill them in. Keep the single quotes. The last one is the FirstSpirit
   server itself, the address of your REST connection without `/rest/v1`: the editing script (live.js) is served by it, not by
   the CaaS.
   ```bash
   cat >> "$(python3 ~/firstspirit-ai-development/scripts/check-connection.py --path)" <<'EOF'
   CAAS_URL_PREVIEW='[CaaS address, preview collection]'
   CAAS_API_KEY_PREVIEW='[key: REST API Collection read, preview]'
   CAAS_URL_RELEASE='[CaaS address, release collection]'
   CAAS_API_KEY_RELEASE='[key: REST API Collection read, release]'
   CAAS_NAV_URL_PREVIEW='[Navigation Service address, preview]'
   CAAS_NAV_URL_RELEASE='[Navigation Service address, release]'
   FIRSTSPIRIT_PREVIEW_HOST='[the FirstSpirit server, for example https://server.example]'
   EOF
   ```
3. **By hand.** If the project has never been synced to the delivery layer: ServerManager, your project, Schedules: run "CaaS
   Connect - Total Sync (slow, sends all data) - PREVIEW" and the same for RELEASE once. After that every save reaches the
   preview collection by itself.
4. **Headless.** Open a new terminal in `examples/rheinrausch`, start your assistant, paste the role prompt.
   > This terminal is my HEADLESS terminal. You build a web app that reads my FirstSpirit project from the delivery layer,
   > with the firstspirit-headless skill; you never write to the FirstSpirit project. Log every step with
   > `python3 ../../scripts/runlog.py` (start, end, error), as AGENTS.md says. The connection file is the one that
   > `python3 ../../scripts/check-connection.py --path` names (it prints a path, never a value); never print a key or the
   > password. My project terminal is another session: it changed the project and wrote STATE.md and decisions/ in
   > examples/rheinrausch/; read those before you assume what my templates look like. Default stack: Next.js with the
   > official client library, a new folder next to my clone. If I name another framework or language here, use that instead:
   > [optional: your preferred stack]. Confirm your role in two lines and wait.

5. **Headless.** The check, no values shown.
   > Use the firstspirit-headless skill. My connection file is the one that `python3 ../../scripts/check-connection.py
   > --path` names. Do not print any value from it and never print a key or a password. Tell me for each of CAAS_URL_PREVIEW,
   > CAAS_API_KEY_PREVIEW, CAAS_NAV_URL_PREVIEW, CAAS_URL_RELEASE, CAAS_API_KEY_RELEASE, CAAS_NAV_URL_RELEASE and
   > FIRSTSPIRIT_PREVIEW_HOST: set, empty, still a placeholder in square brackets, or missing from the file. Then make one
   > read-only request to the preview content (CAAS_URL_PREVIEW with the preview key as a Bearer token, page size 1) and tell
   > me the HTTP status and how many documents came back. Change nothing. If it fails, give me the status code and the most
   > likely cause.

   *See:* each variable named as set, empty, placeholder or missing, no value printed; a 200 with at least one document.

**Done when** all variables are set, the request answers 200 with documents, and no key was printed.

---

## 3. A basic PWA, and the preview in your project

**Time.** About 20 minutes of your own time. The assistant's first app takes 10 to 20 on top.

**Goal.** A basic web app on your machine shows your page from the delivery layer, and your project's preview shows that app.

1. **Headless.** The app goes into a new folder next to your clone, not inside it, so no key ends up in the repository. The
   prompts assume Next.js with the official client library; another stack works, but then you adjust the prompts yourself.
   > Use the firstspirit-headless skill: read references/fsxa-api.md and references/preview-and-editing.md. Create a basic
   > PWA with Next.js (App Router) in a new folder next to my clone of the repository, not inside it. It reads the page Home
   > of my project in preview mode from the delivery layer, through the Navigation Service and the official client fsxa-api,
   > with the key only on the server. Show the page content (hero, grid, cards) as plain, unstyled markup. Create the app's
   > .env.local from my connection file (the one that `python3 ../../scripts/check-connection.py --path` names) without
   > printing any value; the file must be git-ignored. No editing yet and no live.js yet. Do not write anything to the
   > FirstSpirit project. Run the app on http://localhost:3000, read it back with a request, and tell me what it shows and in
   > which folder it lives. Never print a key or the password.

   *See:* the app running on port 3000 and the folder it lives in; in the browser your page content, plain and unstyled.
2. **By hand.** Point the preview of your project at the app: ServerManager, your project, Project settings, ContentCreator,
   field "External preview URL": `http://localhost:3000`. A ContentCreator on a Cloud server shows a preview on localhost.
3. **By hand.** Open your page in the ContentCreator preview. Change a text in the form, save, look at the preview.
   *See:* the app in the preview, and the change in it.

**Done when** your ContentCreator preview shows the app with your content, and a change in the form changes what you see. Keep a
screenshot or the localhost address: nothing of this part is in the project itself.

---

## 4. Let the agent build it, then leave it

**Time.** 5 minutes to start it; then 30 to 60 minutes of the assistant's time while you do something else.

**Goal.** The agent rebuilds your page as a PWA and adds editing in the preview. You do something else meanwhile.

1. **Headless.** The prompt is long on purpose: the agent works in small steps and keeps going on its own. Built your page
   differently (other template names, header and footer still in the page)? Say so in one line before the prompt, or let its
   first step find it in `STATE.md`.
   > You work in examples/rheinrausch/ of the repository; paths like design-system/ and decisions/ are relative to it. Use
   > the firstspirit-headless skill (references/fsxa-api.md, references/preview-and-editing.md). Build my PWA out so that it
   > looks like the HTML page of the design system: design-system/reference/index.html is the visual target; use the
   > stylesheets and the page script of the design system from the project's media or from design-system/. First read
   > STATE.md and decisions/: my templates may differ from the names here, follow what exists. Render the sections of Home
   > (hero, the experience grid with its cards, the filter and the detail dialog, and whatever else the page has) from the
   > content in the preview collection. Header and footer are global content pages and not part of the Home document: read
   > them from the delivery layer as their own documents; if that is not possible, build them from
   > design-system/content/site.json and tell me. Then add editing in the ContentCreator preview: load live.js from
   > FIRSTSPIRIT_PREVIEW_HOST only in preview mode, never in release mode; mark sections and fields with data-preview-id;
   > handle content changes and re-render with TPP_SNAP. Work in small steps. After each step check the result in the
   > running app, say in one line what you verified, and carry on without asking me unless you are blocked. Do not write to
   > the FirstSpirit project; if a template change would help, tell me what and why. Keep a short log of what you did and
   > what failed in a file in the app folder. Never print a key or the password.

2. **By hand.** Come back every ten minutes or so, look at the preview, and paste what you see or the error text into the
   same session. The agent only reads your project: if it says a template needs to change, do that in the project terminal.
   *See:* over time, the PWA looks like the reference page (hero, six cards, filter, dialog); in the ContentCreator preview an
   element has edit buttons, a click opens the form, a change appears in the app.

**Done when** the PWA in the preview looks like the HTML page and you can edit an element from the preview. Partial is fine.

---

## What you have now

The same content twice: rendered by FirstSpirit, and read by an app of your own from the delivery layer, with editing in the
preview in both. The headless skill of the toolkit holds the stack's reference (CaaS, Navigation Service, the client library,
live.js and TPP_SNAP); the app is yours to take further. `GUIDE-C.md` adds your own section to the page; the app renders it
once you tell the headless terminal that it exists.
