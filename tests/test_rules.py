from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from rpa_seguros_demo.models import CancellationLookup, PolicyRecord, QuoteLookup
from rpa_seguros_demo.rules import build_decision, normalize_status


class DecisionRulesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.policy = PolicyRecord(
            policy_number="DEMO-2026-0001",
            customer_alias="Cliente Demo Alfa",
            product="Seguro Auto",
            renewal_due="2026-08-12",
        )

    def test_cancelled_policy_has_priority(self) -> None:
        result = build_decision(
            self.policy,
            QuoteLookup(True, "RENOVADA", "DEMO-REN-9001", "NAO", "Renovada"),
            CancellationLookup(True, "CANCELADA"),
        )

        self.assertEqual(result.status, "cancelled")
        self.assertEqual(result.source, "cancellations_demo")
        self.assertEqual(result.new_policy_number, "")

    def test_renewed_policy_returns_new_number(self) -> None:
        result = build_decision(
            self.policy,
            QuoteLookup(True, "RENOVADA", "DEMO-REN-9001", "NAO", "Renovada"),
            CancellationLookup(False, "ATIVA"),
        )

        self.assertEqual(result.status, "renewed")
        self.assertEqual(result.new_policy_number, "DEMO-REN-9001")

    def test_status_normalization(self) -> None:
        self.assertEqual(normalize_status("  RENOVADA  "), "renovada")


if __name__ == "__main__":
    unittest.main()
