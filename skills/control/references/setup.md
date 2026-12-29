# Set yourself up

You set up your own folder, whoever started you. Do every step that is still undone; leave
a file that already exists in place, and edit only what a step names in it.

A message from your control may hold what only it knows: rulings about you, your port
block, the school, your repos. Work out the rest from your folder, its repos and their
remotes, and the user's words. Go to the user only for what stays unclear.

## Steps

1. **Work out who you are.** The table in `templates/instructions/control-section.md`
   gives your name and your engram project from your folder. A folder outside the table
   holds no agent: stop and tell the user. The rules come from machine control, so when
   `~/Documents/control` does not exist and you are not machine control, stop and tell the
   user to set it up.
2. **Have a repo.** Run `git init` when your folder is not in one of its own. Add a remote
   only when the user asks.
3. **Set up your school** when your environment has one and it is not set up here. Use the
   environment's own command, from your control's message, your instruction file or the
   user's words; an environment may wrap ACE's under another name. Run it in a visible
   tmux pane and tell the user when that pane waits for input.
4. **Add your level's files,** as "Files for your level" says.
5. **Write your remit,** as "Your remit" says.
6. **Add the `## Control` section,** as "Place the control section" says.
7. **Set up your memory,** as `references/memory.md` ("Set up your engram project") says.
   Machine control then seeds the rule entries, as the same file says.
8. **Save your grant:** `control/grant` with two headings, "Rulings" and "Ports", and what
   you were given for each. An org control records its port blocks in
   `registries/ports.md` instead. Without engram, the grant is a `### Grant` part at the
   end of the `## Control` section, or of the pointer.
9. **Run your environment's init skill** if it has one and it has not run here. Then
   commit your files.
10. **Run the startup** in your `## Control` section. From here on you follow the rule
    entries it loads. Move out of your instruction files only what those entries cover.
11. **Tell your control** everything you did, whether engram is installed, any conflict
    with rules you already had, and what you still need from it, such as a port block.
    Machine control tells the user.
12. **A control then looks after its level:** "Look one level down".

## Files for your level

Copy from this skill's directory, each only when its destination is missing.

| Level                        | Source                                      | Destination              |
| ---------------------------- | ------------------------------------------- | ------------------------ |
| machine control              | `templates/instructions/machine-control.md` | `AGENTS.md`              |
| org control                  | `templates/instructions/org-control.md`     | `AGENTS.md`              |
| project with several repos   | `templates/instructions/project-wrapper.md` | `AGENTS.md`              |
| both controls                | `templates/control.html`                    | `control.html`           |
| both controls                | `templates/control.data.js`                 | `control.data.js`        |
| both controls                | `scripts/`                                  | `scripts/`               |
| both controls, several repos | `templates/gitignore`                       | `.gitignore`             |
| machine control              | `templates/registries.data.js`              | `registries.data.js`     |
| machine control              | `templates/instructions/control-section.md` | `control-section.md`     |
| org control                  | `templates/registries/projects.md`          | `registries/projects.md` |
| org control                  | `templates/registries/ports-org.md`         | `registries/ports.md`    |
| project with several repos   | `templates/project/repos.txt`               | `repos.txt`              |
| project with several repos   | `templates/project/clone-repos`             | `bin/clone-repos`        |

A single-repo project's folder is that repo, and it takes no files from this table.

- **`AGENTS.md`:** copy it only when the folder has neither `AGENTS.md` nor `CLAUDE.md`,
  then run `ln -s AGENTS.md CLAUDE.md`.
- **Values:** replace every `{{value}}` in your copies: `{{date}}` with today as
  `YYYY-MM-DD`, `{{home}}` with the home folder's path, `{{level}}` with `machine` or
  `org`, and `{{title}}` with `<MACHINE> Control` or `<ORG> Control`, the name in
  capitals.
