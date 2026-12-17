# Changelog

The version is also in `skills.lock` (`# version:`); the two are kept equal.

## Unreleased

- The password need not be in the connection file: `FS_PASSWORD_SOURCE='keychain:NAME'` names an entry of the system's password
  store (macOS Keychain, or the Secret Service through `secret-tool` on Linux; not on Windows). `scripts/check-connection.py` and
  `scripts/project-rights.py` read it; `connection.env.example` says how to store the entry; `AGENTS.md` and the deny rules in
  `.claude/settings.json` keep the assistant from running the lookup itself. The store protects the password at rest, not from a
  process the person lets run. The REST client of the toolkit reads the same key from the release after 0.10.0.
- `scripts/fs-connection.sh`: the connection reader of the FirstSpirit AI Toolkit, the same file byte for byte. `check-connection.py`
  and `project-rights.py` take the connection from it and no longer parse the file or ask the password store themselves, so the
  format and the password handling are the toolkit's. It needs bash. `read_file` stays as a lint (a comment after a value). Do not
  edit the file here: it changes in the toolkit and is copied. Tested with the real reader and a stand-in for the store command
  (unit tests, on macOS; the Linux branch runs in CI with the same stand-in), and once on macOS with a throwaway keychain entry.

## 0.3.0 — 2026-12-01

- `scripts/project-rights.py` with `scripts/project-rights.policy.json`: gives one group the rights it needs to build in a project
  imported from an export made without permissions (plan, apply with read-back, verify), through the permissions tool of the
  `firstspirit-configuration` skill, which `skills.lock` now expects. First run on 2026-11-06 against the two DevCon 2026 projects
  on a development server: nine changes each, verified.
- `AGENTS.md` rule 7 and rule 8 of the example: a solution project or export next to the brief is opened only when the person
  asks for the comparison in that session; the guide teaches by building.
- README: the rights step in the quick start, the solution sentence, the table rows.
- `examples/rheinrausch/project-export/`: the starting project as an fs-cli export (4.8.9, FirstSpirit 2026.11, `--permissionMode
  NONE`, property allow-list, no `.FirstSpirit/`), with a README on what it holds and how to import it. The licence file gets its row. Import
  checked the same day into a new project: counts, a channel source and the media uids read back equal.
- `examples/rheinrausch/GUIDE-A.md`: the guided page of the DevCon 2026 workshop (its current twelve steps) as a self-paced
  guide. Each step is a goal, a few numbered tasks marked Build, Design or By hand with the prompt to paste and a "See" line,
  and a "Done when". Steps 9 (the rest of the page, the assistant decides), 10 (forms and snippets) and 12 (share your logs)
  are optional. No workshop plumbing: the start is the import of `project-export/`, the group, the project apps and
  `scripts/project-rights.py`; the connect step uses the REST skill's shipped client (`scripts/fs-rest.sh`, in the toolkit since 0.9.0); the solution is opened
  only in step 11. Checked read-only against the imported starting project. Not yet walked through with an assistant.
- `examples/rheinrausch/GUIDE-B.md`: the headless part of the workshop's second day (connect CaaS and the Navigation Service,
  a basic PWA, the preview on it, the agent builds it out with editing). Needs a server with CaaS Connect; not run here. The
  second day's pitch part is `GUIDE-C.md` ("making it yours", as the guides plan of 2026-11-04 names it): the pitch section
  from a decision file with the person's own text, the review as the prospect, access for a reader group with
  `scripts/project-rights.py`. Its handout files come from the workshop repository's main branch into the design system:
  `fragments/pitch.html`, `css/pitch.css`, `content/pitch.json` (a row in the fragments README).
- `examples/rheinrausch/START-HERE.md`: the start page of the example. The idea in four lines, the three guides with what each
  builds, teaches, needs and takes, the prerequisites with the check for each, how the guides are written, what was tested at
  the workshop and what not. `scripts/check-prerequisites.sh` (from the workshop's download, event lines removed, python3
  added) checks the machine. Every step of the three guides carries a `**Time.**` line: the workshop's planned minutes, what it
  measured where it measured (steps 1 to 5 of Guide A), a range for a first time; Guides B and C say that nobody ran them under
  measurement. The HTML twins show the first sentence as a badge in the step header. The "while it runs" reading tasks of the
  workshop page are back as one line per step, and the handover of the workshop repository (2026-11-09) left three
  corrections in Guide A (setup is its own session, the order inside a step does not matter across lanes, step 11 names the
  session-report form) and one in Guide B (keep a screenshot: the project holds nothing of the headless part).
