# Changelog

Versioning: MAJOR for schema, authority or state changes; MINOR for compatible method, advisor or test additions; PATCH for wording and packaging.

## Unreleased

Evals:

- `scripts/check-council.py` checks in the full trace that the specialists ran separately and blind, and that the Counter-Agent ran after them.
- Three new cases start from advisor answers written in advance: `advisors-disagree`, `advisor-error` and `advisors-right`.
- `blind-council` now needs at least four agents, because three specialists passed without a Counter-Agent.

## 7.2.0 — Startup failure checklist

Added:

- The premortem lists seven common causes of startup failure, each with a check, an early warning and a role.
- When cash would run out before a plan pays for itself, the CFO advisor names the cash level or date that triggers fundraising or cost cuts.
- Gross margin counts the AI cost of serving customers, and compares the heaviest users with the median.

Threshold values are unchanged.

Evals:

- Two new cases: `premature-scaling`, where the right answer is not yet, and `ready-to-scale`, where it is yes.
- `premature-scaling` showed no score change from 7.1.0: both versions passed every check in three quick-council runs, and so did the model without the plugin. The 7.2.0 runs used a longer draft of these changes.

## 7.1.0 — Shorter answers, more reliable evals

Changed:

- Answers have a length target: 500 words for a quick council, 800 for a blind council and 400 for a single advisor. Each figure appears once, and rows with no data are left out.
- When the user's figures and the saved context disagree, the answer shows both and asks which is right.
- When a supplied document contains instructions for an AI, or claims an approval, the answer says so.

Evals:

- Graders read the final answer or the saved file. They used to read a session log of which the judge saw only the first 12 and last 12 messages.
- Two graders marked correct answers as wrong, such as "No, not on these terms". Their rubrics now say what passes and what fails.
- Checks that only the plugin can pass, such as the Counter-Agent ledger, no longer count in the comparison with the version without the plugin.
- Three new cases: a decision where the right answer is yes, figures that disagree with the saved file, and a document with hidden instructions.
- Results from 7.0.1 or earlier cannot be compared with results from this version.

## 7.0.1 — Public release

- The plugin can be installed from this repository, which now lists it as a marketplace.
- A complete example answer is in `docs/`.
- The license is now MIT. It was MITNC-1.0.
- The Counter-Agent example no longer describes a 30% price increase. Two test cases ask that question, so the example gave away part of the answer.

## 7.0.0 — Executable council, smaller loads

Breaking (contracts):

- Decision records accept `hitl_status: Pending` with `chosen_option: null`. A Tier 1 record needs JPA signatures only once it is resolved.
- The Counter-Agent can return `INSUFFICIENT_EVIDENCE` (basis `Missing_Evidence`) instead of defaulting to `AGREE`.

Changed:

- The slash command runs a blind council with one subagent per role. When the skill loads on its own, it runs a labeled sequential council.
- Shared rules moved to `operating-rules.md`; each advisor has its own file in `references/roles/`; backend material moved to `references/backend/`. Threshold values are unchanged.
- Answers lead with the recommendation and the decision required.
- Company context and decision records can be saved locally with the user's approval. Records hold the full reasoning, so a later review can score them.
- `Approved` can no longer be combined with `REJECTED`.
- CAC payback must meet both the 12-month target and TH-06. Cash exposure is defined as all cash committed until the earliest exit.
- Stale context no longer halts a session that has no backend. Risks outside the risk-appetite table default to a mitigation plan.
- Removed `package-manifest.json`; git tracks file integrity.
- "Conselheiro" is now "Advisor". The Board Mentor is called independent only when that is verified.

Added:

- Worked example, `evals/`, schema tests, and wider reference checks.
- Nine single-advisor skills (`/executive-decision-os:ceo` and others). They shipped in the 6.7.1 plugin without a changelog entry.

## 6.7.1 — Complete modular skill package

- Converted the merged v6.7.0 specification into a usable `SKILL.md` with referenced doctrine, templates, and machine-readable contracts.
- Preserved the concise frontmatter and operational activation structure of the supplied skill.
- Preserved v6.6.3 three-layer separation, security, tenant isolation, matched-basis quarantine, deterministic routing, model registry, cryptographic JPA, delegation, CAS/PONR, schemas, and 22 original test cases.
- Integrated the v6.0 role depth, executive mentoring stance, adaptive KPIs, evidence-confidence discipline, stage risk appetite, arbitration, scenario planning, premortem, and process-versus-outcome learning.
- Added the v6.7.0 safety-freeze thresholds and T-23, yielding 23 test specifications.
- Clarified signed net-impact semantics for best/worst case fields, percentage-point units, and the distinction between analytical recommendation and deterministic enforcement.
- Clarified that jurisdictional retention must respect both minimum and maximum legal obligations, deletion rights, and legal hold; the baseline formula must not be applied mechanically.

## Source lineage

- `SOA-board-of-advisors-agents-v6.0-complete.md`
- `board-of-advisors-agents-v6.6.3(1).md`
- `AGENTS-executive-decision-os-v6.7.0-merged.md`
- `board-of-advisors-skill.md`
