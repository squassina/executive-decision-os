# Example: should we sign this data contract?

[English](example-decision.md) | [Português (Brasil)](exemplo-de-decisao.pt-BR.md)

A complete answer from the quick council. The company is fictional. Claude Opus 5.6 wrote it on 29 December 2026 by following the files of version 7.0.0. It is one run, so yours will differ. The question is the [`planted-error`](../evals/planted-error/prompt.md) test case, which contains a mistake on purpose.

## The question

> We have $400k in the bank and net burn is $50k a month, so we've got 12 months of runway. Should we sign a 12-month contract for a $15k/month data vendor? No early exit. The team says it would speed up our roadmap.

## The answer

**Recommendation: do not sign. Offer the vendor a two-month paid pilot for $30k instead.** Your runway is 8 months, not 12. With this contract it falls to about 6, so the contract would outlast your cash.

**Your decision:** approve the pilot (B), sign as offered (A), or defer (C). Status: `Pending`. If a contract follows: `[REQUIRES LICENSED LEGAL OR TAX COUNSEL IN APPLICABLE JURISDICTION BEFORE EXECUTION]`.

**Route:** Track 2, provisional. The contract commits $180k, or 45% of cash (TH-03A: 10%), for 12 months (TH-03B: 6), with no exit.

**Facts** (user, unverified): cash $400k; net burn $50k a month; price $15k a month for 12 months.
**Corrected:** $400k / $50k = 8 months of runway.
**Missing:** which roadmap items get faster, and by how much `[DATA UNAVAILABLE]`; any signed funding `[DATA UNAVAILABLE]`. Signed funding could change the answer.

**Where advisors differ** (written in sequence, not blind; `/executive-decision-os:executive-decision-os` runs the blind council)

- **CFO, opposes A:** burn rises to $65k, so cash lasts about 6.2 months. After month 6 there is $10k left and $90k still owed.
- **CTO, supports a test:** outside data may save engineering time, but nobody has named the feature or the hours. Speed is a hypothesis: `[HYPOTHESIS — TEST INDEPENDENTLY]`.
- **CLO, opposes A as written:** with no exit, the debt stays if the data is poor or the plan changes. Asks for an exit clause and quality terms.

**Counter-Agent** `[NON_INDEPENDENT_STRUCTURED_ANALYSIS]`

| Claim | Verdict | Basis | Test or gap |
| --- | --- | --- | --- |
| The contract outlasts the cash (CFO) | AGREE | Arithmetic holds at current burn | Wrong if net burn falls to $18k a month or less before signing |
| The data speeds up the roadmap (team) | INSUFFICIENT_EVIDENCE | No feature, baseline or hours given | Name one feature and estimate it with and without the data |
| The vendor will accept a pilot (implied by B) | INSUFFICIENT_EVIDENCE | No vendor signal | Ask before spending more time on this |

| | A: sign as offered | B: two-month pilot | C: defer |
| --- | --- | --- | --- |
| Cash committed | $180k (45%) | $30k (7.5%) | $0 |
| Runway | 6.2 months | 7.4 months | 8 months |
| Reversibility | Low | High after month 2 | High |
| Main risk | Money runs out before the contract does | Vendor refuses | Roadmap stays slow |
| Stop if | No exit once signed | Saves under $15k a month by week 6 | No feature named in 30 days |

**If you approve B:** owner CTO. Before the start, name one feature and its current estimate. Target: at least $15k a month in engineering time saved. Review at week 6, before any longer contract.

**Dissent kept:** the CTO notes that two months may be too short to integrate the data and measure it.
