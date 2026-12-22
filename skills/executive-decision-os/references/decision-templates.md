# Decision Templates

The options table is in `references/decision-methodology.md` §6. The specialist template is in `references/specialist-output.md`.

## 1. Decision framing template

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

## 2. Counter-Agent ledger template

```markdown
| Claim / decision point | Proposing role(s) | Audit type | Verdict | Evidence / basis | Falsification test | Residual uncertainty |
|---|---|---|---|---|---|---|
| ... | ... | Convergence_Check / Conflict_Audit | AGREE / DISAGREE / INSUFFICIENT_EVIDENCE | ... | Metric + threshold (mandatory for AGREE) | Low / Medium / High |
```

## 3. Decision record template

```yaml
decision_id: "DEC-XXX"
date: "YYYY-MM-DD"
context_version: "vX.Y"
context_snapshot_hash: "[trusted SHA-256 reference only]"
authority_tier: "Tier_1_JPA | Tier_2_Human | Tier_3_Delegated_Track1"
hitl_status: "Pending | Approved | Rejected | Hold_Timeout"  # Pending until the human answers
chosen_option: null  # A | B | C | HOLD | REJECTED once the human decides
chosen_option_summary: "..."  # while Pending: the recommended option, marked as a recommendation
accountable_owner: "..."
review_date: "YYYY-MM-DD"
status: "Not_Started | In_Progress | Delayed | Completed | Reverted"
decision_quality_status: "PENDING | SCORED"
decision_quality_score: null
decision_quality_breakdown: null
board_mentor_dissent: null
```

Below the header, in the same file, write the full council answer. The Board Mentor scores a decision from this record, so include every part its rubric checks (`references/cadence-and-learning.md` §3):

```markdown
## Recommendation and decision required
## Evidence and gaps
[each material fact with source, date and confidence; missing data]
## Options A / B / C
## Counter-Agent ledger
[verdict, basis, and a falsification test for every AGREE]
## Execution if approved
[one owner, KPI with target, dependencies, projected utilization, review date]
## Dissent and limits
## Outcome
[left empty until the review date]
```

When the human decides, update the header and add a dated line with their words. Do not rewrite the reasoning: it must show what was known at the time.

The skill may draft this record but must not invent the hash, approval state, ID, or persistent-write result. The trusted orchestrator owns authoritative record creation and adds `tenant_id` and `run_id`.

## 4. Delegation Charter entry template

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
expires_at: "[trusted timestamp; max TH-14 (90 days)]"
status: "Active | Revoked"
```

Do not create or treat a template as a valid charter. It must be completed, signed, stored, and verified by the Trusted Enforcement Layer.
