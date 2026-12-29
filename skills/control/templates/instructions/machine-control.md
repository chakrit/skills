# Machine control

This repo holds the machine's coordination records and, on a machine without engram, the
rule files. It holds no application code.

## Records

- `control.html`: the page the user checks, rendered from `control.data.js` and
  `registries.data.js`. Update the page by editing only those two files.
- `control.data.js`: tasks, what needs the user, the agent backlog, links to org controls.
- `registries.data.js`: org controls, port blocks and heavy-job slots.
- `control-section.md`: the `## Control` section, read by agents whose harness has no local
  instruction file.
- `rules/`: the live rule files, only on a machine without engram.

Commit completed coordination work as it happens.
