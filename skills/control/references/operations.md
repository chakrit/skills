# Control operations

Shared procedures the setup references call. The procedures controls run on agents every
day live in `templates/rules/handling-agents.md`, which machine setup seeds as engram entry
`rule/handling-agents`.

## Place the control section

The `## Control` section holds no values: the agent works out its name from its folder, so
the text is the same for every agent. Copy it unchanged from `templates/instructions/`:

| Folder                                                      | Text                 | Goes in                                             |
| ----------------------------------------------------------- | -------------------- | --------------------------------------------------- |
| a repo with no remote: every control, every project wrapper | `control-section.md` | the end of `AGENTS.md`                              |
| a repo with a remote; the harness reads a local file        | `control-section.md` | that local file; for Claude Code, `CLAUDE.local.md` |
| a repo with a remote; the harness reads none (Codex, pi)    | `control-pointer.md` | the end of the committed instruction file           |

- Add a local instruction file to `.git/info/exclude`, so it is never committed.
- The pointer is short because teammates see it. It sends the agent to the copy of the
  section in `~/Documents/control/`, and does nothing on a machine without that file.
- Codex and pi read `AGENTS.override.md` instead of `AGENTS.md`, not on top of it, so it is
  no local file for this purpose.
- Setup writes only into a file it creates. When the instruction file already exists, leave
  it: the agent adds the text itself when it is initiated.

## Install scripts

Copy this skill's `scripts/` into the control repo as `scripts/`. To refresh later, copy the
skill's `scripts/` again and review the diff before committing.

The script runs through `uv`. Check `command -v uv`. If it prints nothing, do not
install it; add this line to the completion report: `uv missing: install uv before
using scripts/control-agents`.

## Point the control page at PragmataPro

`control.html` loads PragmataPro from its font files with `file://` URLs, because
Safari does not let a page use a user-installed font by name. The template's four
`@font-face` URLs name the files of one install; check them on this machine after
copying the page. Never copy font files into the control repo or the skill.

1. List the installed files: `ls ~/Library/Fonts /Library/Fonts`, and look for names
   starting with `PragmataPro`.
2. If they are installed, set each `@font-face` URL in `control.html` to the matching
   file's absolute `file://` path: regular and bold of PragmataPro, regular and bold
   of PragmataPro Mono. File names carry a version (`PragmataProR_09.ttf`), so match
   the installed version.
3. If PragmataPro is not installed, delete the four `@font-face` rules; the page falls
   back to Iosevka Charon.

## Plan downstream controls

The new machine or org control runs this itself, after its setup or initiation. It
finds the folders one level down that should get their own control, so the structure
is complete rather than set up one folder at a time. Machine setup lodges it as an
Agent Backlog row in machine control's `control.data.js`, and the user asks machine
control to run it; machine control sends it to an org control as a task after
initiating it.

1. **Scan** the new control's level:
   - **Machine control:** every folder `~/Documents/<name>/` except `control` that
     holds git repos (`find ~/Documents/<name> -maxdepth 3 -name .git`). Its org
     control is `~/Documents/<name>/control`.
   - **Org control:** every folder `~/Documents/<org>/<name>/` except `control` that is
     a git repo or holds git repos. Each one is a project.
   - Classify each by your own registry (`orgs` in `registries.data.js`, or
     `registries/projects.md`), never by the folder's files: a row with Status
     `initiated`, or for an org `archive`, needs nothing; anything else is a candidate for
     "Initiate an agent", which runs the setup first when the folder needs it.
   - Suggest the folder name as `<org>` or `<project>`. For an org, suggest the GitHub
     org from its repos' remotes; flag the user only when you cannot find it. For a
     folder holding several repos, suggest their remotes as `repos.txt` lines.
   - Skip folders without git repos and list them as skipped.
2. **Check authorization.** If the user already asked for downstream setup ("set up
   all the orgs", "do the projects too"), quote those words and continue. Otherwise
   send the user the candidate list with the suggested names, and ask which to set up.
   Wait for the user's answer. Never move or rename a folder the user has not named.
3. **Lodge.** Add one Agent Backlog entry per approved candidate in the new control's
   `control.data.js`, with the user's quoted words as the source. Commit.
4. **Do.** Run "Initiate an agent" for each approved candidate, one at a time.
   Mark each backlog entry done with its commit hash.

## Onboard into ACE

Run this in every folder a setup puts in place. ACE is preferred where it exists and never
required. An environment may use its own CLI and init skill in place of `ace` and
`ace-init`, so never assume the plain ACE names: use the school and init skill your own
environment uses, from your instruction file, your school or the user's words. Ask the
user when either is unclear.

1. If your environment has no school, skip this section; the setup is complete without
   ACE.
2. In the folder, set up the school in a visible tmux pane with the command your
   environment uses for it; prefer ACE's own where `ace` is installed. It may ask for
   authentication; tell the user which pane waits for input.
3. For machine control, run the init skill in its folder to finish onboarding and
   commit the files it writes. Every other agent runs its own at its first start; the
   initiation message names it.
