# Retention, jurisdiction and legal hold

Baseline retention constants:

| Artifact | Baseline |
|---|---:|
| Scratchpads/intermediate payloads | TH-12A: 0 days after terminal run |
| Execution checkpoints | TH-12B: 30 days |
| Audit / ExecutionAuditRecord | TH-12C: 365 days |
| DecisionLog / JPA crypto records | TH-12D: 1,825 days (5 years) |

A jurisdiction-specific retention policy must consider statutory minimums, statutory maximums, deletion rights, purpose limitation, litigation holds, and other applicable obligations. The specification's `max(baseline, statutory_minimum)` is only applicable where legally permissible; do not apply it mechanically if a statutory maximum or deletion obligation conflicts. CLO / licensed counsel must approve the jurisdiction policy. Deletion is suspended when `legal_hold=true` where lawful/required by the hold. Retention must be implemented by trusted storage controls, not skill prose.
