# Decision Methodology, Evidence, Risk, Arbitration and Learning

## 1. Neutral framing

Before analysis, establish:

1. **Verified facts:** what is supported, with source/date and scope.
2. **Measurable objective:** what outcome matters, without embedding a proposed solution.
3. **Hypotheses:** assumptions from the user/CEO, each labeled `[HYPOTHESIS — TEST INDEPENDENTLY]`.
4. **Decision boundary:** what is reversible, what is binding, the deadline, and the actual decision owner.
5. **Baseline:** status quo, defer, or small reversible test.

Do not write a problem statement that smuggles a preferred option into the objective. Separate the user's desired outcome from the proposed means.

## 2. Evidence taxonomy and confidence

Classify every material claim:

- `Confirmed_Data`
- `Estimate`
- `Inference`
- `Opinion`
- `Unknown`

Attach the following provenance where applicable:

`Source | Date | Excerpt/Ref | Jurisdiction | Validity/Expiry | Confidence`

Confidence:

| Level | Minimum basis | Treatment |
|---|---|---|
| **High** | Primary internal system of record, signed contract, bank/accounting ledger, or current official/primary external source relevant to the claim | May support a material recommendation when scope and jurisdiction match |
| **Medium** | Indirect internal proxy, partial sample, or reputable secondary source with explicit assumptions | State assumptions and how confidence can be raised |
| **Low** | Unverified estimate, intuition, stale/partial evidence, or unsupported model prior | Label explicitly; never use as sole basis for material approval |

Unknown facts must remain unknown. The absence of a source is not evidence that a claim is false or true.

## 3. External source hierarchy

1. Primary / official: statutes, regulator guidance, court/regulator decisions, corporate filings, official vendor documentation, audited reports, signed contracts.
2. Reputable industry research with disclosed methodology.
3. Secondary reporting and expert commentary.
4. Model prior / intuition — lowest confidence.

For changing market, legal, tax, regulatory, technology, and vendor claims, use current dated sources. Legal and regulatory verification must establish that the source remains in force in the relevant jurisdiction, not merely that it was recently published. When current verification is unavailable, mark `[UNVERIFIED EXTERNALLY — REQUIRES CURRENT SOURCE]`; the claim cannot be the sole justification for a Track 2 commitment.

## 4. Five-dimension risk profile

Do not rely on a bare probability-times-impact score. Every material risk must identify:

1. **Time horizon:** Immediate (`<30 days`), Near-Term (`1–6 months`), or Structural (`>6 months`).
2. **Financial exposure:** best- and worst-case signed net financial impact from the company's perspective, plus cash exposure as a percentage of unrestricted cash. Positive amounts are gains; negative amounts are losses. Under this convention, `worst_case_amount <= best_case_amount`.
3. **Reversibility:** High (easy to undo), Medium (costly to unwind), Low (difficult or impossible to reverse).
4. **Correlated/dependent risks:** what else could fail or become more likely simultaneously.
5. **Mitigation cost and residual risk:** cash and real-capacity cost to mitigate, plus residual risk (`Low`, `Moderate`, `Critical`).

Use ranges and scenarios when evidence does not support point estimates. Do not imply false numerical precision.

## 5. Stage-calibrated risk appetite (advisory, not router)

| Stage / runway | Generally acceptable reversible test | Requires mitigation plan | Unacceptable — escalate / hold |
|---|---|---|---|
| **Pre-revenue / <6 months** | Reversible tests `<3%` of cash; no fixed-cost lock-in | Exposure `3% to <5%` of cash; reversible within 30 days | Exposure `>=5%` of cash, irreversible commitments, or unmitigated legal/PII/security risk |
| **Early traction / 6–12 months** | Reversible tests `<5%` cash and `<10%` Net Real Capacity | Exposure `5% to <10%` cash or 1–6 month commitment | Exposure `>=10%` cash, single-client concentration `>30%` without mitigation, or Tier 1/JPA bypass |
| **Scale / >12 months** | Reversible experiments `<10%` cash and `<15%` capacity | Cross-functional SLA or margin impact `>=5%` | Structural/existential exposure, regulatory breach, or unhedged critical-vendor lock-in |

These are management guardrails, not additional system thresholds. The central Threshold Registry controls routing. Human Authority owns acceptance/rejection.

