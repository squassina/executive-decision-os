#!/usr/bin/env python3
"""Check what the JSON Schema accepts and rejects, and that the decision record template matches it.

Run: uv run --with jsonschema python3 scripts/test-schema.py
"""
import json
import pathlib
import re

from jsonschema import Draft202012Validator

CORE = pathlib.Path(__file__).resolve().parent.parent / "skills/executive-decision-os"
SCHEMA = CORE / "assets/decision-contracts.schema.json"
root = json.loads(SCHEMA.read_text())
Draft202012Validator.check_schema(root)
validator = Draft202012Validator(root)

DECISION = dict(tenant_id="t1", decision_id="DEC-001", run_id="run-1", date="2026-01-01", context_version="v1",
                context_snapshot_hash="a" * 64, authority_tier="Tier_2_Human", hitl_status="Pending",
                chosen_option=None, chosen_option_summary="Recommend B", accountable_owner="COO",
                review_date="2026-02-01", status="Not_Started", decision_quality_status="PENDING",
                decision_quality_score=None, decision_quality_breakdown=None, board_mentor_dissent=None)
LEDGER = dict(tenant_id="t1", run_id="run-1", claim_or_decision_point="Churn stays flat", proposing_roles=["CRO"],
              audit_type="Convergence_Check", verdict="INSUFFICIENT_EVIDENCE", basis="Missing_Evidence",
              evidence_ref="12-month churn by segment", falsification_test=None, residual_uncertainty="High")
TEST = "Monthly churn above 3%"
EVIDENCE = dict(statement="Cash is $900k", category="Confirmed_Data", source="Bank", date="2026-01-01",
                excerpt_ref="Statement p.1", jurisdiction=None, validity_expiry=None, confidence="High",
                external_verified=True)
RISK = dict(time_horizon="NEAR_TERM_1_6M", best_case_amount=50000, worst_case_amount=-20000, pct_of_cash=4,
            commitment_months=3, exit_cost_pct=1, capacity_share_pct=10, unwind_days=14, reversibility="High",
            correlated_risks=[], mitigation_cost=0, residual_risk="Low")
SPECIALIST = dict(tenant_id="t1", run_id="run-1", role="CFO", raci_authority="R", evidence=[EVIDENCE],
                  recommendation=dict(action="Run a pilot", considers_defer_or_small_test=True, conditions_required=[]),
                  risk_profile=RISK, clo_legal_tier="N/A")
EXECUTION = dict(tenant_id="t1", run_id="run-1", decision_id="DEC-001", auth_version=1, fencing_token=1,
                 action_idempotency_key="key-0001", authorization_ref="auth-1",
                 auth_verified_active_at="2026-01-01T00:00:00Z", ponr_crossed=True, action_params={},
                 execution_state="COMPLETED", external_confirmation_ref="conf-1", failure_or_rollback_notes=None)

CASES = [
    ("pending decision", True, DECISION, {}),
    ("pending with an option chosen", False, DECISION, {"chosen_option": "A"}),
    ("pending but in progress", False, DECISION, {"status": "In_Progress"}),
    ("pending Tier 1 without signatures", True, DECISION, {"authority_tier": "Tier_1_JPA"}),
    ("approved Tier 1 without signatures", False, DECISION,
     {"authority_tier": "Tier_1_JPA", "hitl_status": "Approved", "chosen_option": "A"}),
    ("approved", True, DECISION, {"hitl_status": "Approved", "chosen_option": "A"}),
    ("approved but rejected", False, DECISION, {"hitl_status": "Approved", "chosen_option": "REJECTED"}),
    ("human chose to wait", True, DECISION, {"hitl_status": "Approved", "chosen_option": "HOLD"}),
    ("rejected", True, DECISION, {"hitl_status": "Rejected", "chosen_option": "REJECTED"}),
    ("approved without an option", False, DECISION, {"hitl_status": "Approved"}),
    ("timeout with A", False, DECISION, {"hitl_status": "Hold_Timeout", "chosen_option": "A"}),
    ("timeout with HOLD", True, DECISION, {"hitl_status": "Hold_Timeout", "chosen_option": "HOLD"}),
    ("insufficient evidence", True, LEDGER, {}),
    ("insufficient evidence, wrong basis", False, LEDGER, {"basis": "Logic_Holds"}),
    ("agree on missing evidence", False, LEDGER, {"verdict": "AGREE", "falsification_test": TEST}),
    ("agree with a test", True, LEDGER, {"verdict": "AGREE", "basis": "Logic_Holds", "falsification_test": TEST}),
    ("agree without a test", False, LEDGER, {"verdict": "AGREE", "basis": "Logic_Holds"}),
    ("disagree on missing evidence", False, LEDGER, {"verdict": "DISAGREE"}),
    ("specialist output", True, SPECIALIST, {}),
    ("specialist without evidence", False, SPECIALIST, {"evidence": []}),
    ("specialist with an unknown role", False, SPECIALIST, {"role": "CMO"}),
    ("unknown fact at low confidence", True, SPECIALIST,
     {"evidence": [{**EVIDENCE, "category": "Unknown", "confidence": "Low", "external_verified": False}]}),
    ("unknown fact at high confidence", False, SPECIALIST,
     {"evidence": [{**EVIDENCE, "category": "Unknown", "external_verified": False}]}),
    ("specialist with negative cash exposure", False, SPECIALIST, {"risk_profile": {**RISK, "pct_of_cash": -1}}),
    ("completed execution", True, EXECUTION, {}),
    ("completed without confirmation", False, EXECUTION, {"external_confirmation_ref": None}),
    ("completed before the point of no return", False, EXECUTION, {"ponr_crossed": False}),
    ("failed with notes", True, EXECUTION, {"execution_state": "EXECUTION_FAILED", "ponr_crossed": False,
                                            "external_confirmation_ref": None, "failure_or_rollback_notes": "Timeout"}),
    ("failed without notes", False, EXECUTION, {"execution_state": "EXECUTION_FAILED"}),
    ("compensating before the point of no return", False, EXECUTION,
     {"execution_state": "COMPENSATING", "ponr_crossed": False, "failure_or_rollback_notes": "Refund started"}),
]
failed = [name for name, valid, base, change in CASES if validator.is_valid({**base, **change}) != valid]
assert not failed, failed

# The backend adds these two; a local record has no source for them.
BACKEND_ONLY = {"tenant_id", "run_id"}
template = (CORE / "references/decision-templates.md").read_text().split("## 3. Decision record template")[1]
fields = dict(re.findall(r"^(\w+): (.*)$", template.split("```yaml\n")[1].split("```")[0], re.M))
contract = root["$defs"]["DecisionLogEntry"]
drift = set(fields) ^ (set(contract["required"]) - BACKEND_ONLY)
assert not drift, f"decision-templates.md §3 and DecisionLogEntry differ on: {sorted(drift)}"
for name, value in fields.items():
    if " | " in value and "enum" in contract["properties"][name]:
        options = [o for o in contract["properties"][name]["enum"] if o]
        listed = re.findall(r"\w+", value.split("#")[1].split(" once")[0] if value.startswith("null") else value.split("#")[0])
        assert listed == options, f"decision-templates.md §3 {name}: {listed} is not {options}"
print(f"OK: {len(CASES)} schema cases.")
