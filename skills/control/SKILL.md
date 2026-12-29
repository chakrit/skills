---
name: control
description: >-
  Set up the user's network of coding agents on one machine: a machine control, org
  controls and project agents that name themselves, load shared rules and coordinate in
  tmux, with rules and memory in engram. TRIGGER on "/control", "set up control", "set up
  machine control", "set up an org control", "bootstrap this project for agents", "add
  this project to control", "initiate an agent", or when creating a folder under
  ~/Documents/<org>/ that agents will manage. DO NOT TRIGGER for day-to-day control work
  after setup, such as winding agents up or down (agents follow their rule entries), for
  single-repo ACE onboarding (ace-init), or for editing an existing control's rules.
---

# control

Sets up a network of agents on one machine. Every agent is self-sufficient and a good
participant in the network; controls exist for efficiency and organization, not for
command. After setup, agents work from their own `## Control` section and the rule entries
it loads, without this skill.

## Menu

| Operation                | Read                                                      | Use when                                          |
| ------------------------ | --------------------------------------------------------- | ------------------------------------------------- |
| Set up machine control   | `references/setup-machine.md`                             | `~/Documents/control` does not exist yet          |
| Set up an org control    | `references/setup-org.md`                                 | `~/Documents/<org>/control` does not exist yet    |
| Set up a project agent   | `references/setup-project.md`                             | a project folder needs an agent                   |
| Initiate an agent        | `templates/rules/handling-agents.md`, "Initiate an agent" | an existing agent is not in the control setup yet |

Read only the file for the chosen operation, and the sections of other files it names.

Set up levels top-down: machine control, then an org control, then its projects. If a
parent is missing, set it up first and tell the user you did.

## Concepts

Use these names exactly, in every file and message.

| Term            | Meaning                                                                                                                       |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Machine control | `~/Documents/control`, agent `<machine>:control`. Tasks no single org owns.                                                   |
| Org control     | `~/Documents/<org>/control`, agent `<machine>:<org>:control`. One org's tasks.                                                |
| Project agent   | `~/Documents/<org>/<project>`, agent `<machine>:<org>:<project>`. One project's work.                                         |
| Level           | One of the three above. There are exactly three. Never define a fourth.                                                       |
| `<machine>`     | Lowercase short hostname: `hostname -s`, lowercased (`lz49`).                                                                 |
| Slug            | `<org>` and `<project>` in names: the folder name lowercased, each character outside `a-z0-9._-` as `-`.                      |
| Control section | The `## Control` section: how an agent names itself and what it loads at startup. The same text for every agent.               |
| Rule entry      | A rule set in engram project `<machine>-control-rules`, seeded from `templates/rules/`; files without engram.                 |
| Grant           | `control/grant` in an agent's own engram project: the rulings about it and its port block.                                    |
| Registry        | A file a control keeps to track shared things (ports, heavy-job slots, members).                                              |
| Ruling          | The user's decision, quoted with name and date, relayed by a control.                                                         |
| Task ask        | Work the user asked a control to hand to an agent.                                                                            |
| Wind-up         | The agent's harness is running in its folder, in a clean and saved state.                                                     |
| Wind-down       | The agent is saved, cleared and closed. The user's "stop" for an agent means this.                                            |
| Control page    | `control.html` in a control repo, the page the user checks.                                                                   |

## Rules for every operation

1. Run on one machine only. Never write cross-machine sync steps.
2. Never install software or change global configuration (Homebrew, `~/.claude*`,
   shell profiles, MCP registrations). Write the steps for the user instead.
3. Copy templates as they are. Machine setup then fills in its own files and commits them.
   Every other agent fills in and commits its own at its first start; never edit or commit
   an agent's existing files.

## Completion

A setup is done when:

- every file the setup reference lists exists; for machine control, with no `{{` left:
  `grep -n '{{'` on the files this setup wrote prints nothing, `rules/` aside, whose text
  names template values;
- the `## Control` section is in place, or, where only the agent may add it, the agent's
  initiation report says it did;
- an org control or project agent is initiated, or the completion report asks its parent
  to initiate it;
- the folder is onboarded ("Onboard into ACE" in `references/operations.md`), or the
  environment has no school;
- for machine control, its `control.data.js` has an Agent Backlog row "Plan downstream
  controls", and what the setup wrote is committed.

Report the folder, the agent name, machine setup's commit hash and any steps left for
the user.
