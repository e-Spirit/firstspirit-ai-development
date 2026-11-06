# The starting project, as an export

This folder is the RheinRausch starting project as fs-cli (FSDevTools) exports it: the project a person builds in with the
assistant, before any template of the one-pager exists. Import it into your own development server and you have the exact
starting state; the guides assume it. It is not the solution: that is a second export, kept apart (`AGENTS.md`, rule 7).

**What is in it.** Project properties (languages DE and EN, template sets, resolutions, conversion tables), an empty Content
Store, a Site Store and a Page Store with the `hello_world` page, a Template Store with the `hello_world` page template, the
technical templates, the format templates, the workflows (`release`, `delete`, `request_release`, `assign_task`, and
`release_with_ai_review` with its scripts, which need the FirstSpirit AI Suite and do nothing without it; they are part of the
project as the workshop had it) and the `beanshell_console` script, a Global Store with an empty global content area, and the
Media Store with the design system under `_assets/` (stylesheets, fonts, icons, logos, ribbons, stickers, the page script).
No users, no groups, no permissions, no schedules, no module configuration: the export was made with `--permissionMode NONE`
and the project-property allow-list `COMMON LANGUAGES TEMPLATE_SETS RESOLUTIONS`; `.FirstSpirit/`, fs-cli's bookkeeping with
the source server's name, is left out. The one user reference the export carried was removed by hand.

**How it was made.** fs-cli 4.8.9 against a FirstSpirit 2026.11 server (build 5.2.261216), 2026-11-06:

```bash
fs-cli.sh -h <host> -port 443 -c HTTPS -u <user> -pwd <password> -p "<project name>" -sd <this folder> \
  export --permissionMode NONE projectproperty:COMMON projectproperty:LANGUAGES projectproperty:TEMPLATE_SETS \
  projectproperty:RESOLUTIONS templatestore pagestore sitestore mediastore globalstore contentstore
```

**How to import it.** fs-cli needs the Access API jar of your server's build in its `lib/` and Java 21; the
`firstspirit-external-sync-export` skill of the toolkit explains the setup and the traps. Create an empty project on your
development server first (or let the import create it), then:

```bash
fs-cli.sh -h <host> -port 443 -c HTTPS -u <user> -pwd <password> -p "<project name>" -sd <this folder> \
  import -lm *:CREATE_NEW -i "RheinRausch starting project"
```

The import carries no rights, so the first write over REST answers 403 until the group that builds has them:
`scripts/project-rights.py` in the root of this repository sets them (README, quick start). Then `scripts/check-connection.py`
with your connection file, and the preview of the `hello_world` page in the ContentCreator shows the project is there.

Import was not re-tested on a second server after this export was cut; if yours fails, the message and the fix are in the
skill's troubleshooting page, and an issue here is welcome.

**Licences.** The same as the rest of the example (`../LICENSES.md`): the design-system files in the Media Store under their
rows there, everything else in this folder CC0 1.0.
