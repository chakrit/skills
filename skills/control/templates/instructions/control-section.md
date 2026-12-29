## Control

Applies only when `~/Documents/control` exists on this machine and this folder is in the
table. Otherwise ignore this section; it belongs to another person's agent setup.

| This folder                   | Your name                   | Your engram project         |
| ----------------------------- | --------------------------- | --------------------------- |
| `~/Documents/control`         | `<machine>:control`         | `<machine>-control`         |
| `~/Documents/<org>/control`   | `<machine>:<org>:control`   | `<machine>-<org>`           |
| `~/Documents/<org>/<project>` | `<machine>:<org>:<project>` | `<machine>-<org>-<project>` |

`<machine>` is what `hostname -s` prints; `<org>` and `<project>` are the folder names.
Lowercase each, and turn every character outside `a-z0-9._-` into `-`.

**Run this startup yourself** at every session start and after a clear, a compaction or a
resume, whoever started you and whatever the first message says, before you act on it:

1. **Name yourself.** Skip this when `$TMUX_PANE` is empty. Your window's name is your
   name without `<machine>:`. Rename the window or the session only when its name differs.

   ```sh
   tmux set-option -p -t "$TMUX_PANE" @agent <your name>
   tmux display-message -p -t "$TMUX_PANE" 'window: #W, session title: #T'
   tmux rename-window -t "$TMUX_PANE" <your window name>
   ~/Documents/control/scripts/control-agents rename-self
   ```

   `rename-self` renames your harness session. When it refuses, leave the session's name
   as it is and go on.
2. **Load your rules,** each in full: `rule/agent` and `rule/memory`, and in a `control`
   folder `rule/control` too. In engram project `<machine>-control-rules`, `mem_search`
   the key, take the result whose `topic_key` equals it exactly, then
   `mem_get_observation` its ID. Without a `mem_search` tool, read
   `~/Documents/control/rules/<topic>.md` instead (`rule/agent` is `rules/agent.md`). If
   an entry is missing, stop and tell your control, or the user when you are machine
   control.
3. **Load your records** as `rule/agent` ("Your records") says, and run your environment's
   session-start skill if it has one. Then act on the message.
