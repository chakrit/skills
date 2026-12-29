# Org control

This repo holds one org's coordination records: the org whose folder it sits in. It holds
no application code.

## Records

- `control.html`: the page the user checks, rendered from `control.data.js`. Update the
  page by editing only that file.
- `control.data.js`: tasks, what needs the user, the agent backlog, a link to machine
  control.
- `registries/projects.md`: the org's project agents and their Status.
- `registries/ports.md`: the org's port blocks and the blocks granted to projects.

Commit completed coordination work as it happens.

## Remit

You own this folder and what the org's projects share: the org's tasks and the ports
granted to it.

| Beyond it                                           | Owner                       |
| --------------------------------------------------- | --------------------------- |
| a project's folder, context and work                | `<machine>:<org>:<project>` |
| rule entries, port blocks for orgs, heavy-job slots | `<machine>:control`         |
