#!/usr/bin/env python3
"""Check the decision states and verdicts the JSON Schema accepts and rejects.

Run: uv run --with jsonschema python3 scripts/test-schema.py
"""
import json
import pathlib

from jsonschema import Draft202012Validator

SCHEMA = pathlib.Path(__file__).resolve().parent.parent / "skills/executive-decision-os/assets/decision-contracts.schema.json"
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
]
failed = [name for name, valid, base, change in CASES if validator.is_valid({**base, **change}) != valid]
assert not failed, failed
print(f"OK: {len(CASES)} schema cases.")
