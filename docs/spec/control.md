# control skill

Status: implemented

The design of `skills/control/`, for agents editing that skill. Agents running the skill
never read this file; every rule they follow lives in the skill's own `SKILL.md`,
`references/` and `templates/`.

## What it is

One skill that sets up the user's network of coding agents on a single machine: three
fixed levels of agents in tmux, rules and memory in one engram store, and registries.

Each agent is responsible for itself and everything in its remit: its setup, its name, its
memory, its panes and its work. Controls are there for what agents share. The skill is
written from the side of the agent doing the work, never as a sequence for an operator
standing outside the network: text that says who does what for whom needs no order written
down.

The skill is self-contained for any user. Its wording addresses "the user"; "chakrit"
appears only as an example name, and no rule rests on what chakrit wants.

## Structure

- Three fixed levels, never a fourth: machine control (`~/Documents/control`), org
  control (`~/Documents/<org>/control`), project agent
  (`~/Documents/<org>/<project>`).
- Agents outside the three levels, such as one in a dotfiles repo, get no rule.
- Agent names: `<machine>:control`, `<machine>:<org>:control`,
  `<machine>:<org>:<project>`. `<org>` is the user's short name (`datawow`).
- In agent names, `@agent` tags and engram project names, `<org>` and `<project>` are
  slugs: the folder name lowercased, each character outside `a-z0-9._-` turned into
  `-`. Folders keep any name the filesystem allows; no folder is refused or renamed. Two
  folders can give one slug; that collision is accepted, since unusual names are rare,
  and the script refuses the shared tag.
- Higher levels hold less context. Machine control keeps work across orgs and work that
  belongs to no org, and sends one org's tasks to that org control. Org controls track
  tasks, not project details. Project agents own project context and do hands-on work.
- Every agent's folder is a git repo. It needs no remote; it tracks the agent's own edits.
  Setup runs `git init` in a folder that is not one.
- Single machine. No sync content anywhere.
- A single-repo project's agent runs in that repo's own folder. A project with
  several repos gets a local wrapper repo that keeps `repos.txt` and `bin/clone-repos`;
  its clones are plain and gitignored. No submodules.

## Instructions and rules

- After setup no agent needs the skill for daily work. Any agent may invoke it.
- **Control section.** One text, `templates/instructions/control-section.md`, the same for
  every agent at every level. It holds no values: the agent works out its name, window and
  engram project from its folder and the hostname, so it works before anyone has briefed
  the agent. It applies only inside a control setup.
- The section states the startup steps itself instead of pointing to them: a pointer
  chain to the step was skipped after restarts.
- **Where it goes.** The control setup and engram are machine-local, so the section goes
  in a file that stays on the machine: `AGENTS.md` in a repo with no remote, the harness's
  local instruction file (`CLAUDE.local.md` for Claude Code) in a repo with one. Every
  repo with a remote counts as shared.
- **Exceptions:** Codex and pi have no local file that adds to `AGENTS.md`
  (`AGENTS.override.md` replaces it), so there the committed file gets a small pointer,
  `templates/instructions/control-pointer.md`, to a copy of the section that machine
  control keeps at `~/Documents/control/control-section.md`. It works without engram, and
  on a machine without that file it does nothing.
- **Open:** without engram, on a harness with no local file, the grant sits in the
  committed file under the pointer. Where it should live instead waits on the user.
- **Grant.** `control/grant` in the agent's own engram project holds what is about that
  agent alone: rulings and, for a project, its port block; an org control's blocks are in
  its `registries/ports.md`. The agent writes it. Without engram it is a
  `### Grant` part of the section.
- Rules are four engram entries in a dedicated project, `<machine>-control-rules`, and
  each rule has one home:

  | Entry                  | Holds                                                             | Loaded by                    |
  | ---------------------- | ----------------------------------------------------------------- | ---------------------------- |
  | `rule/agent`           | what every agent does, at every level                             | every agent, at startup      |
  | `rule/memory`          | where things are saved and under which keys                       | every agent, at startup      |
  | `rule/control`         | what a control adds: tasks, page, ports, slots, machine-only part | controls, at startup         |
  | `rule/handling-agents` | the procedures a control runs on the agents directly below it     | controls, before they use it |

- The dedicated project exists because a save under an existing topic key replaces that
  entry. An entry loads by searching its key, taking the exact `topic_key` match, then
  `mem_get_observation` by ID, since search returns only previews.
- Seeds live in `templates/rules/`. Machine control owns the entries and amends them with
  `mem_update` by ID, appending the quoted ruling. The user syncs amendments back to the
  seeds and handles backups.
- With engram, engram is the only copy of the rules; setup writes no rule files. Without
  engram, setup copies the seeds to `~/Documents/control/rules/`.
- Engram project names start with the machine, so a later cross-machine sync would not
  merge two machines' projects. Topic keys are unprefixed.
- With engram, session saves, ledgers and state notes go to engram too, even when a save
  skill names a file.

## Setup

- Setup is one operation, "Set yourself up", which an agent runs on its own folder,
  whoever started it. It adds its level's files and the control section, writes its remit,
  pins engram, saves its grant, commits, and tells its control. A missing `control/grant`
  sends an agent there from its startup.
