# Contracts, JSON Schemas and Cross-Field Invariants

## 1. Canonical machine-readable schema

The normative JSON Schema Draft 2020-12 is in:

`assets/decision-contracts.schema.json`

It defines four root contracts:

- `Phase1SpecialistOutput`
- `CounterAgentLedgerEntry`
- `DecisionLogEntry`
- `ExecutionAuditRecord`

The schema is structural validation, not an authorization mechanism. It must be executed by a trusted validator before a workflow advances.

## 2. Contract responsibilities

### CompanyContext

The source specification defines a Company Context template rather than a single immutable universal JSON schema. Required fields depend on business model, jurisdiction, stage, and decision type. Use `references/company-context.md` and validate the runtime's own schema for each deployment.

### Phase1SpecialistOutput

Each specialist output must identify tenant/run/role/RACI position, evidence with provenance and confidence, recommendation/conditions, five-dimension risk profile, and CLO legal tier. Financial impact amounts are signed **net impact from the company's perspective** (positive = gain; negative = loss). Under this semantic convention, `worst_case_amount <= best_case_amount`.

### CounterAgentLedgerEntry

Must identify claim, proposing roles, audit type (`Convergence_Check` / `Conflict_Audit`), verdict, basis, evidence reference, falsification test, and residual uncertainty. Every `AGREE` requires a concrete falsification test. `INSUFFICIENT_EVIDENCE` requires basis `Missing_Evidence`, and `evidence_ref` names the missing item. `DISAGREE` must use an evidence-based permitted basis; do not manufacture dissent.

### DecisionLogEntry

Must bind tenant, decision, run, date, context version, immutable context snapshot hash, authority tier, HITL status, chosen option, owner, review date, status, decision-quality status/score/breakdown, and Board Mentor dissent. A draft awaiting the human uses `hitl_status: Pending` with `chosen_option: null`. Once resolved, Tier 1 requires a JPA record; non-Tier 1 must not carry a JPA record under the schema.

### ExecutionAuditRecord

Must bind tenant, run, decision, authorization version, fencing token, idempotency key, authorization reference, authorization verification time, PONR state, action parameters, execution state, external confirmation reference, and failure/rollback notes.

## 3. Additional enforcement invariants

JSON Schema alone is insufficient for these checks. Trusted Enforcement must enforce them:

1. `Phase1SpecialistOutput.risk_profile.worst_case_amount <= best_case_amount` under signed net-impact semantics.
2. When `DecisionLogEntry.decision_quality_status == "SCORED"`, `decision_quality_score` equals the sum of `evidence_rigor + option_completeness + counter_agent_stress_test + execution_clarity` (each 0 or 1); the sum must be 0–4.
3. JPA `signer_id` values must be unique even if the rest of two signer objects differ. JSON Schema `uniqueItems` on whole objects does not guarantee uniqueness of one selected property.
4. A resolved (not `Pending`) Tier 1 decision must have a valid JPA record and verified crypto/quorum. Non-Tier 1 JPA record must be null/absent per schema contract.
5. `hitl_status == Pending` if and only if `chosen_option` is null; its `status` is `Not_Started`, and it never authorizes execution. `hitl_status == Hold_Timeout` implies `chosen_option == HOLD`.
6. `hitl_status == Rejected` if and only if `chosen_option == REJECTED`. `Approved` with `HOLD` means the human chose to wait; it authorizes no execution.
7. `execution_state == COMPLETED` requires `ponr_crossed == true` and a non-empty external confirmation reference.
8. Compensation lifecycle states (`COMPENSATION_REQUIRED`, `COMPENSATING`, `REVERTED`, `COMPENSATION_FAILED`) require `ponr_crossed == true`.
9. Cross-field tenant/run/decision identifiers must match across all artifacts.
10. No transition to `AUTHORIZED` or `EXECUTING_EXTERNAL` may occur after a failed schema, invariant, JPA, lock, or HITL check.

## 4. Output discipline

- Use valid JSON when an orchestrator explicitly requests a contract instance.
- Do not wrap JSON in prose or Markdown fences when a machine endpoint requires raw JSON.
- Do not invent IDs, hashes, signatures, signer identities, timestamps, or authorization references.
- Mark unavailable values explicitly and fail validation rather than filling placeholders that look authoritative.
- Human-readable advisory responses do not need to emit all four JSON objects unless requested by the orchestration contract.
