"""Check campaign mixtures and the audited classification controls."""
import json
import sys
import unittest
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.extension import RATES, channel, joint, recompute
from gnn_causal_discovery.scm import load_config


class ComplianceExtensionTests(unittest.TestCase):
    def test_reproduction(self):
        self.assertEqual(recompute(), (ROOT / "evidence/extension.json").read_bytes())

    def test_marginals_match_and_joint_compliance_differs(self):
        graph = load_config(ROOT / "fixtures/small.json").graphs[0]
        common = joint(graph, (1, 1), [(q, q) for q in RATES], "XY+a")
        independent = joint(graph, (1, 1), list(product(RATES, repeat=2)), "XY+a")
        marginal = channel(graph, 1, Fraction(1, 2), "XY+a")
        for x in marginal:
            self.assertEqual(sum(common[x, y] for y in marginal), marginal[x])
            self.assertEqual(sum(independent[x, y] for y in marginal), marginal[x])
        both_succeed = lambda p: sum(v for (x, y), v in p.items() if x[-1] and y[-1])
        self.assertEqual(both_succeed(common), Fraction(5, 16))
        self.assertEqual(both_succeed(independent), Fraction(1, 4))
        self.assertGreater(marginal[(1, 1, 0)], 0)

    def test_nondiagnostic_z_and_audit_cancellation(self):
        data = json.loads(recompute())
        rows = {(r["readout"], tuple(r["schedule"])): r for r in data["rows"]}
        for schedule in ((0, 0), (0, 1), (1, 1)):
            self.assertEqual(rows["XY", schedule]["risks"], rows["XYZ", schedule]["risks"])
            self.assertEqual(rows["XY+a", schedule]["risks"], rows["XYZ+a", schedule]["risks"])
            self.assertGreater(rows["XY", schedule]["excess_posterior_log_loss"], 0)
            self.assertEqual(rows["XY+a", schedule]["excess_posterior_log_loss"], 0)
