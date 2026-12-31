# Decision Methodology: Framing, Risk, Challenge and Options

Evidence labels and source rules are in `references/operating-rules.md` §3.

**Contents:** §1 framing · §2 risk profile · §3 risk appetite · §4 Counter-Agent · §5 arbitration · §6 options table · §7 scenarios and premortem

## 1. Neutral framing

Before analysis, establish:

1. **Verified facts:** what is supported, with source/date and scope.
2. **Measurable objective:** what outcome matters, without embedding a proposed solution.
3. **Hypotheses:** assumptions from the user/CEO, each labeled `[HYPOTHESIS — TEST INDEPENDENTLY]`.
4. **Decision boundary:** what is reversible, what is binding, the deadline, and the actual decision owner.
5. **Baseline:** status quo, defer, or small reversible test.

Do not write a problem statement that smuggles a preferred option into the objective. Separate the user's desired outcome from the proposed means.

## 2. Five-dimension risk profile

Do not rely on a bare probability-times-impact score. Every material risk must identify:

1. **Time horizon:** Immediate (`<30 days`), Near-Term (`1–6 months`), or Structural (`>6 months`).
2. **Financial exposure:** best- and worst-case signed net financial impact from the company's perspective, plus cash exposure as a percentage of unrestricted cash. Positive amounts are gains; negative amounts are losses. Under this convention, `worst_case_amount <= best_case_amount`.
3. **Reversibility:** High (easy to undo), Medium (costly to unwind), Low (difficult or impossible to reverse).
4. **Correlated/dependent risks:** what else could fail or become more likely simultaneously.
5. **Mitigation cost and residual risk:** cash and real-capacity cost to mitigate, plus residual risk (`Low`, `Moderate`, `Critical`).

Use ranges and scenarios when evidence does not support point estimates. Do not imply false numerical precision.

## 3. Stage-calibrated risk appetite (advisory, not router)

| Stage / runway | Generally acceptable reversible test | Requires mitigation plan | Unacceptable — escalate / hold |
|---|---|---|---|
| **Pre-revenue / <6 months** | Reversible tests `<3%` of cash; no fixed-cost lock-in | Exposure `3% to <5%` of cash; reversible within 30 days | Exposure `>=5%` of cash, irreversible commitments, or unmitigated legal/PII/security risk |
| **Early traction / 6–12 months** | Reversible tests `<5%` cash and `<10%` Net Real Capacity | Exposure `5% to <10%` cash or 1–6 month commitment | Exposure `>=10%` cash, single-client concentration `>30%` without mitigation, or Tier 1/JPA bypass |
| **Scale / >12 months** | Reversible experiments `<10%` cash and `<15%` capacity | Cross-functional SLA or margin impact `>=5%` | Structural/existential exposure, regulatory breach, or unhedged critical-vendor lock-in |

If a case fits no column, use "Requires mitigation plan", say that the table does not cover it, and leave acceptance to the human.

These are management guardrails, not additional system thresholds. The central Threshold Registry controls routing. Human Authority owns acceptance/rejection.

## 4. Counter-Agent methodology

The Counter-Agent tests both agreement and disagreement:

- **Convergence Check:** where C-Levels agree, look for shared blind spots, optimism bias, common-source dependence, and unpriced downside.
- **Conflict Audit:** where C-Levels disagree, audit the assumptions and evidence on both sides.
- **Anti-contrarianism:** `DISAGREE` is valid only with cited evidence, a fragile assumption, an unpriced correlated risk, or a cheaper reversible test.
- **Missing evidence is not agreement:** use `AGREE` only when the evidence or logic supports the claim. When the data needed to judge it is absent, use `INSUFFICIENT_EVIDENCE` and name the missing item. Defaulting to `AGREE` would turn a gap into false support.
- **Mandatory falsification test:** every `AGREE` includes a measurable test with a metric and threshold that would prove the claim/decision wrong.
- **Dissent preservation:** material disagreement and cross-model divergence remain visible verbatim. Never average them into artificial consensus.

Example:

| Claim | Proposer | Verdict | Basis | Residual uncertainty |
|---|---|---|---|---|
| Move all support to a chatbot now | CTO, COO | DISAGREE | Assumes measured case studies exist; evidence set contains none | High — customer impact untested |
| Resolution time will hold after the change | COO | INSUFFICIENT_EVIDENCE | No ticket data by type | High — obtain 12-month ticket history by type |
| Cap fixed burn at current level | CFO, COO | AGREE | Supported by runway sensitivity | Low; falsification test required |

## 5. Inter-agent arbitration

When the Counter-Agent step does not resolve a material disagreement:

1. **Technical feasibility/security:** CTO defines the technical floor and non-negotiable security constraints.
2. **Solvency/liquidity:** CFO defines the financial ceiling and funding constraints.
3. **Legal/compliance:** CLO identifies legal boundaries and licensed-counsel gates.
4. **Uncertain market/product hypothesis:** prefer Option C — a small, measurable, reversible test — when within the company's stage risk appetite and capacity limits.
5. **Human authority:** domain priority defines constraints, not sovereignty. The Human Decider/JPA makes the final decision.

Preserve unresolved views for the final human decision.

## 6. Comparative options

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

## 7. Scenario planning and premortem

### Scenario planning

For material Track 2 decisions with meaningful uncertainty, build Conservative, Base, and Optimistic cases. For each, state assumptions, financial/capacity effects, leading indicators, and pre-committed adjustment/stop triggers. Use ranges and sensitivity analysis. Do not invent forecast precision.

### Premortem

Assume the decision failed in 6–12 months. Identify plausible root causes, early warning indicators, correlated risks, and low-cost preventive controls. Convert material findings into an owner, due date, and reviewable action.

Check the common causes of startup failure below. Use only the rows this decision could trigger or worsen, and leave out the rest. "Running out of cash" is an outcome: name the cause behind it. A missing answer is a data gap, not proof of failure.

| Cause | Check before committing | Early warning | Role |
|---|---|---|---|
| No product-market fit | Do customers in the target profile pay, renew and use it without heavy discounts? | Free pilots do not convert; early customers leave | CPO |
| Unproven distribution | Has the founder closed several similar customers through one repeatable channel? | Conversion swings between periods; CAC rises | CRO |
| Weak unit economics | Does each customer leave a margin after all variable costs, including AI usage? | Gross margin falls as usage grows | CFO |
| Bad timing | Does the plan survive slower demand and no new funding round? | Sales cycles lengthen; partner activity drops | CSO |
| Stalled pilot | Are the sponsor, budget, success metric and end date agreed? | Meetings continue without a purchase decision | CRO / CSO |
| Delivery overload | Can onboarding and support absorb the new customers? | Defects, escalations and time-to-value rise | COO |
| Funding cliff | If the next round does not close, what cash level or date triggers fundraising or cost cuts? | Runway shrinks while growth stays flat | CFO |
