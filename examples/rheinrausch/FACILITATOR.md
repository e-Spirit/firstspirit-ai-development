# Running the guides with a group

For the person who stands in front of a room, a team or a training group and takes them through Guide A, and perhaps B and C.
The guides are written for a reader alone; this page adds what a room needs: the rhythm, what to say per step, what to watch
for, and what to prepare. It comes from a workshop with about forty people in November 2026 and keeps only what applies
outside that room.

## Why the guides are built this way

| What | Why |
|---|---|
| The assistant creates everything over REST and hands over only what REST cannot do (snippets, media folders) | The room sees the API's reach and its limits on the same page |
| The rules live in the two `AGENTS.md` files; the prompts stay short | The prompts show how to ask; the rules keep every assistant inside the lines |
| Two terminals from step 4: Build and Design, each with a role prompt once; decision files are the hand-over between them | Nobody waits for a build; the person decides the next template while the last one is created |
| Fixed template names, eight in the scope of Guide A | Prompts, fragments and the solution agree; a room can compare results |
| Pre-cut fragments instead of the whole reference page | The assistant re-read a long page in every step |
| The starting project already holds the design files except the six images | Folder upload is not possible over REST; the images are enough to show the media step |
| Exceptions live in `WHEN-STUCK.md`, not in the guide | People who are stuck read a symptom list; people who are not do not read exceptions |

## The rhythm of a step

| | |
|---|---|
| **Say** | One or two sentences: what we do and why. The lines below. |
| **Demo** | You do it live, the prompt on screen, from the HTML twin of the guide. |
| **Wait** | The room runs it. Helpers walk. You do not talk. |
| **Check** | A visible result everyone confirms: the guide's "Done when". A hand up, or a helper nods. |

Default pace: 3 minutes demo, 10 minutes room, 1 minute check. The time line of each step is the plan; the measured numbers in
it tell you where the room will be slower than you.

Rules for the presenter: never fix the assistant's output with your hands on the projector, re-prompt, the room is learning to
steer. When your result differs from someone else's, say so and carry on; that is normal. If your demo fails, say so, read the
error aloud and re-prompt; a failed demo teaches more than a perfect one. The prompts are English; people may talk to their
assistant in any language. Never show a password or open the connection file on the projector.

## Before the session

Setup is the step where rooms lose people: at the workshop the first three steps took an hour against the planned 30 minutes,
and every cause was a setup fault. So:

- Steps 1 to 3 of Guide A are homework, with `START-HERE.md` and `scripts/check-prerequisites.sh`. Begin the session with a
  show of hands on the "Done when" of step 3; a helper takes those who are not there while the room starts step 4.
- Every participant needs a project to write to. Import `project-export/` once per person or team and set the rights with
  `scripts/project-rights.py` (its README has the order: group, project apps, rights); a fresh project without the rights
  answers 403 on the first global content page in step 6. Keep one spare project for a catch-up.
- Projector: terminal at 18 pt, browser at 125 %. Four windows in this order: the guide's HTML twin and the reference page,
  the terminal with the assistant started in `examples/rheinrausch`, the ContentCreator of your project, the ServerManager.
- Your own machine passes `scripts/check-prerequisites.sh`, `scripts/check-skills.py` and `scripts/check-connection.py`.
- A timer the room can see. The stop lines after steps 5 and 7 are where you end a slot that runs out.
- Headless participants (Guide B) need a server with CaaS Connect and the Navigation Service; check that before you announce it.

## Per step: say, check, watch for

The "Done when" of each step is the check; this table has the opening line and what went wrong in the room.

