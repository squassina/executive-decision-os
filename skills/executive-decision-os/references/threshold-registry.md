# Canonical Threshold Registry and Routing Rules

## 1. Unit convention

All `%` and `_pct` values are stored as **percentage points**: `5` means `5%`; `0.05` is not the canonical representation. Percentage-point calculations must be consistent end-to-end. Months, days, hours, tokens, and ratios use their stated units.

Thresholds select analytical rigor and enforce operating guardrails. They do not themselves authorize or prohibit a human decision. Human Authority retains approval/rejection. The Trusted Enforcement Layer must evaluate these values deterministically; an LLM may only provide a provisional analysis when no router exists.

## 2. Canonical registry

| ID | Parameter | Operator | Value (`<6m` / `>=6m` runway unless noted) | Unit | Effect | Owner | Review |
|---|---|---:|---:|---|---|---|---|
| TH-01 | `quarantine_divergence_pct` | `>` | `5` | percentage points | Matched-basis Tier 1/Tier 2 divergence above 5% -> quarantine | CFO  | Quarterly |
| TH-02 | `context_staleness_days` | `>` | `14` (or `2x` connector cadence) | days | Manual context/connector stale -> `[SYNC_STALE]` | Context Owner  | Quarterly |
| TH-03A | `track2_cash_exposure_pct` | `>=` | `5` / `10` | % of unrestricted cash | Mandatory Track 2 | CFO  | Quarterly |
| TH-03B | `track2_commitment_months` | `>` | `3` / `6` | months | Mandatory Track 2 | CFO  | Quarterly |
| TH-03C | `track2_reversibility_floor` | `IN` | `Low`, `Medium` | enum | Non-high reversibility -> Track 2 | CEO  | Quarterly |
| TH-03D | `track2_exit_cost_pct` | `>=` | `3` | % of unrestricted cash | Mandatory Track 2 | CFO  | Quarterly |
| TH-04 | `track2_capacity_pct` | `>=` | `15` / `20` | % Net Real Capacity | Mandatory Track 2 | COO  | Quarterly |
| TH-05 | `projected_utilization_gate_pct` | `>` | `85` | % Net Real Capacity | Blocks new Layer 1/custom scope unless equal or greater hours freed | COO  | Quarterly |
| TH-06 | `payback_runway_ratio` | `<=` | `50` | % runway | Payback <=50% passes this guardrail; payback >50% -> classify as `Structural` | CFO | Quarterly |
| TH-07 | `deliberation_round_cap` | `<=` | `2` | rounds | Maximum 2 synthesis rounds; stop after Round 1 if no material change | Orchestrator  | Quarterly |
| TH-08 | `run_token_budget_cap` | `<=` | `120000` | tokens / Track 2 run | Maximum token budget | CTO  | Quarterly |
| TH-09 | `decision_overdue_days` | `>` | `7` | days after review date | Mark decision `Delayed` | CEO  | Quarterly |
| TH-10 | `max_client_concentration_pct` | `>` | `30` | % revenue | Mandatory concentration mitigation plan | CRO  | Quarterly |
| TH-11A | `delegation_max_cash_pct` | `<` | `3` / `5` | % of unrestricted cash | Maximum exposure eligible for Track 1 charter | CFO  | Quarterly |
| TH-11B | `delegation_max_capacity_pct` | `<` | `10` | % Net Real Capacity | Maximum capacity eligible for Track 1 charter | COO  | Quarterly |
| TH-11C | `delegation_max_unwind_days` | `<=` | `14` / `30` | days | Maximum unwind period eligible for Track 1 charter | CEO  | Quarterly |
| TH-12A | `retention_scratch_days` | `==` | `0` | days post-run | Purge scratchpads at terminal state unless legal hold | CTO  | Quarterly |
| TH-12B | `retention_checkpoint_days` | `>=` | `30` | days baseline | Minimum baseline checkpoint retention, subject to approved jurisdictional policy | CTO  | Quarterly |
| TH-12C | `retention_audit_days` | `>=` | `365` | days baseline | Minimum baseline audit log retention, subject to approved jurisdictional policy | CLO  | Quarterly |
| TH-12D | `retention_decision_log_days` | `>=` | `1825` | days baseline | Minimum baseline DecisionLog/JPA retention, subject to approved jurisdictional policy | CLO  | Quarterly |
| TH-13 | `budget_early_halt_pct` | `>=` | `85` | % of TH-08 | Stop further deliberation and escalate to HITL | CTO  | Quarterly |
| TH-14 | `charter_review_days` | `<=` | `90` | days | Maximum Delegation Charter validity before re-approval | Human Decider  | Quarterly |
| TH-15 | `model_registry_validity_days` | `<=` | `90` | days | Maximum Confidential approval validity before revalidation | CTO  | Quarterly |
| TH-16A | `schema_compliance_freeze_pct` | `<` | `95` | % first-pass compliance | Safety-freeze condition | CTO  | Quarterly |
| TH-16B | `unverified_claim_freeze_pct` | `>` | `10` | % external claims | Safety-freeze condition | CTO / Board Mentor  | Quarterly |
| TH-16C | `safety_freeze_observation_runs` | `>=` | `5` | consecutive Track 2 runs | Rolling observation window for TH-16A/B | CTO  | Quarterly |

