# Rules: memory

Engram entry `rule/memory` in project
`<machine>-control-rules` (without engram, the file
`~/Documents/control/rules/memory.md`). Memory rules for every agent at every level.
Machine control owns this entry.

## Where things go

Engram first. Use files only for what must be read by path or shown on a page.

| What                                                       | With engram (recommended)                | Without engram                            |
| ---------------------------------------------------------- | ---------------------------------------- | ----------------------------------------- |
| Rule entries                                               | engram project `<machine>-control-rules` | `~/Documents/control/rules/<topic>.md`    |
| An agent's grant: rulings about it, a project's port block | engram, `control/grant` in its project   | `### Grant` in its `## Control` section   |
| Session saves, ledgers, temporary state kept between steps | engram, the agent's project              | the save skill's files, or `memory/`      |
| Knowledge and findings an agent recalls when relevant      | engram, the level's project              | `memory/<topic>.md` in the level's folder |
| Decisions and their reasoning, beyond the quoted ruling    | engram, the level's project              | `memory/<topic>.md`                       |
| Agents' state reports                                      | engram, the reporting agent's project    | `memory/<topic>.md`                       |
| Done tasks, once they leave `control.data.js`              | engram, the control's project            | `memory/done-<yyyy-mm>-<slug>.md`         |
| Registries (ports, heavy-job slots, members)               | files in the control's repo              | files in the control's repo               |
| Live tasks and Needs Attention                             | `control.data.js`                        | `control.data.js`                         |
| About one component repo                                   | that repo's own docs tree                | that repo's own docs tree                 |

A component repo's docs travel with its clone, so knowledge about one repo goes in that
repo's docs, following the repo's own convention and the environment's docs skill.
If the repo has no docs tree, ask the user before setting one up. If the user declines,
save it in the project's engram project with topic key `<repo>/<subject>`, or in
`memory/<repo>-<subject>.md` without engram.

Check once per session whether engram is available: the `mem_search` tool exists. The
`engram` binary alone is not enough; rules load only through the MCP tools. Use one way
for the whole session.

## Engram projects

All projects share one store per machine. Every name starts with the machine, like
agent names, so two machines' stores never share a project name.

| Project                     | Holds                                   | Writers                                  |
| --------------------------- | --------------------------------------- | ---------------------------------------- |
| `<machine>-control-rules`   | the rule entries and a rules index      | machine control                          |
| `<machine>-control`         | machine control's memory                | machine control                          |
| `<machine>-<org>`           | one org control's memory                | that org control                         |
| `<machine>-<org>-<project>` | one project agent's memory              | that project agent                       |

The project says where an entry lives; the topic key names it inside the project. Save
at the narrowest level the knowledge applies to. To read another level's knowledge,
search all projects instead of copying it into your own.

If a rule entry has no result with its exact key, stop the work it governs and tell your
control, or the user when you are machine control. A machine with engram has no rule files
to fall back to; never work from what you remember of a rule.

## Finding what is known

Before concluding something is new, `mem_search` with the area and identifiers (search all
projects when the subject may belong to another level), or search `memory/` with
`grep -rn` without engram.

## Saving

Save when you finish a task, before a handoff, and when you are asked to. Report what you
saved and where. Save deliberately; nothing saves on its own.

With engram, every save lands in engram. Follow your environment's save skill for what to
write, but where it names a file, such as a session file, a ledger or a state note, write
the same content to engram under the topic keys below. Files for throwaway output of the
current step are fine. Without engram, use the save skill's own files or a `memory/` file.

Use engram's MCP tools and CLI only; never install an engram plugin or hooks.

- **Search before saving.** Amend the existing entry or file on a subject instead of
  writing a second one.
- **Give it a topic key** from this table. A save under an existing key replaces that
  entry, so pick the key for what should be replaced and what should not. Without
  engram, the file name is the topic key with `/` replaced by `-`:
  `memory/ports-allocation.md`.

  | Kind                                               | Topic key                     | Type        |
  | -------------------------------------------------- | ----------------------------- | ----------- |
  | Knowledge and findings                             | `<area>/<subject>`            | any fitting |
  | Knowledge about a repo with no docs tree           | `<repo>/<subject>`            | any fitting |
  | A decision and its reasoning                       | `decision/<subject>`          | `decision`  |
  | The reasoning behind one repo's decision           | `<repo>/decision-<subject>`   | `decision`  |
  | An agent's grant (amend by ID)                     | `control/grant`               | `config`    |
  | Session save (replaces the last)                   | `session/<agent-name>`        | `manual`    |
  | Session ledger (amend, never a second entry)       | `session/<agent-name>-ledger` | `manual`    |
  | An agent's latest state report (replaces the last) | `status/<agent-name>`         | `manual`    |
  | A done task (never re-saved)                       | `done/<yyyy-mm>/<slug>`       | `manual`    |

- **Never use a `rule/` key** outside the rules project. `rule/` names rule entries
  only.
- **Lead the title with search terms** (repo, environment, identifiers) and end the
  body with a `Keywords:` line of synonyms and error strings.
  Search matches substrings only.
- **Cite sources** by repo-relative path or commit hash.

## Amending a rule entry

Only machine control amends rule entries, for a ruling from the user or a proposal
the user approves. Find the entry's ID by its exact topic key, then call `mem_update` with
that ID and `expected_project: <machine>-control-rules`. Append the user's quoted ruling
with its date to the entry's "Rulings" section, adding the section at the end if it is
missing. Never re-save a rule by topic key: a mistyped key or project creates a second
entry instead of replacing the rule. Without engram, edit the file in
`~/Documents/control/rules/` and commit it with the quoted ruling in the message.