| Step | Say | Watch for |
|---|---|---|
| 1 | "Everything you need is in one repository: the rules your assistant reads, the brief, the design system. Clone it, switch on the secret scan, start your assistant in the example folder." | An assistant started in the repository root: it does not know the example's `AGENTS.md`. A skill reported missing although installed: the install location of the assistant is not one the check knows. |
| 2 | "Your password lives in one file that Git ignores and the assistant never reads; a script checks it and prints the project name, never a value." | A wrong project id: the check prints someone else's project. Placeholders left in angle brackets. A comment behind a value. A `$` in the password without single quotes. The file in the wrong folder. |
| 3 | "First your assistant learns its job: this is your Build terminal. Then the first read, the first write, and the file it uses to remember where you are." | 401 from lost quotes. The assistant offers to put the password into the shell profile: decline. 403 or 404: check the id first. The rules make it run the connection check before the first write and ask for the project name; that is intended. |
| 4 | "The design files are already in your project. You add six images and the assistant makes the stylesheets use the project's media. While it uploads, open your second terminal, the Design terminal: it never builds, it decides, starting with the page template." | A stylesheet that is no longer a CSS file after the rewrite (the prompt checks and restores). Media moved or renamed: the prompts look files up by file name. Upload fails: the images go in by drag and drop. Two terminals confuse the order inside the step: say that the order across lanes does not matter. |
| 5 | "Three prompts in Build give you a first page that looks like the reference: template, page, markup. Do not watch them run: in Design you get the scope, 25 lines and two questions." | The scope prompt pasted into Build. More templates than the scope. A page that does not show in the ContentCreator: the page reference is missing, read back, do not create again. |
| 6 | "Some things are the same on every page; they live in one place. The link template comes first because the next template points at it. While it builds, you decide the hero next door." | An `rr_` prefix on a created template, page or section: the media keep it, nothing else does. Empty header or footer: the global content page is missing or its media uids are wrong; paste the template log to the assistant. 409 "already exists": the project was not reset or two sessions built the same objects. 403 here: the rights of the Global Store. |
| 7 | "A section is a reusable block with a form. The hero has the fields you just decided. Meanwhile: decide the card and the grid." | Empty image fields because the images were uploaded after the section: re-run the fill prompt. |
| 8 | "The card repeats, the grid holds the cards. The card has to exist before the grid can list it, so we build from the inside out. A card is one choice: its line. The line fixes colour, icon and filter." | 429: six cards are many requests; the role prompt waits once, then the recovery prompt in `WHEN-STUCK.md` lists what exists and creates the rest. A grid that cannot be saved (card missing). A card without colour (`rr-line--<line>` missing). Chip labels that are not the five of `site.json`. |
| 9 | Only to those who do it: "Until now you decided and the assistant built. Now it decides, builds and fills three sections in one go, and you review afterwards. Notice what you lose and what you gain." | The content area restriction from step 8 refusing the new sections (the prompt says to allow them). Section order. |
| 10 | "A template that works is not a template an editor likes. Group and order the forms without losing a field. The one thing REST cannot create, snippets, you add by hand." | A field lost in the regrouping: the prompt reads back every form. A rule whose target moved. |
| 11 | "Fill what is still empty and release, so the page exists outside the preview. Then compare with the reference, read the log with your assistant, write down what blocked you." | A release refused by a rule: the assistant names the field; fill it, do not drop the rule. The ternary: a page that prints `$CMS_` tags, `if(cond, a, b)` fixes it. |
| 12 | Point at it; do not spend room time on it. | |

A talk track worth two minutes, best at the end of step 5 when the first page is on screen: the assistant rewrote about fourteen
paths in three stylesheets in two minutes, ten minutes of clicking by hand; folders and the "Parse file" flag stayed client
steps, REST is beta and that is what is true today; an assistant moving files is the most expensive way to move files, a
script does the upload for nothing, the assistant is worth it where judgement is needed. Ask the room where they would use
the assistant, where a script, where the client.

## Questions the room asks

- **What is a skill?** A packaged set of instructions the assistant loads when the task matches; the toolkit's skills hold
  FirstSpirit facts, API names and traps so the assistant does not guess.
- **The assistant gave a different answer than my neighbour.** Normal. Compare the result with the reference page, not the
  answers with each other.
- **It invented a method or a REST path.** It happens; the skills reduce it, they do not remove it. Ask it to check the skill, or
  paste the error back. That is feedback for the toolkit; the issue forms take it.
- **It wants datasets or a table template.** Steer it back to sections. The REST API does not write datasets yet, and the guide
  uses sections for that reason. Say openly that data would be the better model for repeated content like the cards; it is a
  fair point for a pitch.
- **Which model?** Whatever the assistant defaults to. No recommendation.
- **Is my content sent anywhere?** To the AI provider the person chose, as always. Nothing here collects it. No real customer
  data, everything in the example is fictional.
- **Can I change the colours, the language, the images?** Yes. The name, the tagline and the feeling are fixed; the page is in
  German because RheinRausch is a Cologne company.
- **When does X ship, what does it cost, can we use it for our customer?** Not for this room: no dates, no prices; the skills are
  public, a customer project is a conversation with the FirstSpirit contact first. Write the question down.
- **If you do not know:** say so, write it down, move on. Never invent a feature, a date or a promise.

## The close

- Say: "That is the Must tier. A page with content, not HTML. The decision files are your hand-over to the next session: with
  them a page replays in minutes, without them in hours."
- Collect hands: who reached the stop line after step 5, after step 7, who released in step 11.
- Ask for the three things that blocked each person or took longest, and point at the session-report issue form; the logs of
  step 12 are optional.
- Guide B and C are for a second session, or for those who go on alone; say that Guide B needs the CaaS modules and that
  Guide C is open-ended.

## What to record for the next run

Actual minutes per step for the presenter and for a first-timer, against the time line of the step. The prompt that worked and
the one that did not, with the output. Every click in the client the guide does not describe. Every place the assistant went to
datasets, invented a template tag or wrote where it should have read. What you would cut. The numbers in the guides are the
workshop's; yours replace them.
