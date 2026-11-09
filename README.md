# AI-assisted FirstSpirit template development

How to develop FirstSpirit templates with an AI assistant: you decide and review, the assistant builds over the FirstSpirit
REST API, using the skills of the [FirstSpirit AI Toolkit](https://github.com/e-Spirit/firstspirit-ai-toolkit). This repository is
the counterpart to the toolkit: the toolkit holds the knowledge (skills), this repository holds the way of working.

**Status: working draft.** It grows with what we learn.

## What you need

- A FirstSpirit **development** project with the REST API enabled, its project ID, and a login that may write in it. Never a
  production project, never one with customer data.
- An AI coding assistant with the toolkit installed: Claude Code, GitHub Copilot CLI, Codex, Gemini CLI or Cursor. The
  [toolkit README](https://github.com/e-Spirit/firstspirit-ai-toolkit#readme) has the full instructions; the short form:

  | Assistant | Install |
  |---|---|
  | Claude Code | `/plugin marketplace add e-Spirit/firstspirit-ai-toolkit` then `/plugin install firstspirit-ai-toolkit` |
  | GitHub Copilot CLI | `copilot plugin marketplace add e-Spirit/firstspirit-ai-toolkit` then `copilot plugin install firstspirit-ai-toolkit@firstspirit` |
  | Codex CLI | `codex plugin marketplace add https://github.com/e-Spirit/firstspirit-ai-toolkit` then `codex plugin add firstspirit-ai-toolkit@firstspirit` |
  | Gemini CLI | `gemini extensions install https://github.com/e-Spirit/firstspirit-ai-toolkit` (from a shell, not inside Gemini) |
  | Cursor | team marketplace import of `e-Spirit/firstspirit-ai-toolkit`, or a clone symlinked into `~/.cursor/plugins/local/` |
- `git`, `python3` (3.9 or newer; the scripts and the hooks use it), `curl` and `jq` (the REST skill uses them).
  On Windows, use Git Bash or WSL for the shell commands.

## Quick start

1. Clone this repository and, once per clone, install the hooks (a secret scan before every commit):
   ```bash
   scripts/install-hooks.sh
   ```
2. Copy `connection.env.example` to `connection.env` in the root of this repository (Git ignores it), or keep it anywhere and
   set `FS_CONNECTION_FILE` to its full path. Fill it in for your development project and check it. The check prints set or empty for each value, never the value, and shows the project name so you can confirm it:
   ```bash
   scripts/check-connection.py
   ```
   Several projects or servers: one file each, anywhere, and `FS_CONNECTION_FILE` or the path argument selects it.
3. No project yet? Import the example's starting project, `examples/rheinrausch/project-export/` (its README says how).
   A project imported from an export made without permissions (that one, a workshop project, or an export of your own with
   fs-cli's default) has groups without rights on the stores, and the first write answers 403. Give the group that builds what it
   needs (editor rights on the content stores, full rights on the Template Store and the Global Store, the release workflow):
   ```bash
   scripts/project-rights.py plan --group "Developers" --admin-group "ProjectAdmins"
   scripts/project-rights.py apply --yes --group "Developers" --admin-group "ProjectAdmins"
   scripts/project-rights.py verify --group "Developers" --admin-group "ProjectAdmins"
   ```
   It prints the project name first, changes only the groups you name, never `Everyone` or `Administrators`, and reads the rights
   back after the write. `--reader` gives a group see and read only (a base project that must stay as it is), `--no-workflows`
   leaves the workflow permissions alone. The work is done by the `firstspirit-configuration` skill of the toolkit, so it must be
   installed (step 4 shows it).
4. See which FirstSpirit skills are installed, with their version and where, and whether the ones this repository expects are
   among them. It looks where every assistant installs the toolkit; no toolkit checkout is needed:
   ```bash
   scripts/check-skills.py
   ```
5. Read [`examples/rheinrausch/START-HERE.md`](examples/rheinrausch/START-HERE.md): what the three guides teach, what each
   needs and how long it takes (`scripts/check-prerequisites.sh` checks the machine). Start your assistant in
   `examples/rheinrausch/` and tell it the path of the connection file. Read `BRIEF.md` yourself; it takes five minutes. Then
   follow [`GUIDE-A.md`](examples/rheinrausch/GUIDE-A.md): twelve steps, each with a time, a few tasks with the prompt to
   paste, what you should see and when you are done; three steps are optional.
   [`GUIDE-B.md`](examples/rheinrausch/GUIDE-B.md) takes the same project headless afterwards,
   [`GUIDE-C.md`](examples/rheinrausch/GUIDE-C.md) adds your own pitch section and hands the project over, and
   [`WHEN-STUCK.md`](examples/rheinrausch/WHEN-STUCK.md) has the symptoms and fixes for all three, and
   [`FACILITATOR.md`](examples/rheinrausch/FACILITATOR.md) is for whoever runs the guides with a group. Each has an `.html` twin next to
   it: the same text as a page with one drop-down per step and a Copy button on every prompt (open the file in a browser).
   Steps 6 and 7 below are what Guide A does. The solution of Guide A is in `examples/rheinrausch/solution/`; keep it closed: the assistant opens it only when
   you say so, at the end, to compare (`AGENTS.md`, rule 7).
6. Decide the first template with the assistant: it writes `decisions/<template>.md` from your answers (fields, editor types,
   mandatory flags). Then let it build that template, read it back, and look at the result in the preview. Repeat per template.
   The rules the assistant follows are in `AGENTS.md` (root and example); they are a good checklist for you as well.
7. At the end of a session the assistant updates `STATE.md` in the example folder (done, open, next) and the run log holds what
   took how long (`scripts/runlog.py summary`).

## What is here

| Path | What |
|---|---|
| `AGENTS.md` | The rules for an assistant (and a checklist for people). Codex and Cursor read it directly; `CLAUDE.md` (Claude Code), `GEMINI.md` (Gemini CLI) and `.github/copilot-instructions.md` (GitHub Copilot) point to it, so every assistant gets the same rules |
| `scripts/build-guide-html.py` | Builds the `.html` twin of a Markdown guide (one drop-down per section, Copy on every prompt, the example's design system). The Markdown is the source; gate G6 fails when a twin is stale |
| `connection.env.example` | The connection file for the assistant, without values. You copy it to `connection.env` in this repository's root (ignored by Git), or to a place named in `FS_CONNECTION_FILE` |
| `scripts/check-prerequisites.sh` | Checks the machine for the guides: git, python3, curl, jq, one AI assistant on PATH, Node.js for the headless guide, Java 21 for the fs-cli import. Reads versions, installs nothing |
| `scripts/check-connection.py` | Checks the connection file: readable by you only, complete, no placeholder, `FS_STAGE` is development, the project answers. Warns when the file lies in a Git repository that does not ignore it, or is already tracked there (the fix is one line in that repository's `.gitignore`). Prints no value |
| `skills.lock`, `scripts/check-skills.py` | The toolkit skills this repository expects, and a scan of what is installed: every FirstSpirit skill found where the assistants install the toolkit (Claude Code skills and plugin folders, Gemini CLI extensions, Cursor, Codex, Copilot), with the version from its stamp (a published skill carries `toolkit-version`, `source-commit` and `published` in its frontmatter), its location, and whether `skills.lock` names it. Then the check: a missing expected skill fails, an older one warns. `FS_SKILLS_PATH` narrows the search, for example to a toolkit checkout; `--lock` skips the list, `--all` lists every skill |
| `scripts/project-rights.py`, `scripts/project-rights.policy.json` | Gives one group the rights it needs to build in a project imported without permissions (plan, apply with read-back, verify), through the permissions tool of the `firstspirit-configuration` skill; the policy says which rights. Changes only the groups named on the command line |
| `scripts/runlog.py` | A redacted running log of a session (steps, seconds, errors and who handled them), local and ignored by Git. You can hand it in as feedback |
| `.claude/settings.json` | Permission rules for Claude Code: no reading of the connection file, no `git add -A`, no skipped hooks; helper scripts in `tmp/` may be written and run without asking (see [Safe mode and the scratch folder](#safe-mode-and-the-scratch-folder)). Only Claude Code enforces them; in the other assistants the same rules are text in `AGENTS.md`, and the pre-commit secret scan holds for all |
| `scripts/gates.sh`, `scripts/secret-scan.py`, `.githooks/`, `.github/workflows/gates.yml` | A secret scan before every commit (`scripts/install-hooks.sh`, once per clone) and in CI, the unit tests, the skills check, shellcheck over the shell scripts when it is installed (CI installs it) |
| `examples/rheinrausch/` | A worked example: a fictitious Cologne adventure company with a brief, a design system (look, content, markup fragments), the guides from the DevCon 2026 workshop (`GUIDE-A.md` the page, `GUIDE-B.md` headless, `GUIDE-C.md` your pitch and the hand-over, `WHEN-STUCK.md` the fixes by symptom; each with an `.html` twin for the browser), the starting project as an fs-cli export (`project-export/`, with its own README on importing it) and an empty `decisions/` folder you fill while you build. Everything in it is made up |
| `LICENSE`, `CODE_OF_CONDUCT.md` | MIT, as in the toolkit; Contributor Covenant. The example is CC0 and its fonts keep their licences: `examples/rheinrausch/LICENSES.md` |
| `CHANGELOG.md` | What each version holds; the version is also in `skills.lock` |
| `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md` | The issue forms (feedback, session report, question; skill problems go to the toolkit) and the checklist for a pull request |

The copies of what the assistant sent (`templates/<name>/` in the example folder) are yours: commit them on your own branch or
leave them out. `STATE.md` and the run log stay local.

## Safe mode and the scratch folder

Claude Code asks before it changes a file or runs a command; `.claude/settings.json` adds the rules of this repository. Nothing
in it widens what Claude Code allows by default except one thing: the scratch folder.

**What stays closed.** The `deny` rules: the assistant's file tools cannot read `connection.env` (here or in your home folder) or a
`.env`, Claude Code applies the same rule to the file commands it recognises in a shell command (`cat`, `head`, `sed`, a `< file`
redirect), `printenv` and `env` are refused, and so are `git add -A`, `git add .`, `git commit -a` and `--no-verify`. A deny rule
wins over every allow rule.

**What is open: `tmp/`.** The assistant writes helper scripts (a loop of REST calls, a comparison of two read-backs) and then waits
for an approval; in a session nobody watches, it waits for good. So `tmp/` in the folder you started the assistant in is the
scratch folder: the `allow` rules let it create and edit files there (`Edit(/tmp/**)`, anchored at that folder) and run a script
from there (`Bash(python3 tmp/*)`, `Bash(sh tmp/*)`, the command written exactly so, relative, without `./`) without asking. Git
ignores `tmp/` at any depth, so the folder never ends up in a commit. Anything else still asks: the same script started with
`./tmp/x.sh` or `cd tmp && …`, a `curl` outside a script, `rm`, `git`. Claude Code splits a command at `&&`, `;` and `|`, so
`python3 tmp/x.py && rm -rf …` is not covered by the rule either.

**The trade-off.** A script is a process that opens files itself, and the `Read` deny rules do not reach it: a script in `tmp/` can
read `connection.env`, and with the rule it runs without you seeing it first. That is how the REST calls get their credentials
anyway (the script reads the file), and it was true before as well, since an approval shows the command, not the script. What
holds it in place is the rule in `AGENTS.md` that the assistant never prints or copies the password, and the secret scan before
every commit. If that is too wide for your setup, remove the three `allow` lines: every script then asks once, as before. A run
with nobody at the keyboard also needs the REST calls inside the scripts in `tmp/`; a `curl` allow rule would open every host and
every payload, so there is none.

## Next to a FirstSpirit Cloud Git repository

A FirstSpirit Cloud project can be developed from a Git repository (`fs-project.yaml` at its root, the project exported into a
folder of it by the platform's plans, one branch per branch project). This repository is not copied into that one. Clone both
side by side: the Cloud repository is the mirror the pipeline writes and reads, this one is where you and the assistant work,
over REST, in the branch project. The Cloud repository's own `AGENTS.md` points here with the version of this repository and the toolkit version it
was written against. `skills.lock` carries this repository's version (`# version:`), the versions its rules were last
checked with (`# written-against:` toolkit, REST module, FirstSpirit) and the toolkit version it expects;
`scripts/check-skills.py` prints them and warns when the installed toolkit is older.

## Releases

A release is a tag `vX.Y.Z` on `main` with a GitHub release whose notes are the matching section of [`CHANGELOG.md`](CHANGELOG.md);
`skills.lock` carries the same version and the toolkit, REST module and FirstSpirit versions the rules were last checked with.
Releases are pre-releases while the toolkit skills they rely on are beta. For now the repository is released together with
the [FirstSpirit AI Toolkit](https://github.com/e-Spirit/firstspirit-ai-toolkit): one release per toolkit release, written
against that toolkit version. A Cloud Git repository's `AGENTS.md` pins the version it was set up with; read the changelog
before moving it to a newer one. Changes land between releases on `main` and under `## Unreleased` in the changelog.

## Licences and legal

- **Code and text of this repository** outside the example: MIT, as in the toolkit ([LICENSE](LICENSE)).
- **The example** `examples/rheinrausch/` except the fonts: CC0 1.0, we claim no rights in it. Its design system (everything in
  `design-system/` except fonts and images) was generated with Claude (Anthropic's Claude Design) from our brief and reviewed by a
  person; under Anthropic's terms the output belongs to the user. Use it as you like, with the example or on its own.
- **Fonts** in `examples/rheinrausch/design-system/fonts/` keep their own licences, shipped next to the files: Bricolage Grotesque and
  DM Sans under the SIL Open Font License 1.1, Yellowtail under the Apache License 2.0.
- **Images** in `examples/rheinrausch/design-system/assets/`: six JPEGs generated with OpenAI's image model for this example and
  reviewed by a person; under OpenAI's terms the output belongs to the user who generated it. CC0 1.0 as well. Details and the
  sources are in [`examples/rheinrausch/LICENSES.md`](examples/rheinrausch/LICENSES.md).

MIT © 2026 Crownpeak Technology GmbH. FirstSpirit is a product of Crownpeak Technology GmbH, a Rezolve Ai PLC company.
[Imprint](https://www.firstspirit.com/policies/imprint/) ·
[Legal](https://www.firstspirit.com/policies/legal/) ·
[Privacy policy](https://www.firstspirit.com/policies/privacy-policy/)

FirstSpirit is a trademark of Crownpeak Technology GmbH. Claude, GitHub Copilot, Codex, Gemini, Cursor and OpenAI are trademarks of
their respective owners; this repository is not affiliated with or endorsed by them.

## Feedback

Tell us what did not work or was confusing: open an issue in this repository (the feedback form asks where, what kind, what
happened). The run log (`scripts/runlog.py summary`) is redacted and safe to attach; a problem with a skill's content goes to
the [toolkit's issues](https://github.com/e-Spirit/firstspirit-ai-toolkit/issues).
