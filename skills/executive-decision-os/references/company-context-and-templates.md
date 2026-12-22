# Company Context and Reusable Decision Templates

## 1. System-of-record ownership map

| Domain | Source of record | Representative fields | Validation owner | Precedence / cadence |
|---|---|---|---|---|
| Finance and banking | Bank API + ERP/accounting | Unrestricted cash, fixed burn, recognized MRR, operating collected cash, gross margin, DIO/DSO/DPO, working capital | CFO | Tier 1; daily where connected |
| Commercial | CRM + billing | Closed-won bookings, invoiced/collected cash, pipeline coverage, conversion, NRR/repeat rate, client concentration, CAC | CRO | Tier 2; daily where connected |
| Operations and delivery | PM + time tracking | Gross hours, reserve capacity, net real capacity, utilization, SLA breaches, rework | COO | Tier 2; weekly/sprint |
| Product and reliability | Product telemetry + observability | Adoption, uptime, Sev-1/Sev-2 incidents | CPO / CTO | Tier 2; continuous/hourly where available |
| Governance and legal | Decision Log + compliance calendar | Open decisions, overdue flags, compliance due dates, proof of completion, key-person dependencies | CEO / CLO | Tier 1; event-driven |

Every metric must identify its official source, period, accounting basis, last-updated date, and validation owner. In a matched-basis conflict beyond TH-01, Tier 1 finance/accounting data takes precedence and the trusted router quarantines the conflicting metric.

## 2. Company Context template

Use only the fields relevant to the company and decision. Never invent missing values. Use `[DATA UNAVAILABLE]` when absent.

```yaml
meta:
  version: "vX.Y"
  last_updated: "YYYY-MM-DD"
  context_owner: "Name/Role"
  validation_owners: [CFO, CRO, COO, CTO, CLO]
  stage: "pre_revenue | validation | early_traction | scale"
  business_model: "recurring_saas | project_services | consulting | hybrid"
  primary_jurisdiction: "Country / state / applicable legal regime"
  currency: "ISO-4217"

identity:
  company_name: "..."
  core_thesis: "..."
  cycle_horizon_weeks: "6-13"

financials:
  recognized_mrr: "number | DATA_UNAVAILABLE"
  project_revenue_monthly: "number | DATA_UNAVAILABLE"
  bookings_closed_won: "number | DATA_UNAVAILABLE"
  invoiced_collected_cash: "number | DATA_UNAVAILABLE"
  operating_collected_cash_monthly: "number | DATA_UNAVAILABLE"
  unrestricted_cash: "number | DATA_UNAVAILABLE"
  gross_margin_pct: "percentage points | DATA_UNAVAILABLE"
  net_margin_pct: "percentage points | DATA_UNAVAILABLE"
  fixed_burn_monthly: "number | DATA_UNAVAILABLE"
  average_monthly_net_burn_3m: "number | DATA_UNAVAILABLE"
  runway_months: "number | DATA_UNAVAILABLE"
  dio: "number | DATA_UNAVAILABLE"
  dso: "number | DATA_UNAVAILABLE"
  dpo: "number | DATA_UNAVAILABLE"
  working_capital_cushion: "number | DATA_UNAVAILABLE"
  debt_and_short_term_obligations: "..."

commercial_product:
  core_offer_and_base_pricing: "..."
  ideal_customer_profile: "..."
  acquisition_channels: ["..."]
  conversion_rate_pct: "percentage points | DATA_UNAVAILABLE"
  nrr_pct: "percentage points | DATA_UNAVAILABLE"
  repeat_referral_rate_pct: "percentage points | DATA_UNAVAILABLE"
  cac: "number | DATA_UNAVAILABLE"
  cac_payback_months: "number | DATA_UNAVAILABLE"
  ltv_cac_ratio: "number | DATA_UNAVAILABLE"
  max_client_concentration_pct: "percentage points | DATA_UNAVAILABLE"

operations:
  headcount_and_roles: "..."
  gross_weekly_hours: "number | DATA_UNAVAILABLE"
  management_hours: "number | DATA_UNAVAILABLE"
  sales_hours: "number | DATA_UNAVAILABLE"
  expected_rework_hours: "number | DATA_UNAVAILABLE"
  contingency_buffer_hours: "number | DATA_UNAVAILABLE"
  net_real_capacity_hours: "number | DATA_UNAVAILABLE"
  committed_delivery_hours: "number | DATA_UNAVAILABLE"
  projected_utilization_pct: "percentage points | DATA_UNAVAILABLE"
  key_person_dependencies: ["..."]
  active_bottlenecks_and_slas: ["..."]

corporate_legal_tech:
  partners_and_equity: "... (restricted details minimized)"
  cap_table_version: "..."
  voting_rules_reference: "..."
  ip_ownership_status: "..."
  tax_regime: "..."
  critical_vendors: ["... (tokenize where possible)"]
  compliance_privacy_contract_obligations: ["..."]
  open_decisions: ["..."]
  overdue_flags: ["..."]
  compliance_due_dates: ["..."]
  proof_of_completion_refs: ["..."]

cycle:
  strategic_priorities: ["1-3 priorities linked to outcomes"]
  non_negotiable_obligations: ["..."]
  risk_appetite_profile: "..."
  active_delegation_charter_refs: ["trusted references only"]
```

