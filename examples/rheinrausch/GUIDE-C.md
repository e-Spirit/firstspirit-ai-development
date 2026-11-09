# Guide C: making it yours

Three steps, about an hour, open-ended by design. The times are the workshop's plan; nobody reached this part there, so
treat them as estimates. RheinRausch is your prospect. Instead of a pitch deck you put your pitch into the page you
built in Guide A: one section that answers five questions, from what you understood to what makes you special, in your own
words. Then you make the project ready for someone who has never seen it, so they can try FirstSpirit themselves. Guide B
(headless) is not needed for this; if you built the app, it renders the new section too.

One lane for the assistant. **Project**: Guide A's build terminal, or the project terminal of Guide B; it reads and changes your
project over REST. **By hand**: the client and your browser. The pitch files are in the design system already:
`fragments/pitch.html` (the markup), `css/pitch.css` (its classes, not part of the day-1 stylesheets) and `content/pitch.json`
(the fixed texts and example answers from a fictitious agency). When something fails, `WHEN-STUCK.md`, section 8.

Prefer a page? `GUIDE-C.html` next to this file is the same text with one drop-down per step.

---

## 1. Plan the pitch section

**Time.** About 10 minutes.

**Goal.** A decision file for the pitch section: which fields are yours, which texts are fixed, and how its stylesheet reaches
the page.

1. **Project.** Read only. Read the table, answer the questions in one line, for example "1 a | 2 b | 3 a".
   > You work in examples/rheinrausch/ of the repository; paths like design-system/ and decisions/ are relative to it. Read
   > STATE.md and decisions/ first, then my page home and its templates over REST, read only. Then read
   > design-system/fragments/pitch.html (the markup of the new section), design-system/css/pitch.css (its classes) and
   > design-system/content/pitch.json (its texts). I want to add one section, pitch, to my page: my pitch to RheinRausch. It
   > holds a headline, my agency name, an intro, five questions each with a hint and my answer, a proof band with a button,
   > and a closing line with a button. The questions and hints are fixed texts of the section; the agency name, the five
   > answers and the closing are mine. Write decisions/pitch.md, at most 20 lines: a field table with name (st_ prefix),
   > editor type, mandatory yes or no, and where the content comes from; and one line on how pitch.css reaches the page
   > (upload it as a medium and link it from the page template after the design-system stylesheet, or say why not). Then ask
   > me at most three questions with lettered options and your recommendation first. Stop and wait. I will answer like "1 a
   > | 2 b | 3 a"; then update the file, change nothing else and add nothing. Do not build anything. Never print the password.

   *See:* `decisions/pitch.md` with the field table, the stylesheet line and at most three questions.

**Done when** `decisions/pitch.md` holds your answers and says which texts are fixed and which are yours.

---

## 2. Build the section with your pitch

**Time.** 20 to 40 minutes, most of it your own writing. The workshop planned 30 for the plan and the build together.

**Goal.** The pitch section is on your page with your own text, styled like the rest of the page.

1. **By hand.** Write your agency name, an intro of one or two sentences and your five answers, two or three sentences each, in
   German like the rest of the page. The example answers in `content/pitch.json` show the length and the tone; use them only
   if you want to see the section before you write your own. Say with the page, not with a slide, how your solution adds
   value, how easy FirstSpirit makes it and where AI helps.
2. **Project.** Put your text into the prompt where the capitals are, then paste it.
   > You work in examples/rheinrausch/ of the repository; paths like design-system/ and decisions/ are relative to it. Build
   > the section template pitch over REST from decisions/pitch.md and design-system/fragments/pitch.html: form (grouped and
   > ordered for an editor), channel source with the classes of pitch.css, the fixed questions and hints from
   > design-system/content/pitch.json and editorId on the section and its texts like the sections of Guide A, and rules.
   > Upload design-system/css/pitch.css as a medium and link it from the page template after the design-system stylesheet,
   > as decided in decisions/pitch.md. Then add a pitch section to my page home and fill it with the text below. Do not
   > invent claims, names or numbers: use only my text. Read back the template, the page and the stylesheet link.
   >
   > MY PITCH, one answer per line in the order of the five questions; keep each answer with its question:  
   > Agency: YOUR AGENCY NAME  
   > Intro, one or two sentences under the headline: YOUR INTRO TEXT  
   > 1 What did we understand: YOUR ANSWER 1  
   > 2 What would we build: YOUR ANSWER 2  
   > 3 Which technology and architecture: YOUR ANSWER 3  
   > 4 How would we approach the project: YOUR ANSWER 4  
   > 5 What makes our solution special: YOUR ANSWER 5
   >
   > Log every step with python3 ../../scripts/runlog.py (start, end, error), as AGENTS.md says. Follow the AGENTS.md of the
   > repository and the one in examples/rheinrausch/. Never print the password.

   *See:* the section template, the pitch on your page and the stylesheet link, read back.
3. **By hand.** Open the page in the ContentCreator preview. Edit an answer in the form and watch it follow. If you built the
   app of Guide B, tell the headless terminal that a new section template exists and ask it to render it.
   *See:* the pitch in the preview, styled like the rest of the page.

**Done when** your page has a pitch section with your own text, the section can be edited in the form, and you can say in one
sentence what makes your pitch different.

---

## 3. Ready for RheinRausch

**Time.** About 20 minutes plus the fixes you choose. Planned 20.

**Goal.** Someone who has never seen your project can open it, fill a form in it without asking you, and see a page with no
test leftovers.

1. **By hand.** Walk through your project as RheinRausch would. Open the form of each section in the ContentCreator: are the
   labels clear, are related fields grouped, does the page stay intact when an optional field is empty?
2. **Project.** The review, read only. Then choose which fixes to apply and say so in one line, for example "fix 1, 2 and 4".
   > Review my project as someone who sees it for the first time and has to edit it, read only over REST. For each template:
   > are the field labels clear, are related fields grouped, what is mandatory, what are the defaults, what happens when an
   > optional field is empty. Also: is there anything in the content that should not be shown to a customer (test text,
   > secrets, personal data), and does the page still render with empty optional fields. Give me a numbered table: finding,
   > severity (blocks / confuses / cosmetic) and the fix. Change nothing. Never print the password.

   *See:* a table of findings with severity and a fix each; after your chosen fixes, clear forms and a page that holds with
   empty optional fields.
3. **By hand.** Access for the prospect: a group of their own with editor rights, and a test user in it to try the forms
   yourself. In the ServerManager create the group and the user; then, from the repository root, the rights (this is the
   same script as after the import; `--reader` would give see-and-read only, an editor needs the default policy):
   ```bash
   scripts/project-rights.py apply --yes --group "RheinRausch Editors"
   ```
   Log in to the ContentCreator as the test user and fill a form. Never put a password into the page, a file in the
   repository or a chat.
4. **By hand.** Clean up: no test leftovers, no secrets in content, texts in the languages you decided in Guide A, the snippets
   from Guide A created if you got to them. If the project must survive the server, export it (ServerManager, your project,
   Export, or the fs-cli way in `project-export/README.md`).

**Done when** the test user can open your page in the ContentCreator and fill a form without asking you, and nothing on the
page is a leftover.

---

## Show it (optional)

Show it with a link if others can reach your solution, otherwise with screenshots or a short screen recording: the page, editing
in the preview, the hand-over. Before you share: no keys, passwords, personal data or real customer content on screen or in
the files. Not finished is fine: show what works and say what you would do next.

---

## What you have now

A page that sells your work instead of describing it, a project a stranger can edit, and the whole loop from Guide A applied to
something nobody wrote a decision file for before you did. From here the example is done; the next project is your own.