- `examples/rheinrausch/FACILITATOR.md`: for whoever runs the guides with a group, from the workshop's facilitator script
  and FAQ with the event removed: why the guides are built this way, the rhythm of a step (say, demo, wait, check) and the
  presenter rules, what to prepare (setup as homework, a project per person with the rights, the projector), per step the
  opening line and what went wrong in the room, the questions a room asks, the close, what to record. HTML twin, gate G6.
- `examples/rheinrausch/solution/`: the decision files and the thirteen templates (form, channel source, rules; the three
  rewritten stylesheets) of the run of 2026-11-04, with a README on what it is, what was not checked and how to start Guide B
  or C from it. Rule 8 of the example's `AGENTS.md`, step 11 of Guide A, the start page and the README name the folder.
  `BRIEF.md` gets Part 2, the pitch, back: the five questions and the clickable proof, pointing at Guide C. The licence file
  covers the guides and the solution.
- `examples/rheinrausch/WHEN-STUCK.md`: every "stuck" entry of both live pages, sorted by symptom (try this first, connection
  file, the two terminals, media, templates and preview, logs, headless, the pitch), with the prompts that fix most of it,
  plus the seeds of the guides plan (printed `$CMS_` tags, the approval nobody gives, empty image fields, the link PATCH 400)
  with the skill that owns the answer. The guides carry no stuck lists of their own any more.
- `scripts/build-guide-html.py` and the `.html` twins of the four files: one drop-down per step, tasks coloured by lane, a
  Copy button on every prompt and command, an "optional" badge, a done checkbox per step in the browser's storage,
  `?open=all`. The example's design system is linked, not copied. The Markdown is the source; gate G6 fails when a twin is
  stale; unit tests cover the parser and the rendering. Checked in a browser from a local server.

## 0.2.0 — 2026-11-04

Written against FirstSpirit AI Toolkit 0.8.0.

- `scripts/check-connection.py` warns when the connection file lies in a Git repository that does not ignore it, or is already
  tracked there (a DevCon 2026 lesson: a participant's project repository did not ignore `connection.env`, and it was committed).
  Silent when git is missing or the file is outside any repository.
- Safe mode and the scratch folder: `.claude/settings.json` allows the assistant to write under `tmp/` and run `python3 tmp/…`
  or `sh tmp/…` without asking, so helper scripts no longer wait for an approval nobody gives (a DevCon 2026 lesson); the
  README says what is open, what stays closed and the trade-off.
- README: a *Releases* section says what a release of this repository is (tag, GitHub pre-release, changelog section,
  `skills.lock` versions) and that it is released together with the toolkit for now.

## 0.1.0

First public version.

- Rules for an assistant in `AGENTS.md` (`CLAUDE.md`, `GEMINI.md` and `.github/copilot-instructions.md` point at it): skills own the
  facts, development projects only, read back after every write, the decide, build, read back, look, keep loop, evidence tags, the run log.
- Connection file (`connection.env.example`) and `scripts/check-connection.py`: lookup order (argument, `FS_CONNECTION_FILE`, repository
  root, home folder), placeholder and stage checks, `--path`, a GET on the project that shows its name and never a value.
- `skills.lock` and `scripts/check-skills.py`: a list of the FirstSpirit skills installed where Claude Code, GitHub Copilot, Codex,
  Gemini CLI and Cursor put them, each with the version from its stamp and its location, then the check of the skills and files this
  repository relies on; written against FirstSpirit AI Toolkit 0.7.0 (0.6.0 or newer is accepted), FirstSpirit REST API module 0.0.25-beta and
  FirstSpirit 5.2.261011.
- `scripts/runlog.py`: a redacted running log of a session, with `check` and `summary`.
- Guards: `scripts/secret-scan.py` as a pre-commit hook (`scripts/install-hooks.sh`) and in CI (`.github/workflows/gates.yml`, with
  shellcheck), `scripts/gates.sh`, Claude Code permission rules in `.claude/settings.json`, unit tests under `tests/`; a feedback
  issue form and a pull request template.
- Worked example `examples/rheinrausch/`: a fictitious Cologne adventure company with a brief, a design system (reference page, fragments,
  tokens, content, logos, icons, self-hosted fonts, AI-generated images; the design system made with Claude Design, the images with
  OpenAI) and an empty `decisions/` folder; CC0 except the fonts, with the AI provenance, in its `LICENSES.md`.
