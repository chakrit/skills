# Set up a project agent

Puts the project folder `~/Documents/<org>/<project>` in place for its agent
`<machine>:<org>:<project>`. The agent takes over its own files at its first start. A
single-repo project's folder is that repo. A project with several repos gets a local
wrapper repo that holds them as plain clones.

## Steps

1. **Check.** The org control must exist at `~/Documents/<org>/control`; if not, run
   `references/setup-org.md` first. Never replace or edit an existing file in the project
   folder.
2. **Work out the names.** `<project>` is the user's short name for the project. The user's
   request usually holds it and the project's repos; otherwise find them from the
   environment (the folder's repos and their remotes, `gh`). Flag the user only when you
   cannot settle one.
3. **Get the folder.** Use it when it exists. Otherwise clone the repo there for a
   single-repo project, or create the folder for a project with several. Run `git init`
   when the folder is not a git repo. A wrapper stays local: never add a remote unless the
   user asks.
4. **ACE.** Follow "Onboard into ACE" in `references/operations.md`.
5. **Copy the wrapper's templates,** only for a project with several repos, as they are and
   each only when its destination is missing:

   | Source                                      | Destination       |
   | ------------------------------------------- | ----------------- |
   | `templates/instructions/project-wrapper.md` | `AGENTS.md`       |
   | `templates/gitignore`                       | `.gitignore`      |
   | `templates/project/repos.txt`               | `repos.txt`       |
   | `templates/project/clone-repos`             | `bin/clone-repos` |

   Copy `AGENTS.md` only when the folder has neither `AGENTS.md` nor `CLAUDE.md`, then run
   `ln -s AGENTS.md CLAUDE.md`. Run `chmod +x bin/clone-repos`.
6. **Put the `## Control` section in place** as `references/operations.md` ("Place the
   control section") says.
7. **Initiate.** If you came here from "Initiate an agent", return there. If you are the
   org control, follow it now, in `rule/handling-agents`. Otherwise add to the completion
   report: "Ask `<machine>:<org>:control` to initiate `<machine>:<org>:<project>`."

## Done when

The completion list in `SKILL.md` holds.
