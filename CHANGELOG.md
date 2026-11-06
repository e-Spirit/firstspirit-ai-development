# Changelog

The version is also in `skills.lock` (`# version:`); the two are kept equal.

## Unreleased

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
- `examples/rheinrausch/GUIDE-A.md`: the guided steps of the DevCon 2026 workshop as a self-paced guide (nine steps, the prompts
  to paste, what to see after each, the if-stuck lists from the day), without the workshop plumbing: no unlock codes, timings
  or facilitator; the start is the import of `project-export/`, the group, the project apps and `scripts/project-rights.py`;
  the connect step uses the REST skill's shipped client (toolkit 0.8.2); the solution is opened only in the last step. Linked
  from the README quick start and the example's `AGENTS.md`. Read-only dry run against the imported starting project the same
  day: templates, page reference, media uids, Parse file flags, stylesheet imports and the content files checked; three claims
  corrected. Not yet walked through with an assistant.
- `examples/rheinrausch/WHEN-STUCK.md`: the if-stuck answers of the guide sorted by symptom (connection and rights, the two
  terminals, media and stylesheets, templates and preview), with the three prompts that fix most of it.
- `scripts/build-guide-html.py` and the `.html` twins of both files: one drop-down per section, a Copy button on every prompt
  and command, the example's design system linked, a done checkbox per step in the browser's storage, `?open=all`. The
  Markdown is the source; gate G6 fails when a twin is stale. Checked in a browser on the local file set.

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
