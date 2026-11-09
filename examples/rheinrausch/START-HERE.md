# Start here: the RheinRausch example

You build a page for a fictitious customer in a real FirstSpirit project, with an AI assistant and the FirstSpirit AI Toolkit.
This page says what the three guides teach, what you need and how long each part takes. The task itself is `BRIEF.md`, five
minutes to read.

## The idea in four lines

1. **RheinRausch** is a made-up Cologne adventure company. They want a website that makes people say "I need to do that."
2. **You are the agency** that wants to win the project.
3. You build the customer's page as a clickable demo, in your own FirstSpirit project, over the REST API, with an assistant.
4. The design, the content and a starting project are here. You bring the assistant and a development server.

## The three guides

| Guide | You build | You learn | Needs | Time |
|---|---|---|---|---|
| `GUIDE-A.md` the page | The RheinRausch one-pager: page template, shared header and footer, hero, the experience grid with its cards, released | The loop: decide in a file, let the assistant build over REST, read back, look, keep. Two terminals, one that builds and one that decides. What REST can do and what stays a client step | A development project, the toolkit, two terminals | About 2 hours of planned time, 3 to 4 the first time, in as many sessions as you like. Stop lines after steps 5 and 7 |
| `GUIDE-B.md` headless | A small web app that reads the same content from the delivery layer, shown and edited in the ContentCreator preview | How content leaves FirstSpirit (CaaS, Navigation Service), what a frontend needs, editing in the preview from outside | Guide A done; a server with CaaS Connect and the Navigation Service; Node.js | About 1 hour of your own time; the assistant works 30 to 60 minutes more on its own |
| `GUIDE-C.md` making it yours | One section with your own pitch to RheinRausch, and a project a stranger can edit | Adding something nobody decided for you: a decision file of your own, a section with your text, a review as the editor, access for a reader | Guide A done; Guide B optional | About 1 hour, open-ended by design |

Setup comes first and is its own session: installing the toolkit, cloning this repository, a project to write to and the
connection file, with the check green. Count 30 minutes with a project you already have, 60 to 90 when you import the
starting project and set its rights. Steps 1 to 3 of Guide A are that session.

Where the times come from: the minutes a workshop planned per step, and what it measured where it measured (the median over
about forty projects for the setup and the first two build steps). The ranges add room for a first time. Nobody ran Guide B
or C under measurement; their times are the workshop's plan. A test run adjusts them.

## What you need

| | What | Check |
|---|---|---|
| Required | A FirstSpirit **development** project with the REST API enabled, a login that may write in it, its project ID. Never production, never customer data. No project? Import `project-export/`, its README says how | `scripts/check-connection.py` |
| Required | An AI coding assistant with the toolkit installed: Claude Code, GitHub Copilot CLI, Codex, Gemini CLI or Cursor, with your own licence. The install lines are in the repository README under *What you need*; the toolkit README wins when they differ | `scripts/check-skills.py` |
| Required | `git`, `python3` 3.9 or newer, `curl`, `jq`. On Windows a bash-like shell (Git Bash or WSL) for the commands | `scripts/check-prerequisites.sh` |
| Guide B | Node.js, an active LTS release, with npm; a server with CaaS Connect and the Navigation Service (the FirstSpirit Cloud has both) | the same script |
| Import of the starting project | Java 21 or newer and fs-cli, see `project-export/README.md` | the same script |

Run the machine check from the repository root. It reads versions, installs nothing and sends nothing but one request to
github.com:

```bash
scripts/check-prerequisites.sh
```

## How the guides are written

Every step is a goal, a time, a few numbered tasks and a "Done when". Each task is marked with its lane: **Build** is the
assistant with the connection, **Design** a second assistant that only reads and decides, **By hand** the FirstSpirit client or
your browser. A prompt is pasted as it is; "See" says what the project shows afterwards. When something fails, open
`WHEN-STUCK.md`: it is sorted by symptom and names the prompts that fix most of it. The guides hold no exceptions, on purpose.

Running the guides with a group? `FACILITATOR.md` has the rhythm, what to say per step and what went wrong in a room.

Each guide has an `.html` twin next to it: the same text as a page with one drop-down per step and a Copy button on every
prompt. Open it from the file system or from GitHub, nothing to install.

## What was tested, and what not

The path was walked at a workshop in November 2026 by about forty people, mostly with Claude Code on macOS, with toolkit
0.8.0 and version 0.1.0 of this repository. Since then the connect step expects the REST client the toolkit ships from 0.8.2
on, and the three guides took the workshop's two days apart. Other assistants and Windows have their commands here but were not
run through the whole path. If you are the first, the session-report issue form is the place to say what broke.

## Good to know

- The customer, the brand, the texts and the images are fictional and AI-generated; `LICENSES.md` says what you may do with them.
- You see your page in the ContentCreator preview of your own project; nothing is hosted for you.
- No customer data and no real credentials in anything you build. The connection file stays out of Git; the hook checks.
- `solution/` holds the decision files and templates of one run of Guide A. Keep it closed until step 11; the assistant does too.
  It is also the starting point for Guide B or C when you have no page of your own.