- A control brings up the agents directly below it. It does what must exist before the
  agent does: the folder (used, cloned or created), `git init`, the school setup, the
  start. It then sends one initiation message with what only it knows, such as the port
  block, the repos and rulings, and the skill's path for a harness that does not offer the
  skill.
- A control never writes or commits a file in another agent's folder beyond that, and
  never clears an agent it is bringing up: the user may be working in it.
- The parent judges the agent's report and only then sets its Status from `initiating` to
  `initiated`. The scan one level down reads that Status, never the folder's files.
- Machine control has no control above it: the user starts it, and it reports to the user.
- "Bring up an agent" lives in `rule/handling-agents`, so a control can run it without the
  skill.

## Remit

- A remit is the agent's folder and what the `## Remit` section of its instructions names,
  with the owners of the neighbours its work touches. The section sits beside the control
  section, since agent names are machine-local; on a harness that gets the pointer it is
  in the grant.
- The rule, in `rule/agent`: "You own your remit and take care of it. For anything beyond
  it, go to the agent that owns it. When a message comes in, take on what falls in your
  remit and promptly send the rest back, naming its owner."
- Remits hold in messages too. An agent checks every message against both remits before it
  sends it, and again when it receives one.

## Environment

- ACE is preferred where it exists, never required. An environment may use its own
  CLI and skills instead, so the skill names none of them.
- An agent started through its environment already has that environment's start and
  save skills; the rules name none.
- A control starts agents below it with the command that started its own session.
- No instruction file keeps an Environment table. An agent joins the school with its
  environment's own commands; its control names them in the initiation message.

## Agent handling

- **Startup.** Every agent names itself (pane tag, window, harness session), then loads
  its rules and records, at session start and after a clear, compaction or resume. It
  renames its window or session only when the name differs, and renames the session with
  `control-agents rename-self`, run from machine control's copy of the script. Claude Code
  takes a `/rename` typed while it works (checked live, 2.1.358, 2026-12-29); other
  harnesses are unchecked.
- **Known limit.** A session the user resumes with its old conversation may not notice the
  resume and skip the startup. Its rules are still in that conversation; only the tag and
  window name are missing. A wind-up always clears, so it does not have this gap.
- **Wind-up** means the harness runs in its folder in a clean, saved state: start (which
  resumes the last session), save, clear, startup message. It is a reset request about the
  agent's state, not a task.
- **Wind-down** means saved, cleared, closed: the harness exits, its shell exits, and the
  agent's idle process panes are closed, so the window closes when nothing else runs in
  it. The user's "stop" means this.
- The user can ask any control for either. Each control does it for its own agents and
  passes a request about another's agent to that control.
- A wind-down starts with the control asking the agent to wind down. A control that is
  being wound down winds down its own agents as part of that; the control above it knows
  nothing of them.
- **Clearing.** An agent never clears itself. A control clears an agent only when the user
  asks (wind-up and wind-down included) or before it passes on a new task, with the old
  work saved first. Finishing a task requires a save, never a clear.
- `clear-context` and `wind-down` require `--saved <location>`; `force-clear` requires
  `--ruling` with the user's quoted words, a last resort. The flag is named `--ruling`,
  not `--reason`, so an agent cannot fill it with a reason of its own. All three log to
  `clears.log`.
- On some harnesses a clear followed by no message does not hold, and the next resume
  reopens the old conversation, so the startup message follows a clear at once.
- The startup message and a task are separate messages: an agent given both at once may
  skip its startup. The startup message names the rule entries.
- Messages never interrupt an agent's work. A ruling or reply within its current work is
  sent as it is. A control holds a new task for a busy agent until it reports done or is
  idle. An agent finishes its startup or its own setup before taking a task.
- Starting agents goes through the control hierarchy, which keeps the user's windows
  grouped by org. An agent that needs its control starts it when it is not running, and
  does nothing more to it.
- **Messaging** is its own section of `rule/agent`. Agents message each other directly.
  When the agent they need is not there, they ask their control.
- Messages go through the harness's agent messaging whenever it reaches the receiver;
  `scripts/control-agents` is a control's fallback for its own agents, and the only way
  anything is typed into a harness (`/clear`, `/rename`, `/quit`).
- Every agent takes the need and the facts from another agent's message, never its
  mechanism, framing or premises; designs its answer from its own knowledge; and may say
  no. Relays drop the requester's design too.
- Two message classes: rulings are the user's decisions and are applied as given; task
  asks may be misread in relay, so the receiver pushes back and the control resolves it
  with the user.
- **Tasks.** A task goes from the user to the agent responsible for it. Controls relay it
  and never give, plan or confirm one. The responsible agent plans when its own
  instructions call for it, so the skill says only how tasks are relayed.
- Machine control never acts on a project's pane.
- Long-running processes, dev and preview servers included, run only in tmux panes the
  user can see, never in the harness's own shell. An agent creates, lays out and closes
  its own process panes against `"$TMUX_PANE"`, never a typed pane or window ID, so a
  wrong target cannot land in the window the user is viewing.
