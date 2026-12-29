# Rules: handling agents

Engram entry `rule/handling-agents` in project `<machine>-control-rules` (without engram,
the file `~/Documents/control/rules/handling-agents.md`). The procedures a control runs on
the agents directly below it. Machine control owns this entry. Follow the section for the
step you are on.

## Your agents

Your agents are the ones directly below you: machine control's are the org controls, an
org control's are its projects. The user may ask any control about any agent. When the
agent is not yours, pass the request to the control whose agent it is. A request covers
the agents the user names.

Clear an agent only in these procedures or when the user asks for it. Never clear one
because it finished a task.

## Message an agent

Follow `rule/agent` ("Messaging"). When the harness's own messaging does not reach one of
your agents, type the message into its pane with the script:

1. Read the pane with `scripts/control-agents inspect <slug>`.
2. Run `scripts/control-agents send <slug>` with the message on stdin. The script finds
   the pane by its `@agent` tag and refuses a pane that is unsafe to type into. When it
   refuses for new output, inspect again and retry. Never hand-type into a pane the script
   refused.

Clear and wind down only through `scripts/control-agents` too.

## Before a clear

Establish that the agent's work is saved, and where.

1. Read the agent's latest report: its reply through agent messaging, or without that its
   pane, with `scripts/control-agents inspect <slug>`.
2. The agent is saved when that report says what it saved and where, with nothing after
   it: no newer work and no typed draft. Agents save when they finish a task, so this is
   usual; do not ask for another save.
3. Otherwise ask the agent to save and report where, and wait for the report.
4. If the save failed, stop: add it to Needs Attention in `control.data.js` and do not
   clear.

The result is the save location the agent reported, such as an engram observation or a
memory file.

## Clear an agent

1. Run "Before a clear".
2. Run `scripts/control-agents clear-context <slug> --saved "<save location>"`. The script
   logs each clear to `clears.log` in your control repo.
3. Send the startup message at once ("Wind up an agent" step 4). On some harnesses a clear
   with no message after it does not hold: the next resume reopens the old conversation.

**Force a clear** only on the user's ruling, as a last resort: the user orders a clear
without a save, or approves one because the agent is stuck or hung, agents are being torn
down, or another circumstance requires it. Without the user's words, ask the user first.
Skip "Before a clear", run
`scripts/control-agents force-clear <slug> --ruling "<the user's quoted words>"`, then do
step 3.

## Wind up an agent

"Wind up X" means: X's harness is running in its folder, in a clean and saved state. It
resets the agent; it is not a task.

1. **Find it.** `scripts/control-agents list` prints the tagged panes. An agent the user
   started may not be tagged yet: look for a harness in a pane open in the agent's folder,
   and tag that pane with the last command in step 2.
2. **Start it** when it is not running, as `rule/agent` ("Your control") says to start a
   harness. Then tag its pane, so the script can reach it:

   ```sh
   tmux set-option -p -t <pane_id> @agent <agent name>
   ```

3. **Save and clear** the old conversation: "Before a clear", then the `clear-context`
   command from "Clear an agent". Skip this only for a session started new.
4. **Send the startup message** at once. It names the rules, so the agent does not skip
   them, and holds no task:

   ```text
   FROM: <your name> (<your folder>). This message is written by a control agent, not the
   user.

   WIND-UP: You start from a clean state. Run the startup in your `## Control` section,
   loading <rule/agent and rule/memory | rule/agent, rule/memory and rule/control> in full.
   Then report your state in a few lines: work in progress, open questions, anything
   blocking. This message holds no task.
   ```

5. **Read the report.**

## Give a task

1. **Wait** while the agent is working. Hold the task until it reports done or sits idle.
2. **Reset it** when it still holds the conversation of earlier work: "Clear an agent".
   An agent that is not running gets "Wind up an agent". A ruling or a reply within the
   agent's current work is no new task: send it as it is.
3. **Send the task** as its own message, after the agent's startup report. Never put it in
   the startup message: an agent may jump to the task before its rules are loaded.
   - Give what the agent cannot know: the user's goal, constraints, deadlines, decisions
     and granted resources.
   - Leave out what its docs, specs and code already say, and leave the how to it.
   - Keep it short. Point to files, PRs or panes instead of restating them.
4. If the report shows that the task does not fit the agent's state, such as a feature
   request in the middle of a large refactor, hold the task and take it to the user with a
   recommendation.

## Wind down an agent

The user's "wind down", "stop" or "shut down" for an agent means: saved, cleared and
closed. Only the user asks for one.

1. Run "Before a clear". When `tmux list-panes -t <pane_id>` shows more panes than the
   agent's own, ask the agent to close the ones it is done with.
2. Run `scripts/control-agents wind-down <slug> --saved "<save location>"`. It clears,
   quits the harness, waits for the shell to take the pane back, then exits the shell,
   which closes the pane. The window closes with its last pane; a process still in use
   keeps it open.
3. If the harness does not exit, the script types nothing into the shell. Read the pane
   and resolve it, or ask the user.

## Bring up an agent

Gives a folder directly below you its agent. You put the folder in place and start the
agent; the agent sets itself up. Leave every file already in the folder to the agent. When
an agent reports a setup you did not start, do step 1, send what it still needs from you,
and go on from step 5.

1. **Record it.** Add the agent's row to your registry with Status `initiating`, and grant
   it a port block when it has none. Machine control also adds a link to the org's
   `control.html` in its `control.data.js`. Commit.
2. **Put the folder in place.** Use it when it exists. Otherwise clone the repo there for
   a project with one repo, or create the folder. Run `git init` when it is not a git
   repo. When your environment has a school, set it up in the folder in a visible tmux
   pane, with the command your environment uses (prefer ACE's own where `ace` is
   installed), and tell the user when that pane waits for input.
3. **Start the agent:** "Wind up an agent" steps 1 and 2. An agent that is already running
   keeps its conversation; the user may be working in it. Wait until it is idle.
4. **Send one message** with what only you know, adapted to what you see in its folder:

   ```text
   FROM: <your name> (<your folder>). This message is written by a control agent, not the
   user.

   INITIATION: Set yourself up with the `control` skill, "Set yourself up"
   (<path of the skill's SKILL.md>, if your harness does not offer it). Do what is still
   undone.
   - Port block: <block>.
   - School and init skill: <names, or none>.
   - <an org control: its GitHub org>
   - <a project: its repos>
   - Rulings about you: <quoted, with name and date, or none>.
   Reply with everything you did.
   ```

5. **Judge the report.** Delivery is not acknowledgment. When the report shows everything
   done, set the agent's Status to `initiated` and commit. Otherwise reply with what is
   missing.