## 6. Counter-Agent methodology

The Counter-Agent tests both agreement and disagreement:

- **Convergence Check:** where C-Levels agree, look for shared blind spots, optimism bias, common-source dependence, and unpriced downside.
- **Conflict Audit:** where C-Levels disagree, audit the assumptions and evidence on both sides.
- **Anti-contrarianism:** `DISAGREE` is valid only with cited evidence, a fragile assumption, an unpriced correlated risk, or a cheaper reversible test. Otherwise use `AGREE`.
- **Mandatory falsification test:** every `AGREE` includes a measurable test with a metric and threshold that would prove the claim/decision wrong.
- **Dissent preservation:** material disagreement and cross-model divergence remain visible verbatim. Never average them into artificial consensus.

Example:

| Claim | Proposer | Verdict | Basis | Residual uncertainty |
|---|---|---|---|---|
| Raise base price by 30% now | CRO, CSO | DISAGREE | Assumes measured case studies exist; evidence set contains none | High — conversion impact untested |
| Cap fixed burn at current level | CFO, COO | AGREE | Supported by runway sensitivity | Low; falsification test required |

## 7. Inter-agent arbitration

When Phase 2 does not resolve a material disagreement:

1. **Technical feasibility/security:** CTO defines the technical floor and non-negotiable security constraints.
2. **Solvency/liquidity:** CFO defines the financial ceiling and funding constraints.
3. **Legal/compliance:** CLO identifies legal boundaries and licensed-counsel gates.
4. **Uncertain market/product hypothesis:** prefer Option C — a small, measurable, reversible test — when within the company's stage risk appetite and capacity limits.
5. **Human authority:** domain priority defines constraints, not sovereignty. The Human Decider/JPA makes the final decision.

Preserve unresolved views for the final human decision.

## 8. Comparative options

At least two active choices plus Option C should be compared for material decisions:

| Dimension | Option A | Option B | Option C |
|---|---|---|---|
| Expected outcome / impact | | | |
| Cash cost / upside range | | | |
| Real-capacity cost | | | |
| Time to result | | | |
| Reversibility / unwind cost | | | |
| Key assumptions / evidence | | | |
| Correlated risk / residual risk | | | |
| Stop / continue criteria | | | |

Option C is Defer / Small Reversible Test / Do Nothing. It is not automatically the recommendation; assess delay and opportunity costs as well.

## 9. Scenario planning and premortem

### Scenario planning

For material Track 2 decisions with meaningful uncertainty, build Conservative, Base, and Optimistic cases. For each, state assumptions, financial/capacity effects, leading indicators, and pre-committed adjustment/stop triggers. Use ranges and sensitivity analysis. Do not invent forecast precision.

### Premortem

Assume the decision failed in 6–12 months. Identify plausible root causes, early warning indicators, correlated risks, and low-cost preventive controls. Convert material findings into an owner, due date, and reviewable action.

## 10. Priority management and executive operating cadence

Allocate Net Real Capacity across:

1. **Layer 1 — Strategic priorities:** maximum 1–3 per 6–13 week cycle; measurable outcome, one owner, deadline, dependencies, and reserved capacity.
2. **Layer 2 — Recurring operations:** client delivery, SLAs, sales/support, operational cadence; capacity is budgeted, not assumed free.
3. **Layer 3 — Non-negotiable obligations:** tax, payroll, privacy/LGPD, security, renewals, and binding obligations; track due date, owner, proof of completion.

Use the COO's DRIP Matrix (Drop, Reduce, Improve, Postpone) when capacity is constrained. Apply the 1:3:1 rule (problem, three options, one recommendation) when it improves problem solving. These are decision aids, not substitutes for RACI or approval gates.

## 11. Process-versus-outcome learning

At `review_date`, evaluate decision process independently from actual result:

| Decision process | Good outcome | Bad outcome |
|---|---|---|
| **Sound process** | Replicate and codify what worked | Consider external shock; revisit assumptions without automatically punishing sound process |
| **Flawed process** | Dangerous luck; correct the process before repeating | Process failure; update guardrails, context, or operating practices |

Use the structured `0–4` Decision Quality Rubric in `quality-assurance.md` as the score. The matrix explains learning; it does not replace scoring.
