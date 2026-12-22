# Backend Thresholds

Same unit convention as `references/threshold-registry.md` §1. Only a trusted backend can measure or enforce these.

| ID | Parameter | Operator | Value (`<6m` / `>=6m` runway unless noted) | Unit | Effect | Owner | Review |
|---|---|---:|---:|---|---|---|---|
| TH-08 | `run_token_budget_cap` | `<=` | `120000` | tokens / Track 2 run | Maximum token budget | CTO  | Quarterly |
| TH-12A | `retention_scratch_days` | `==` | `0` | days post-run | Purge scratchpads at terminal state unless legal hold | CTO  | Quarterly |
| TH-12B | `retention_checkpoint_days` | `>=` | `30` | days baseline | Minimum baseline checkpoint retention, subject to approved jurisdictional policy | CTO  | Quarterly |
| TH-12C | `retention_audit_days` | `>=` | `365` | days baseline | Minimum baseline audit log retention, subject to approved jurisdictional policy | CLO  | Quarterly |
| TH-12D | `retention_decision_log_days` | `>=` | `1825` | days baseline | Minimum baseline DecisionLog/JPA retention, subject to approved jurisdictional policy | CLO  | Quarterly |
| TH-13 | `budget_early_halt_pct` | `>=` | `85` | % of TH-08 | Stop further deliberation and escalate to HITL | CTO  | Quarterly |
| TH-15 | `model_registry_validity_days` | `<=` | `90` | days | Maximum Confidential approval validity before revalidation | CTO  | Quarterly |
| TH-16A | `schema_compliance_freeze_pct` | `<` | `95` | % first-pass compliance | Safety-freeze condition | CTO  | Quarterly |
| TH-16B | `unverified_claim_freeze_pct` | `>` | `10` | % external claims | Safety-freeze condition | CTO / Board Mentor  | Quarterly |
| TH-16C | `safety_freeze_observation_runs` | `>=` | `5` | consecutive Track 2 runs | Rolling observation window for TH-16A/B | CTO  | Quarterly |

**Operational quality targets (not freeze thresholds):** first-pass schema compliance `>=98%`; unverified external claim rate `<5%`. Freeze conditions are deliberately less stringent operational failure thresholds (below 95% / above 10%) across the latest five consecutive Track 2 runs.