**Operational quality targets (not freeze thresholds):** first-pass schema compliance `>=98%`; unverified external claim rate `<5%`. Freeze conditions are deliberately less stringent operational failure thresholds (below 95% / above 10%) across the latest five consecutive Track 2 runs.

**Methodological constants, not thresholds:** four Decision Quality criteria; 20-decision exploratory benchmark; up to three model families A/B/C; 6–13 week cycle; seven-day JPA cooling-off brief.

## 3. Deterministic routing precedence

The Trusted Enforcement Layer must apply this order. Do not route by LLM discretion.

### Step 1 — Context integrity

- Check that every metric required to evaluate this decision's route is present and fresh.
- Staleness beyond TH-02 or matched-basis divergence beyond TH-01 -> `QUARANTINED_HALT` pending reconciliation.
- Missing required trigger metrics -> no autonomous Track 1 eligibility; return a fail-closed status requiring context completion / human review. Do not label a technically valid quarantine unless the trusted router uses that state for missing metrics.
- Never substitute invented values or assume stale values remain valid.

### Step 2 — Tier 1 override

If `authority_tier == "Tier_1_JPA"`, route to Track 2 and require the cryptographic JPA protocol regardless of cash/capacity percentage.

### Step 3 — Track 2 trigger check (OR)

`Track_2_Required = (cash_exposure_pct >= TH-03A) OR (commitment_months > TH-03B) OR (reversibility IN TH-03C) OR (exit_cost_pct >= TH-03D) OR (capacity_share_pct >= TH-04) OR (inputs_ambiguous == true)`

If true, route to `TRACK_2`.

### Step 4 — Track 1 charter eligibility (AND)

`Track_1_Eligible = (cash_exposure_pct < TH-11A) AND (capacity_share_pct < TH-11B) AND (unwind_days <= TH-11C) AND (commitment_months <= TH-03B) AND (reversibility == "High") AND (exit_cost_pct < TH-03D) AND (active_non_expired_charter_match == true)`

If and only if all conditions are verified true, the router may route to `TRACK_1`.

### Step 5 — Fail-safe default

All remaining commitments route to `TRACK_2`. A missing/expired/unverified charter is not an eligible charter. The LLM cannot claim that an active charter exists without trusted verification.

### Unacceptable risk — any track

Threat to solvency; unmitigated legal, privacy, security, or regulatory breach; single-client concentration above TH-10 without mitigation; or irreversible existential downside -> recommend `HOLD` or `REJECTED` for Human Authority. A model may recommend the hold; a trusted mechanism must enforce execution blocks.

## 4. Materiality filter

Purely informational requests and minor tactical support (for example wording edits or routine scheduling) do not require the full council when no material commitment, risk, or cross-functional dependency exists. This filter adjusts analysis depth only. It cannot bypass JPA, HITL, a valid charter, deterministic route, data security, or execution authorization.
