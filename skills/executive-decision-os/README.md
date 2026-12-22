# Executive Decision OS — Skill Package v6.7.1

A modular, platform-neutral skill for executive decision support. Consolidates the operational shape of the supplied `board-of-advisors-skill.md`, the architecture and enforcement semantics of v6.6.3, and the executive mentoring / methodology depth of v6.0 Complete through the v6.7.0 integrated specification.

## Package layout

- `SKILL.md` — concise activation instructions, workflow, boundaries, routing behavior, output standard, and reference map.
- `references/` — complete working doctrine: governance, methodology, advisor mandates, finance, thresholds, enforcement boundaries, schemas/invariants, QA, and templates.
- `assets/decision-contracts.schema.json` — root JSON Schema Draft 2020-12 for the four decision artifacts.

## Install

Copy the entire `executive-decision-os-skill-v6.7.1` directory into the target platform's skill directory, preserving the relative paths. The platform should load `SKILL.md` and permit the skill to read the adjacent `references/` and `assets/` files.

## Runtime modes

1. **Skill-only / single-provider:** structured analysis with `[NON_INDEPENDENT_STRUCTURED_ANALYSIS]`; no claims of deterministic security, routing, cryptographic JPA, persistence, or execution.
2. **Multi-model with verified Registry:** blind Council, Counter-Agent, and Mentor roles with provider-independence evidence.
3. **Integrated deployment:** trusted backend performs tenant isolation, sanitization, schema validation, deterministic routing, JPA, CAS/PONR, persistence, retention, execution, reconciliation, and compensation. The skill remains the Decision Intelligence Layer.

## Versioning

- Skill package: `6.7.1` (modular skill packaging and documentation corrections).
- Normative functional baseline: `6.7.0`.
- Underlying architecture and state machine: retained from `6.6.3`.

## Validation status

- JSON Schema parses as JSON and passes JSON Schema Draft 2020-12 meta-schema validation.
- Markdown references and local links are checked in this package.
- 23 test cases are specified; they are **not claimed as executed or passed** against a real Trusted Enforcement Layer. A real backend, fixture suite, and human sign-offs are required.
