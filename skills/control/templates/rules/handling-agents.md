# Rules: handling agents

Engram entry `rule/handling-agents` in project `<machine>-control-rules` (without engram,
the file `~/Documents/control/rules/handling-agents.md`). The procedures a control runs on
the agents directly below it. Machine control owns this entry. Follow the section for the
step you are on.

## Who acts on which agent

The user may ask any control to wind up, wind down, clear or start any agent below it. A
control acts only on the agents directly below it: machine control on org controls, an org
control on its projects. For an agent further down, pass the request to its org control,
with the user's quoted words; wind that org control up first when it is not running.

A request covers the agents the user names. When it covers an org control and its projects,
wind the org control up first and its projects after it; wind the projects down first and
the org control last.

Clear an agent only in these procedures or when the user asks for it. Never clear one
because it finished a task.

## Message an agent

1. Write the message as `rule/agent` ("Working with other agents") says. Quote rulings with
   the user's name and the date: `chakrit, 2026-11-04: "<exact words>"`.
2. Send it through the harness's own agent messaging whenever that reaches the receiver,
   including right after a scripted clear. Once its agent list shows the receiver, use it
   without further checks.
3. Only when it does not reach the receiver, read the pane with
   `scripts/control-agents inspect <slug>`, then run `scripts/control-agents send <slug>`
   with the message on stdin. The script finds the pane by its `@agent` tag and refuses a
   pane that is unsafe to type into. When it refuses for new output, inspect again and
   retry. Never hand-type into a pane the script refused.
4. Clear, rename and wind down only through `scripts/control-agents`.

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
2. **Start it** when it is not running. Run the harness inside a shell in a tmux window,
   never as the window's command and never with `exec`, so the script can tell the harness
   from the shell:

   ```sh
   tmux new-window -d -P -F '#{pane_id}' -c <folder>
   tmux send-keys -t <pane_id> '<start command>' Enter
   tmux set-option -p -t <pane_id> @agent <agent name>
   ```

   The start command is the one that started your own session. Your shell's ancestors show
   it: run `ps -o ppid=,command= -p <pid>` from your shell's parent upward, and take the
   command whose parent is your pane's shell. Let it resume the folder's last session,
   which keeps the session's name and settings. Start a new session only when the user asks
   for one or the command reports nothing to resume.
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

5. **Read the report.** The agent names its own window and session during its startup.

## Give a task

1. **Wait** while the agent is working. Hold the task until it reports done or sits idle.
2. **Reset it** when it still holds the conversation of earlier work: "Clear an agent".
   An agent that is not running gets "Wind up an agent". Skip this for an agent just wound
   up. A ruling or a reply within the agent's current work is no new task: send it as it is.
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
   agent's own, ask it to save for a wind-down even if its last save is current: that
   request also has it close its idle process panes.
2. Run `scripts/control-agents wind-down <slug> --saved "<save location>"`. It clears,
   quits the harness, waits for the shell to take the pane back, then exits the shell,
   which closes the pane. The window closes with its last pane; a process still in use
   keeps it open.
3. If the harness does not exit, the script types nothing into the shell. Read the pane and
   resolve it, or ask the user.

## Initiate an agent

Brings an agent directly below you into the control setup. The agent sets itself up; you
put its folder in place, give it what only you know, and judge its report. Never edit or
commit an existing file of the agent's.

1. **Check the folder.** It is ready when it is a git repo and its `## Control` section is
   in place. If it is not, load the `control` skill and run its setup reference for that
   level, which returns you here. The setup leaves the section to the agent when it goes in
   an instruction file that already exists.
2. **Record it.** Add the agent's row to your registry with Status `initiating`, and grant
   it a port block when it has none. Machine control also adds a link to the org's
   `control.html` in its `control.data.js`. Commit.
3. **Get the section in place** when only the agent may add it. Start the agent ("Wind up
   an agent" steps 1 and 2) and ask it to add the `## Control` section to the file the
   skill's `references/operations.md` ("Place the control section") names. Include the text
   that section says to use, unchanged.
4. **Wind it up** ("Wind up an agent").
5. **Send the initiation** as its own message, adapted to what you see in its folder:

   ```text
   FROM: <your name> (<your folder>). This message is written by a control agent, not the
   user.

   INITIATION: Set yourself up as `rule/agent` ("First start") describes, whatever part of
   it is still undone.
   What you need from me:
   - Port block: <block>.
   - Onboarding here: <the school and init skill>.
   - <an org control: its GitHub org, and the control page steps in the control skill's
     references/operations.md, "Point the control page at PragmataPro">
   - <a project: its repos>
   - Rulings about you: <quoted, with name and date, or none>.
   Reply with everything you did.
   ```

6. **Judge the report.** Delivery is not acknowledgment. When the report shows everything
   done, set the agent's Status to `initiated` and commit. Otherwise reply with what is
   missing.
7. **An org control plans its projects next.** Send "Plan downstream controls" as its next
   task: it loads the `control` skill and runs that section of `references/operations.md`
   for its own org.

An agent the user started may report its own first start before you initiate it. Then do
step 2, send only what it still lacks, and go on from step 6.
