# Set up machine control

Creates `~/Documents/control`, the machine control repo, and its agent
`<machine>:control`. It has no parent to initiate it, so setup fills in its files.

## Steps

1. **Check.** If `~/Documents/control` exists, stop and tell the user; do not overwrite.
2. **Create the repo.**

   ```sh
   mkdir ~/Documents/control
   cd ~/Documents/control
   git init
   ```

3. **Copy templates.** Copy from this skill's directory:

   | Source                                      | Destination          |
   | ------------------------------------------- | -------------------- |
   | `templates/instructions/machine-control.md` | `AGENTS.md`          |
   | `templates/control.html`                    | `control.html`       |
   | `templates/control.data.js`                 | `control.data.js`    |
   | `templates/registries.data.js`              | `registries.data.js` |
   | `templates/gitignore`                       | `.gitignore`         |
   | `templates/instructions/control-section.md` | `control-section.md` |

   Then append `templates/instructions/control-section.md` to `AGENTS.md`, unchanged, and
   run `ln -s AGENTS.md CLAUDE.md`.

   Replace the values in the copies: `{{date}}` with today as `YYYY-MM-DD`, `{{home}}` with
   the home folder's path, `{{title}}` with `<MACHINE> Control` in capitals (`LZ49
   Control`), and `{{level}}` with `machine`.
4. **Fonts and scripts.** Follow "Point the control page at PragmataPro" and "Install
   scripts" in `references/operations.md`.
5. **Memory.** Follow "Set up a level's engram project" in `references/memory.md` with
   project name `<machine>-control`, then "Seed the rule entries" in the same file.
6. **ACE.** Follow "Onboard into ACE" in `references/operations.md`.
7. **Lodge downstream planning.** Add an Agent Backlog row to `control.data.js` (group
   `todo`): item "Plan downstream controls (`control` skill, `references/operations.md`)",
   agent `<machine>:control`, source the user's request, next "after first start".
8. **Commit** everything with a message naming the skill revision
   (`git -C <this skill's repo> rev-parse --short HEAD`).
9. **Leave the start to the user.** Add to the completion report: "Start machine control: in
   a tmux window, `cd ~/Documents/control` and start a new session the way you start
   agents on this machine. It names itself on your first message. Then ask it to run its
   backlog row 'Plan downstream controls'."

## Done when

The completion list in `SKILL.md` holds. With engram, each rule entry loads by exact topic
key from project `<machine>-control-rules`, and no `rules/` folder exists. Without engram,
`rules/` holds the rule files.
