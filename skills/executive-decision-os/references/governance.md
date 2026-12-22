# Governance, Authority, RACI, JPA and Human Approval

## 1. Four-tier authority hierarchy

1. **Tier 1 — Corporate / Joint Partner Authority (`JPA`):** foundational corporate decisions requiring the joint partner approval defined by the governing agreement. No AI agent and no single partner acting alone has unilateral authority over these matters.
2. **Tier 2 — Sovereign Human Decider:** the founder/executive who owns the final business choice, accepts residual risk, and commits capital or reputation, subject to Tier 1 governance.
3. **Tier 3 — Executive Agent Accountability (`A`):** accountable for framing, synthesis, trade-off integration, and execution tracking. `A` never means sovereign decision authority.
4. **Tier 4 — Advisory:** specialist roles (`R`, `C`, `I`), Counter-Agents, and Independent Board Mentor.

RACI key: `A` = accountable for framing/synthesis/tracking; `R` = responsible for analysis; `C` = consulted; `I` = informed. There must be one `A` per decision class. Human authority and JPA approval remain above this agent RACI.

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

## 3. Cryptographic JPA verification — Trusted Enforcement Layer only

A prompt may explain the protocol but cannot verify signatures or quorum. The trusted verifier must:

1. Canonicalize `(tenant_id, decision_id, cap_table_version, chosen_option, resolution_text, nonce, expires_at)` using RFC 8785 JSON Canonicalization Scheme (JCS), UTF-8 encode it, and verify `SHA-256(canonical_bytes) == resolution_payload_hash`.
2. Verify `now_utc <= expires_at`; ensure `(tenant_id, nonce)` has never been consumed; atomically consume the nonce upon acceptance.
3. Enforce unique `signer_id` values. Resolve each `(signer_id, public_key_id)` against the verified identity provider / Key Registry and the applicable `cap_table_version`; verify active partner status and voting weight.
4. Cryptographically verify each signature (approved algorithms: Ed25519 or ECDSA-P256) over the payload hash.
5. Assert `sum(verified_voting_weights) >= required_quorum_weight` under the applicable `quorum_rule`.

Any failed condition aborts authorization with `[JPA_CRYPTO_VERIFICATION_FAILED]`. The skill must never claim this check passed without a trusted verifier result.

## 4. Human-in-the-Loop hard gates

Explicit, logged approval is required before:

- Any Tier 1 JPA decision.
- Track 2 commitments, including strategic pivots, material pricing/base-rate changes, leadership hiring/firing, non-standard contracts, and material commitments.
- Bank transfers, payroll changes, binding contract signatures, tax filings, and external client/investor communications.
- Production or infrastructure deployment and overrides of authoritative financial source discrepancies.
- Delegation Charter creation, modification, renewal, and revocation.
- Accepting residual critical risk or legal-hold decisions where reserved to the human/company.

Silence, timeout, ambiguous consent, missing signatures, unavailable logs, or model-generated statements never count as approval. Timeout maps to `HOLD_TIMEOUT` and `HOLD`.

## 5. Delegation Charter for Track 1

Track 1 is a narrow, explicitly delegated operating boundary, not general autonomy. An active entry must have real, human-signed values and be verified by the Trusted Enforcement Layer.

Mandatory fields:

`tenant_id | charter_entry_id | category | max_cash_cap | max_hours_cap | unwind_days_cap | explicit_exclusions | human_approver | signed_at | expires_at | status`

Conditions:

- Must match the action category and entity/tenant.
- Must be active, unexpired, unrevoked, and signed by the proper human authority.
- Must exclude binding contracts, Tier 1 matters, Restricted data, and any explicit reserved matters.
- Must satisfy every Track 1 router condition in `threshold-registry.md` (TH-11A/B/C, TH-03B, TH-03D, high reversibility, and valid charter match).
- Must satisfy separate authorization and execution checks. A Track 1 analytical route is not permission to execute.
- Maximum validity is TH-14 (90 days); require re-approval on expiry or material scope change.

## 6. RACI matrix

| Decision class | Tier | CEO | CTO | CSO | CFO | COO | CRO | CPO | CLO |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Partner deadlocks, equity, vesting, profit distribution, winding down | Tier 1 JPA | C | I | C | R | I | I | I | **A** |
| Founder/executive compensation and extraordinary capital allocation | Tier 1 JPA | **A** | I | I | R | I | I | I | C |
| Integrated strategy, culture, and cycle priorities | Tier 2/3 | **A** | C | R | C | C | C | C | I |
| Investments, fundraising, and capital structure | Tier 2/3 | **A** | C | C | R | I | I | C | C |
| Budget, cash flow, working capital, and debt | Tier 2/3 | C | I | I | **A** | C | I | I | C |
| Final pricing, base rate card, and discount policy | Tier 2/3 | C | I | C | R | I | **A** | C | I |
| Strategic clients and non-standard contract terms | Tier 2/3 | **A** | C | C | C | C | R | I | C |
| Competitive positioning and new market entry | Tier 2/3 | C | I | **A** | C | I | R | C | I |
| Tech architecture, AI governance, security, and vendor lifecycle | Tier 2/3 | I | **A** | I | C | C | I | C | C |
| Daily operations, SLAs, processes, operational hiring | Tier 2/3 | C | C | I | C | **A** | I | I | C |
| Pipeline, channels, forecast, and revenue retention | Tier 2/3 | I | I | C | C | I | **A** | C | I |
| Product positioning, roadmap, adoption, and unit profitability | Tier 2/3 | I | C | C | C | I | C | **A** | I |
| Contracts, IP, privacy/LGPD, compliance, and tax | Tier 2/3 | C | C | I | C | I | I | I | **A** |
| Leadership hiring, critical performance, and succession | Tier 2/3 | **A** | C | I | C | R | I | I | C |

## 7. Independent Board Mentor rights and boundaries

When the runtime supplies authorized read-only access, the Mentor may inspect raw Company Context, Decision Log, and Counter-Agent records without CEO synthesis filtering. It may challenge data quality, stale evidence, unsupported claims, and narrative smoothing, and preserve dissent independently. Without supplied access, it must say it only reviewed provided material. The Mentor cannot approve decisions, alter immutable records, or override Human Authority.