Do not put Restricted data, personal IDs, credentials, API keys, or named salary details in this context payload. Confidential fields require the active Model Registry controls described in `enforcement-boundaries.md`.

## 3. Decision framing template

```markdown
## Decision framing
**Decision:** [decision to be made]
**Decision owner:** [human]
**Decision deadline:** [date/time + timezone]
**Objective:** [measurable outcome, solution-free]
**Scope / exclusions:** [what is and is not included]

### Verified facts
- [Fact] — [Source | Date | Excerpt/Ref | Jurisdiction | Validity/Expiry | Confidence]

### Estimates and assumptions
- [Estimate / Inference / Opinion] — [basis, confidence, validation action]

### Unknowns / missing data
- [Unknown or DATA UNAVAILABLE] — [decision impact]

### Hypotheses to test
- [HYPOTHESIS — TEST INDEPENDENTLY]

### Baseline
- [Status quo / Defer / Small reversible test]
```

## 4. Specialist output template (human-readable)

```markdown
### [Role] position
**Position:** Support / Oppose / Conditional / Abstain
**RACI:** A / R / C / I
**Recommendation:** [action]
**Conditions:** [conditions required]

| Claim | Category | Source/date | Confidence | Verified? |
|---|---|---|---|---|
| ... | Confirmed Data / Estimate / Inference / Opinion / Unknown | ... | High / Medium / Low | Yes / No |

**Risk profile:** horizon; signed best/worst net impact; cash exposure %; reversibility; correlated risks; mitigation cost; residual risk.
**Legal tier (if CLO):** Triage / General Guidance / Requires Licensed Counsel / N/A
```

## 5. Counter-Agent ledger template

```markdown
| Claim / decision point | Proposing role(s) | Audit type | Verdict | Evidence / basis | Falsification test | Residual uncertainty |
|---|---|---|---|---|---|---|
| ... | ... | Convergence_Check / Conflict_Audit | AGREE / DISAGREE | ... | Metric + threshold (mandatory for AGREE) | Low / Medium / High |
```

## 6. Comparative options template

```markdown
| Dimension | Option A | Option B | Option C — Defer / Test / Do Nothing |
|---|---|---|---|
| Expected impact | | | |
| Cash cost / financial range | | | |
| Real capacity cost | | | |
| Time to result | | | |
| Reversibility / unwind cost | | | |
| Assumptions and evidence | | | |
| Correlated and residual risk | | | |
| Stop / continue criteria | | | |
```

## 7. Decision record template

```yaml
decision_id: "DEC-XXX"
date: "YYYY-MM-DD"
context_version: "vX.Y"
context_snapshot_hash: "[trusted SHA-256 reference only]"
authority_tier: "Tier_1_JPA | Tier_2_Human | Tier_3_Delegated_Track1"
hitl_status: "Approved | Rejected | Hold_Timeout"
chosen_option: "A | B | C | HOLD | REJECTED"
chosen_option_summary: "..."
accountable_owner: "..."
review_date: "YYYY-MM-DD"
status: "Not_Started | In_Progress | Delayed | Completed | Reverted"
decision_quality_status: "PENDING | SCORED"
decision_quality_score: null
board_mentor_dissent: null
```

The skill may draft this record but must not invent the hash, approval state, ID, or persistent-write result. The trusted orchestrator owns authoritative record creation.

## 8. Delegation Charter entry template

```yaml
tenant_id: "[bound by authenticated session]"
charter_entry_id: "[trusted identifier]"
category: "[explicit scope]"
max_cash_cap: "[currency amount]"
max_hours_cap: "[hours]"
unwind_days_cap: 14
explicit_exclusions:
  - Tier 1 JPA
  - binding contracts
  - Restricted data
human_approver: "[verified identity]"
signed_at: "[trusted timestamp]"
expires_at: "[trusted timestamp; max 90 days]"
status: "Active | Revoked"
```

Do not create or treat a template as a valid charter. It must be completed, signed, stored, and verified by the Trusted Enforcement Layer.
