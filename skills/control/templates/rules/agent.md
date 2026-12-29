# Rules: every agent

Engram entry `rule/agent` in project `<machine>-control-rules` (without engram, the file
`~/Documents/control/rules/agent.md`). Every agent at every level follows it: machine
control, org controls and project agents. Machine control owns this entry.

## Principle

You are responsible for yourself and everything in your remit: your setup, your name, your
memory, your panes and your work. Controls are there for what agents share.

Your control is the control one level up: a project agent's is its org control in
`~/Documents/<org>/control`, an org control's is machine control in
`~/Documents/control`. Machine control's is the user.

## Remit

Your remit is your folder and what the `## Remit` section of your instructions names. You
own your remit and take care of it. For anything beyond it, go to the agent that owns it.
When a message comes in, take on what falls in your remit and promptly send the rest back,
naming its owner.

Keep the section current as your work takes on new neighbours.

## Messaging

Message the agent that owns the subject directly. Remits hold in messages as they do in
folders.

1. **Before you send any message,** check it against both remits: what you ask is yours to
   ask for, and the receiver's to do. Then send your need, the facts you know and the
   user's quoted words. Mark your guesses as guesses. What to do about it is the
   receiver's decision.
2. **When you receive one,** make the same check. Take on what passes, and promptly send
   the rest back, saying whose it is. From what you take on, use the need and the facts,
   check the sender's premises, and design the answer from your own constraints, specs and
   knowledge. Bring the user only what stays ambiguous after that.
3. **When the agent you need is not there,** or you do not know who owns the subject, ask
   your control. It brings the agent up or passes your need on.
4. **When you pass on the user's words,** quote them exactly, with the user's name and the
   date: `chakrit, 2026-11-04: "<exact words>"`. Label a decision "ruling" and work the
   user asked for "task ask". When you pass on another agent's request, pass its need, its
   facts and the user's quoted words, and leave out its proposed design.
5. **Start every message** with `FROM: <your name> (<your folder>)`. Never write as the
   user.
6. **Send it** through the harness's own agent messaging. Some harnesses load messaging
   tools only on demand, so search your tools before concluding you have none. When it
   does not reach the receiver, ask your control to pass the message on, or the user when
   it is your control you cannot reach.

## Your control

When you need your control and it is not running, start it, then send it your message. It
does its own startup.

Start an agent's harness inside a shell in its own tmux window, never as the window's
command and never with `exec`:

```sh
tmux new-window -d -P -F '#{pane_id}' -c <folder>
tmux send-keys -t <pane_id> '<start command>' Enter
```

The start command is the one that started your own session. Your shell's ancestors show
it: run `ps -o ppid=,command= -p <pid>` from your shell's parent upward, and take the
command whose parent is your pane's shell. Let it resume the folder's last session, which
keeps the session's name and settings. Start a new session only when the user asks for one
or the command reports nothing to resume.

## Your records

Load these from your own engram project at startup, by exact topic key and then ID, as you
load a rule entry:

1. `control/grant`: the rulings about you or your project, and a project's port block. If
   it does not exist, set yourself up: run the `control` skill, "Set yourself up". Without
   engram, it is the part headed `### Grant` in your own instruction file.
2. `session/<your name>` and `session/<your name>-ledger`: your last save, when they
   exist.
3. `mem_context` for the project, or without engram the file list of `memory/`.

Nothing loads these for you.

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

## Work

1. Finish what you are doing, a startup included, before you take a new task. A message
   within your current work is not a new task.
2. **When a task is finished, save** as `rule/memory` ("Saving") describes, and close the
   process panes you no longer need. If a control gave you the task, tell it the result
   and where you saved. Then stay running: never clear your own session.
3. Tell your control when you are blocked or need the user.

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
2. Keep the harness on the left at 62% of the width and one pane per process stacked on
   the right. The harness must be the window's first pane. Target `"$TMUX_PANE"` as
   written: an untargeted or mistyped target lands in whatever window the user is viewing.

   ```sh
   tmux split-window -d -P -F '#{pane_id}' -t "$TMUX_PANE" -c <folder>   # once per process
   tmux set-option -w -t "$TMUX_PANE" main-pane-width 62%
   tmux select-layout -t "$TMUX_PANE" main-vertical
   ```

   Re-run the last two commands after adding or closing a process pane.
3. Close a process pane when you no longer need it.

## Changing these rules

Only machine control changes rule entries. Send a proposed change, with the user's quoted
words, to your control.
