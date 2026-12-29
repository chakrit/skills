# Registries

A registry is a file a control keeps to track something shared: who exists, which ports
are taken, who holds a heavy-job slot. Agents read it; `scripts/control-agents` does not.
The templates are starting points; create another registry when you have something else
shared to track.

| Registry                        | Owner           | Tracks                                              |
| ------------------------------- | --------------- | --------------------------------------------------- |
| `registries.data.js`: orgs      | machine control | org slug, Status, GitHub orgs                       |
| `registries.data.js`: ports     | machine control | port blocks granted to org controls                 |
| `registries.data.js`: heavyJobs | machine control | heavy-job slots and their holders                   |
| `registries/projects.md`        | org control     | project slug, Status                                |
| `registries/ports.md`           | org control     | blocks granted to projects, single service ports    |

1. Hold coordination facts only. Knowledge goes where `templates/rules/memory.md` says.
2. Update a registry in the same commit as the change it records.
3. A child asks its control to change the control's registry. It never edits it directly.
4. Status records whether the parent accepted the agent's setup report. It is not live
   state.

Machine control's `control.html` shows its registries. An org control's page does not.
`templates/rules/control.md` ("Ports and heavy-job slots") says how grants flow. Example
sizes: 100 ports per org, 20 per project.
