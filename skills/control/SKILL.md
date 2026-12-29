---
name: control
description: >-
  Join or extend the user's network of coding agents on one machine: a machine control,
  org controls and project agents that set themselves up, load shared rules and
  coordinate in tmux, with rules and memory in engram. TRIGGER on "/control", "set
  yourself up", "set up control", "set up machine control", "set up an org control",
  "bootstrap this project for agents", "add this project to control", "initiate an
  agent", or when creating a folder under ~/Documents/<org>/ that agents will manage. DO
  NOT TRIGGER for day-to-day control work after setup, such as winding agents up or down
  (agents follow their rule entries), for single-repo ACE onboarding (ace-init), or for
  editing an existing control's rules.
---

# control

A network of agents on one machine. Each agent is responsible for itself and everything in
its remit: its setup, its name, its memory, its panes and its work. Controls are there for
what agents share. After setup, agents work from their own `## Control` section and the
rule entries it loads, without this skill.

## Menu

| Operation                   | Read                                                      | Use when                                                          |
| --------------------------- | --------------------------------------------------------- | ----------------------------------------------------------------- |
| Set yourself up             | `references/setup.md`                                     | your folder is an agent's folder and is not set up                |
| Bring up an agent           | `templates/rules/handling-agents.md`, "Bring up an agent" | you are a control, and a folder directly below you needs an agent |
| Look for agents to bring up | `references/setup.md`, "Look one level down"              | you are a control, and the user asks what still needs an agent    |

An agent's folder is one of the three in the Concepts table below. Read only the file for
the chosen operation, and the sections of other files it names.

When the user asks for an agent that is not yours to bring up, pass the request to the
control above that agent's folder. For the machine control itself, which has none above
it: create `~/Documents/control` and run `git init` in it when they are missing, then tell
the user to start an agent there and ask it to set itself up with this skill.

## Concepts

Use these names exactly, in every file and message.

| Term            | Meaning                                                                                                            |
| --------------- | ------------------------------------------------------------------------------------------------------------------ |
| Machine control | `~/Documents/control`, agent `<machine>:control`. Brings up the org controls; keeps tasks no single org owns.      |
| Org control     | `~/Documents/<org>/control`, agent `<machine>:<org>:control`. Brings up its org's projects; keeps the org's tasks. |
| Project agent   | `~/Documents/<org>/<project>`, agent `<machine>:<org>:<project>`. One project's work.                              |
| Level           | One of the three above. There are exactly three. Never define a fourth.                                            |
| `<machine>`     | Lowercase short hostname: `hostname -s`, lowercased (`lz49`).                                                      |
| Slug            | `<org>` and `<project>` in names: the folder name lowercased, each character outside `a-z0-9._-` as `-`.           |
| Remit           | What an agent owns and answers for: its folder, and what its `## Remit` section names.                             |
| Control section | The `## Control` section: how an agent names itself and what it loads at startup. The same text for every agent.   |
| Rule entry      | A rule set in engram project `<machine>-control-rules`, seeded from `templates/rules/`; files without engram.      |
| Grant           | `control/grant` in an agent's own engram project: the rulings about it and its port block.                         |
| Registry        | A file a control keeps to track shared things (ports, heavy-job slots, members).                                   |
| Ruling          | The user's decision, quoted with name and date, relayed by a control.                                              |
| Task ask        | Work the user asked a control to hand to an agent.                                                                 |
| Wind-up         | The agent's harness is running in its folder, in a clean and saved state.                                          |
| Wind-down       | The agent is saved, cleared and closed. The user's "stop" for an agent means this.                                 |
| Control page    | `control.html` in a control repo, the page the user checks.                                                        |

## Rules for every operation

1. Run on one machine only. Never write cross-machine sync steps.
2. Never install software or change global configuration (Homebrew, `~/.claude*`,
   shell profiles, MCP registrations). Write the steps for the user instead.
3. Each agent writes and commits only its own files. A control prepares a folder for a new
   agent without touching a file already in it.

## Completion

- **Set yourself up** is done when every step in `references/setup.md` for your level is
  done, your files are committed, and your control has your report. Machine control
  reports to the user.
- **Bring up an agent** is done when the agent's Status is `initiated` in your registry.
- **Look for agents to bring up** is done when the user has the list and every folder they
  approved has an agent whose Status is `initiated`.