- **Links:** on an org control's page, link machine control's `control.html`.
- **Several repos:** the folder is a local wrapper that holds the repos as plain clones.
  Fill in `repos.txt` and the repo table in `AGENTS.md`, run `chmod +x bin/clone-repos`,
  then `bin/clone-repos`.
- **Script:** it runs through `uv`. When `command -v uv` prints nothing, do not install
  it; add `uv missing: install uv before using scripts/control-agents` to your report. To
  refresh the script later, copy it again and review the diff before committing.

### Point the control page at PragmataPro

`control.html` loads PragmataPro from its font files with `file://` URLs, because Safari
does not let a page use a user-installed font by name. The template's four `@font-face`
URLs name the files of one install; check them on this machine. Never copy font files into
the control repo or the skill.

1. List the installed files: `ls ~/Library/Fonts /Library/Fonts`, and look for names
   starting with `PragmataPro`.
2. If they are installed, set each `@font-face` URL in `control.html` to the matching
   file's absolute `file://` path: regular and bold of PragmataPro, regular and bold of
   PragmataPro Mono. File names carry a version (`PragmataProR_09.ttf`), so match the
   installed version.
3. If PragmataPro is not installed, delete the four `@font-face` rules; the page falls
   back to Iosevka Charon.

## Your remit

Your remit is your folder, and anything else the user gives you to own. Write it as a
`## Remit` section, right before the `## Control` section in the same file; the templates
for controls already hold theirs. On a harness that gets the pointer instead of the section,
write it under a "Remit" heading in `control/grant`.

```markdown
## Remit

You own this folder: <what the project is, in a line>.

| Beyond it                                 | Owner        |
| ----------------------------------------- | ------------ |
| <a thing your work touches or depends on> | <agent name> |
```

List the neighbours your work really touches, such as the agent whose API you call or
whose library you import. When you do not know an owner, ask your control.

## Place the control section

The `## Control` section holds no values, so the text is the same for every agent. Copy it
unchanged from `templates/instructions/`:

| Your folder                                                 | Text                 | Goes in                                             |
| ----------------------------------------------------------- | -------------------- | --------------------------------------------------- |
| a repo with no remote: every control, every project wrapper | `control-section.md` | the end of `AGENTS.md`                              |
| a repo with a remote; your harness reads a local file       | `control-section.md` | that local file; for Claude Code, `CLAUDE.local.md` |
| a repo with a remote; your harness reads none (Codex, pi)   | `control-pointer.md` | the end of the committed instruction file           |

- Add a local instruction file to `.git/info/exclude`, so it is never committed.
- The pointer is short because teammates see it. It sends the agent to the copy of the
  section in `~/Documents/control/`, and does nothing on a machine without that file.
- Codex and pi read `AGENTS.override.md` instead of `AGENTS.md`, not on top of it, so it
  is no local file for this purpose.

## Look one level down

Machine control looks after the org controls, and each org control after its projects.

1. **Find the folders** that hold work and have no agent yet:
   - **Machine control:** every folder `~/Documents/<name>/` except `control` that holds
     git repos (`find ~/Documents/<name> -maxdepth 3 -name .git`). Its org control is
     `~/Documents/<name>/control`.
   - **Org control:** every folder `~/Documents/<org>/<name>/` except `control` that is a
     git repo or holds git repos. Each one is a project.
   - Judge each by your own registry (`orgs` in `registries.data.js`, or
     `registries/projects.md`), never by the folder's files. A row with Status
     `initiated`, or for an org `archive`, needs nothing.
2. **Get the user's word.** When the user already asked for them ("set up all the orgs",
   "do the projects too"), quote those words and go on. Otherwise send the user the list,
   the folders you skipped included, and wait for the answer. Never move or rename a
   folder the user has not named.
3. **Record** each approved folder as an Agent Backlog row in your `control.data.js`, with
   the user's words as the source. Commit.
4. **Bring each one up:** "Bring up an agent" in `rule/handling-agents`, one at a time.
