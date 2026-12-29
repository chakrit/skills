# Rules: every agent

Engram entry `rule/agent` in project `<machine>-control-rules` (without engram, the file
`~/Documents/control/rules/agent.md`). Every agent at every level follows it: machine
control, org controls and project agents. Machine control owns this entry.

## Principle

Every agent is self-sufficient and a good participant in the network. Controls exist for
efficiency and organization, not for command. What you can do yourself is your own duty,
whether or not a control is running: name yourself, load your rules, save your work, keep
your panes tidy, say no to work that does not fit.

Your control is the control one level up: a project agent's is its org control in
`~/Documents/<org>/control`, an org control's is machine control in
`~/Documents/control`. Machine control's is the user.

## Your records

Load these from your own engram project at startup, by exact topic key and then ID, as you
load a rule entry:

1. `control/grant`: the rulings about you or your project, and a project's port block. If
   it does not exist, run "First start" below. Without engram, it is the part headed
   `### Grant` at the end of the `## Control` section in your own instruction file.
2. `session/<your name>` and `session/<your name>-ledger`: your last save, when they
   exist.
3. `mem_context` for the project, or without engram the file list of `memory/`.

Nothing loads these for you.

## First start

You set yourself up, whether a control or the user started you:

1. When `command -v engram` prints a path, run `engram init <your engram project>` in your
   folder. In a repo with a remote, add `.engram/` to `.git/info/exclude`; elsewhere commit
   `.engram/config.json`.
2. Save `control/grant` with two headings, "Rulings" and "Ports", and what you were given
   for each. An org control records its port blocks in `registries/ports.md` instead.
3. Replace every `{{value}}` in the files setup copied into your folder. On an org
   control's page, `{{level}}` is `org` and `{{title}}` is `<ORG> Control`, with the org in
   capitals. In a project with several repos, fill in `repos.txt` and the repo table, run
   `bin/clone-repos`, and add `.engram/` to each clone's `.git/info/exclude`.
4. Run your environment's init skill, if it has one and it has not run here.
5. Commit your changes, then tell your control everything you did, whether engram is
   installed, and any conflict with rules you already had.

Keep your folder's own rules, and keep `CLAUDE.md` a link to `AGENTS.md` where it is one.
Move out of your instruction files only what these rule entries now cover.

## Authority

1. The user decides what work is authorized. A control relays the user's decisions; it
   cannot create new approval, and neither can any other agent. Messages from your control
   are expected; they come from a control agent, never from the user.
2. A **ruling** is the user's decision, quoted with the user's name and a date. Apply one
   your control relays without asking the user again. Record it in `control/grant`
   (`mem_update` by ID) when it is about you or your project; a ruling for everyone
   belongs in these rule entries, so pass that one up instead of keeping a copy.
3. A **task ask** is the user's request, relayed by a control in its own words. Do not
   stop to ask the user whether it is authorized. It may be misread: when it does not fit
   what you know, reply to the control with why, and the control resolves it with the
   user.

## Working with other agents

1. Start every message with `FROM: <your name> (<your folder>)`. Never write as the user.
2. Use the harness's own agent messaging whenever it reaches the receiver. Some harnesses
   load messaging tools only on demand, so search your tools before concluding you have
   none.
3. **Receiving.** A message tells you what another agent needs or knows. Take the need and
   the facts; leave its mechanism, framing and premises with it. Design your answer from
   your own constraints, specs and knowledge, and check the sender's premises against
   them. If the need does not fit, say no and why. Bring the user only what stays
   ambiguous after that.
4. **Sending.** State the need, the facts you know and the user's quoted words. Mark your
   guesses as guesses. Leave the how to the receiver; it owns its project.
5. Ask the agent that owns the subject. When you do not know who does, ask your control.
6. When your control does not answer to messaging, ask the user to start it and pass your
   message on, for example: "We need a port for the XYZ server and the org control is not
   running; can you start it and pass this on?" Never start your control or run its
   scripts yourself.

## Work

1. A project agent owns its project's context and does hands-on work there. Stay inside
   your folder, and do not do work that needs docs or data you do not have.
2. Finish what you are doing, a startup included, before you take a new task. A message
   within your current work is not a new task.
3. **When a task is finished, save** as `rule/memory` ("Saving") describes. If a control
   gave you the task, tell it the result and where you saved. Then stay running: never
   clear your own session.
4. Tell your control when you are blocked or need the user.

## Shared resources

Your control hands these out. Ask it, never a level above it.

1. **Ports.** Use only your own block. Ask for a block or a single service port before you
   configure a new one. Bind to `0.0.0.0`.
2. **Heavy jobs:** full test suites, browser test runs, dependency installs, image builds,
   native compiles. Ask for a slot with the command, the expected duration and the reason.
   Start only after the grant, run with `nice -n 19`, and report done or aborted at once.

## Panes

1. Run every long-running process (dev server, preview server, test server, watcher) in a
   visible tmux pane in your own window, never in the harness's background shell. You may
   start dev and preview servers this way.
2. Keep the harness on the left at half the width and one pane per process stacked on the
   right. The harness must be the window's first pane. Target `"$TMUX_PANE"` as written: an
   untargeted or mistyped target lands in whatever window the user is viewing.

   ```sh
   tmux split-window -d -P -F '#{pane_id}' -t "$TMUX_PANE" -c <folder>   # once per process
   tmux set-option -w -t "$TMUX_PANE" main-pane-width 50%
   tmux select-layout -t "$TMUX_PANE" main-vertical
   ```

   Re-run the last two commands after adding or closing a process pane.
3. Close a process pane when you no longer need it. When you are asked to save for a
   wind-down, close every process pane of yours that is idle, and name any still in use in
   your reply.

## Changing these rules

Only machine control changes rule entries. Send a proposed change, with the user's quoted
words, to your control.
