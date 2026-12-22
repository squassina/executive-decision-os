# Worked Example: Council Answer

Fictional company. Shows the expected order, depth and tone; do not reuse its numbers.

**Input:** "We're a 9-person agency. A client offers $240k fixed price over 6 months. Should we sign? Cash $310k, net burn $28k/month, revenue about $95k/month. We have 900 real delivery hours a month and 640 are committed. The project needs about 220 a month."

---

**Recommendation: do not sign as offered. Propose Option B, a 3-month first phase at 120 hours a month for $66k.** The full project puts the team at 96% utilization, above the gate (TH-05: 85%), and an ordinary overrun would erase much of the margin.

**Your decision:** approve B, choose A or C, or hold. Status: `Pending`. Contract terms: `[REQUIRES LICENSED LEGAL OR TAX COUNSEL IN APPLICABLE JURISDICTION BEFORE EXECUTION]`.

**Route:** Track 2, provisional. The project takes 24% of real capacity (TH-04: 20%).

**Facts** (user, unverified): cash $310k; net burn $28k/month, so about 11 months of runway; 640 of 900 hours committed.
**Missing:** payment schedule and penalty clauses `[DATA UNAVAILABLE]`. Either could change the answer. Delivery cost of $110/hour is an assumption.

**Where advisors differ**
- **COO, opposes A:** (640 + 220) / 900 = 96%. Needs 95 hours a month freed first.
- **CFO, conditional:** margin is about 40% on plan ($40k revenue, $24k cost a month) and about 24% if hours overrun by 25%.
- **CRO, supports A:** the client would become about 30% of revenue and a strong reference. Warns that a counter-offer may lose the deal.

**Counter-Agent** `[NON_INDEPENDENT_STRUCTURED_ANALYSIS]`

| Claim | Verdict | Basis | Test or gap |
|---|---|---|---|
| A overloads the team (COO) | AGREE | Capacity arithmetic holds | Wrong if 95+ committed hours end before the start date |
| 40% margin (CFO) | DISAGREE | Fragile assumption: no overrun history | Compare hours on the last 3 fixed-price jobs |
| Counter-offer loses the deal (CRO) | INSUFFICIENT_EVIDENCE | No client signal | Ask the client before Friday |

| | A: sign as offered | B: 3-month first phase | C: defer the start 2 months |
|---|---|---|---|
| Revenue | $240k over 6 months | $66k over 3 months | $240k, later |
| Utilization | 96% | 84% | Depends on projects ending |
| Reversibility | Low | Medium | High |
| Main risk | Overrun, missed deadlines | Client declines phasing | Client goes elsewhere |
| Stop if | Hours run 10% over by week 4 | Hours run 10% over by week 4 | No capacity freed by month 2 |

**If you approve B:** owner COO. Target: phase 1 within 360 hours. Review at week 6, before any phase 2 commitment.

**Dissent kept:** CRO still prefers A if a second developer can be contracted within 30 days.