- The harness pane takes 62% of the window's width.
- An agent closes its process panes when it no longer needs them. At a wind-down the
  control asks for any still open.
- Once set up, a control looks one level down for folders without an agent, gets the
  user's approval, and brings them up.

## Records

- Registries are files a control keeps to track shared things; the templates are examples,
  not a required set. Machine control's live in `registries.data.js`, shown in its
  `control.html`; an org control's are Markdown files under `registries/`.
- Agent rows hold the slug and Status only; no script reads a registry. The script finds
  a running agent's pane by the tmux pane option `@agent <agent name>`. `start` sets it,
  the agent sets it again at every startup, and a control may set it early on a pane the
  user opened. The script reads the tagged pane's folder and refuses the pane unless that
  folder sits at the agent's level and its name gives the agent's slug. Only `start` looks
  up a folder from a slug. The script refuses the slug `control`, which would match an org
  control's own tag as one of its projects.
- Ports and heavy-job slots go from machine control to org controls to projects; a project
  never bypasses its org control. Only machine control records slots.
- **Priority.** An org the user prioritizes gets every slot lent to its control, which
  shares them without asking machine control. Other orgs queue at machine control behind
  all of that org's requests. The org control lends a slot back only while nothing of its
  own wants it, for one job at a time. When the priority ends, the slots return to machine
  control in request order. Running jobs are never stopped.
- Machine control alone decides what to pause, serialize or clean up when disk,
  memory or CPU runs low: only the top level sees every agent's work.
- Engram holds rules, knowledge, decisions, state reports and done tasks. Registries and
  live tasks stay in files, for now. Without engram, a `memory/` folder per level holds
  what engram would.
- Knowledge about one component repo goes in that repo's own docs, so it travels with
  the clone.
- `control.html` is the one page the user checks. It is a fixed template rendering its
  data files; `control.data.js` is the only live task record. Agents edit only the data
  files for updates, and change `control.html` when the user asks for a different view
  (pages, columns). The data is JSON wrapped as `window.CONTROL = {...};` and loaded by a
  script tag, since a page opened from disk cannot `fetch` a local file. Views: Tasks,
  Needs Attention and Agent Backlog; on machine control's page also Orgs, Ports and
  Heavy-job slots, from `registries.data.js`. `data-level` on the page's `<body>` says
  which.

## Script

- One reference script, `scripts/control-agents`, with no configuration: it derives
  its agents' names from the folder layout, finds their panes by tag, talks to the tmux
  server it runs in, and hard-codes the harness slash commands. Controls copy it and
  may adapt it.
- `start` is how a control starts an agent, and `start-control` how any agent starts the
  control above it. The caller gives a slug or nothing, plus the harness's start command;
  the script works out the folder, window name and tag, so no agent builds a name or
  passes a pane ID by hand. The harness runs inside a shell, never as the window's command.
- `start` never reads what `tmux new-window` prints or its exit code. The user's tmux hooks
  run inside that command, and a failing one exits 1 with the window open and mixes its
  message into the output (tmux 3.8a). The script finds the new pane by comparing the pane
  list before and after, by window name and start folder, and types nothing unless there is
  exactly one.
- It targets panes only by tmux ID and re-checks a running agent's pane before typing. It
  changes windows in two cases only: `start` opens one, and wind-down's exit closes the
  agent's pane.
- `rename-self` is for every agent. It types only into the pane it is called from
  (`TMUX_PANE`) and takes the name from that pane's folder, at any of the three levels. It
  prints what it typed, since the harness renames the session only after it returns.
- It never types over the user. It refuses another agent's pane that a client is viewing.
  The caller's own pane may be viewed, so there it refuses when a key reached the pane
  since the command started (tmux `client_activity`, which pasted buffers do not move).
  Both checks run before the paste and again right before Enter; when the second one
  refuses, the pasted text stays in the pane, unsubmitted.
- It refuses to type when the pane's own shell holds the terminal's foreground group,
  instead of matching harness names, so a new harness needs no change. The one
  exception is wind-down's fixed `exit`, typed once the harness has quit.
- `send` refuses a pane that printed since the control's last `inspect`, or was never
  inspected: `inspect` records the pane's `pane_last_output_time` in `inspected.tsv`.
  The control then inspects again and retries. Idle harness screens print nothing, so
  the check passes for an idle agent and refuses a busy one.
- It refuses to type when the pane's cursor line holds a letter or digit left of the
  cursor: typed input the paste would join. It reads only left of the cursor, since an
  empty prompt's placeholder sits to the right.
- It runs through `uv run --script` (Python 3.10 or newer). Tests, from
  `skills/control/`: `uv run --no-project --python '>=3.10' python -B -m unittest
  discover -s tests`.

## Lineage

Conventions and scripts come from chakrit's Data Wow control repo on lz49
(`~/Documents/datawow/control`, commit `ea49ab4`). Earlier variants: gz44
`~/Documents/control`, gz44 `~/Documents/appbaobao/control`, lz49
`~/Documents/ircp-sso/control`. The manifest and clone script follow gz44
`~/Documents/naxon-ai` (`repos.txt`, `bin/clone-repos`).
