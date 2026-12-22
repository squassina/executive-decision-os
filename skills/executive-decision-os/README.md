# Executive Decision OS: main skill

- `SKILL.md`: council workflow and output order.
- `references/`: decision doctrine. `references/roles/` holds one file per advisor, shared by the council and the single-advisor skills.
- `references/backend/` and `assets/decision-contracts.schema.json`: specification for an optional enforcement backend. Nothing in this package implements it, and its 23 regression tests have not been run against one.

Install the whole plugin; the single-advisor skills read files from this folder. Usage is in the plugin's root README.
