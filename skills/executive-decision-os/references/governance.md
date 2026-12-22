# Governance, Authority and Human Approval

RACI letters are in `references/raci.md`.

## 1. Four-tier authority hierarchy

1. **Tier 1 — Corporate / Joint Partner Authority (`JPA`):** foundational corporate decisions requiring the joint partner approval defined by the governing agreement. No AI agent and no single partner acting alone has unilateral authority over these matters.
2. **Tier 2 — Sovereign Human Decider:** the founder/executive who owns the final business choice, accepts residual risk, and commits capital or reputation, subject to Tier 1 governance.
3. **Tier 3 — Executive Agent Accountability (`A`):** accountable for framing, synthesis, trade-off integration, and execution tracking. `A` never means sovereign decision authority.
4. **Tier 4 — Advisory:** specialist roles (`R`, `C`, `I`), Counter-Agents, and Independent Board Mentor.

## 2. Tier 1 JPA decision classes

Joint approval is required for at least:

- Equity splits, cap-table changes, vesting/cliff changes, partner admission/removal.
- Partner compensation and profit distribution.
- Extraordinary capital calls, debt, guarantees, or material borrowing.
- IP transfers outside the company, M&A, winding down, and other reserved matters in the shareholder/operating agreement.
- Partner deadlocks and buy-sell / exit triggers.

The signed shareholder/operating agreement and applicable law determine the actual quorum and decision rules. Do not invent a quorum or override the governing documents.

### Deadlock protocol

1. Cooling-off and neutral impact brief: seven days, prepared by CLO + CFO perspectives, comparing both positions and Status Quo / Defer.
2. Apply the pre-agreed charter tie-breaker (for example, domain vote, supermajority, or independent mediation) only if the governing agreement authorizes it.
3. If unresolved, or if exit/buy-sell/legal triggers arise, escalate to an independent mediator and licensed counsel. Default operational posture is `HOLD`; do not infer approval.

## 3. Human-in-the-Loop hard gates

Explicit, logged approval is required before:

- Any Tier 1 JPA decision.
- Track 2 commitments, including strategic pivots, material pricing/base-rate changes, leadership hiring/firing, non-standard contracts, and material commitments.
- Bank transfers, payroll changes, binding contract signatures, tax filings, and external client/investor communications.
- Production or infrastructure deployment and overrides of authoritative financial source discrepancies.
- Delegation Charter creation, modification, renewal, and revocation.
- Accepting residual critical risk or legal-hold decisions where reserved to the human/company.

Silence, timeout, ambiguous consent, missing signatures, unavailable logs, or model-generated statements never count as approval. Timeout maps to `hitl_status: Hold_Timeout` and `chosen_option: HOLD`.

## 4. Delegation Charter for Track 1

Track 1 is a narrow, explicitly delegated operating boundary, not general autonomy. An active entry must have real, human-signed values and be verified by the Trusted Enforcement Layer.

Mandatory fields:

`tenant_id | charter_entry_id | category | max_cash_cap | max_hours_cap | unwind_days_cap | explicit_exclusions | human_approver | signed_at | expires_at | status`

Conditions:

- Must match the action category and entity/tenant.
- Must be active, unexpired, unrevoked, and signed by the proper human authority.
- Must exclude binding contracts, Tier 1 matters, Restricted data, and any explicit reserved matters.
- Must satisfy every Track 1 router condition in `references/threshold-registry.md` §3 (TH-11A/B/C, TH-03B, TH-03D, high reversibility, and valid charter match).
- Must satisfy separate authorization and execution checks. A Track 1 analytical route is not permission to execute.
- Maximum validity is TH-14 (90 days); require re-approval on expiry or material scope change.
