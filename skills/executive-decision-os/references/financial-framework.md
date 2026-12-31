# Financial Framework, KPIs, Capital Allocation and Capacity

## 1. Measurement conventions

- Financial metrics must identify accounting basis, period, currency, source, and owner.
- Distinguish recognized revenue, booked revenue, invoiced revenue, collected cash, and pipeline. They are not interchangeable.
- All fields and thresholds expressed in `%` or ending in `_pct` use **percentage points** in stored values: `5` means `5%`, not `0.05`. When a formula requires a decimal multiplier, divide by 100. Never mix fraction and percentage-point representations in one calculation.
- Ratios and multiples (for example, burn multiple, LTV:CAC, ROI multiple, runway ratio) retain their ratio units.
- State the timeframe and cohort basis. Do not compare unmatched periods or cohorts.

## 2. Universal core KPIs

| KPI | Formula / definition | Source | Cadence | Owner |
|---|---|---|---|---|
| **Gross Margin (%)** | `((Net Revenue - Direct Delivery Cost) / Net Revenue) * 100` | Management P&L | Monthly | CFO |
| **Cash Runway (months)** | `Unrestricted Cash / Average Monthly Net Burn (3m)` | Bank / cash flow | Biweekly | CFO |
| **Cash Conversion Cycle (days)** | `DIO + DSO - DPO` | Inventory + AP/AR ledgers | Monthly | CFO |
| **Real Capacity Utilization (%)** | `(Committed Delivery Hours / Net Real Delivery Capacity) * 100` | Operations/time tracking | Weekly | COO |
| **Pipeline Coverage Ratio** | `Qualified Pipeline Value / Cycle Revenue Target` | CRM | Biweekly | CRO |
| **Availability / critical incidents** | `Uptime / Total Service Time`, plus Sev-1/Sev-2 incident count | Observability | Continuous | CTO |

If average monthly net burn is `<= 0`, report `Infinite (Self-Sustaining)` rather than dividing by zero or returning a misleading negative runway. Evaluate exposure thresholds against unrestricted cash.

**AI costs:** Direct Delivery Cost includes model, API and inference costs of serving customers. Report experimentation and training separately as R&D; confirm the accounting treatment with the company's accountant. When usage varies widely, compare the margin of the heaviest 10% of customers with the median customer, because an average can hide customers who lose money on a fixed price.

## 3. Business-model KPI modules

Only apply the relevant module. Do not force SaaS metrics onto project-services businesses.

| Business model | Metric | Formula | Source | Owner |
|---|---|---|---|---|
| Recurring / SaaS | **NRR (%)** | `((Starting MRR + Expansion - Contraction - Churn) / Starting MRR) * 100` | Billing | CRO / CFO |
| Recurring / SaaS | **Active Product Adoption (%)** | `(Weekly or Monthly Active Users / Contracted Seats) * 100` | Product telemetry | CPO |
| Project / consulting | **Effective Project Margin (%)** | `((Project Fee - Direct Delivery Cost - Rework Cost) / Project Fee) * 100` | Project ledger + time tracking | CFO / COO |
| Project / consulting | **Repeat / Referral Rate (%)** | `(Clients with 2+ engagements or attributable referrals / Total Clients) * 100` | CRM | CRO |

## 4. Extended financial and capital-allocation metrics

| Metric | Formula | Guardrail / edge case | Owner |
|---|---|---|---|
| **Burn Multiple** | `Net Burn (period) / Net New ARR (same period)` | Matched window mandatory. `<1.5x` healthy; `>2.5x` warning. `N/A` if net burn `<=0`; flag `Negative Efficiency` if burning while net new ARR `<=0`. | CFO |
| **CAC Payback (months)** | `(Attributed S&M Cost[cohort, period] / New Customers[cohort, period]) / Avg Monthly Gross Margin per Customer[cohort]` | Align cohorts and periods. Target `<=12m` and no more than half of runway (TH-06). Both must hold. | CFO / CRO |
| **LTV:CAC** | `(Monthly ARPA * (Gross Margin % / 100) / (Positive Cohort Monthly Logo Churn % / 100)) / Cohort CAC` | Use positive cohort-defined logo churn; measure NRR/expansion separately. If churn is zero or sample too small, report `[INSUFFICIENT_CHURN_SAMPLE]`. Target `>=3.0x` before scaling paid acquisition. | CRO / CFO |
| **Initiative ROI (%)** | `((Net Incremental Gain - Direct & Allocated Total Cost) / Direct & Allocated Total Cost) * 100` | Do not subtract opportunity cost inside total cost. Compare ROI against the opportunity-cost hurdle separately. | CFO |
| **Opportunity-Cost Hurdle** | Expected risk-adjusted return from the best alternative use of the same cash and hours | Mandatory for material Track 2 investment/hiring recommendations | CFO |
| **Working Capital Cushion** | `(Cash + Reliable AR due <30d) - (AP + Short-Term Debt due <30d)` | Stress-test a 20% delay in reliable receivables. Positive is the target, not an unconditional guarantee. | CFO |

## 5. Capital allocation gate

Before recommending a material Track 2 expenditure or hiring plan, the CFO perspective must establish:

1. **Payback vs. runway:** compare payback period with unrestricted cash runway. If payback exceeds TH-06 (50% of runway), classify the investment as `Structural` and surface the longer-term commitment and funding risk.
2. **Opportunity cost:** compare the expected risk-adjusted return with the best alternative use of the same cash and hours, particularly the highest existing bottleneck.
3. **Sensitivity:** show conservative/base/optimistic assumptions where inputs are uncertain.
4. **Liquidity:** use cash actually available, not bookings, unsigned contracts, or pipeline.

ROI must not double-count opportunity cost.

## 6. Net Real Capacity and recalibration

`Net Real Capacity (hours) = Gross Team Hours - (Management + Sales + Expected Rework + Contingency Buffer)`

`Capacity Variance (percentage points) = ((Actual Non-Delivery + Rework Hours - Budgeted Deductions) / Gross Team Hours) * 100`

If capacity variance exceeds `+15` percentage points for two consecutive measurement periods, COO must increase expected rework and/or contingency deductions in Company Context before new commitments are considered. The recalibrated values flow into TH-05; this rule does not create a second utilization gate.

Projected utilization:

`Projected Utilization (%) = ((Committed Delivery Hours + Proposed Delivery Hours) / Net Real Capacity Hours) * 100`

The gate blocks new Layer 1 strategic priorities or custom client scope when projected utilization exceeds TH-05 (85%), unless equal or greater hours are cut, deferred, or delegated through a valid charter.

## 7. Source quality and caveats

Every KPI should include value, unit, period, formula, source, last-updated date, owner, and any known exclusions. Mark unavailable values `[DATA UNAVAILABLE]`. Do not calculate a ratio when denominator is zero or sample quality is inadequate; return the relevant `N/A` / insufficient-sample marker and explain why.
