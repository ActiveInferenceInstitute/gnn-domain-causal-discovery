import unittest
from fractions import Fraction

from scripts.robustness import build
from src.gnn_causal_discovery.binding import FIXTURE
from src.gnn_causal_discovery.scm import OUTCOMES, law, load_config


class PriorSensitivityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = build()

    def test_baseline_prior_keeps_exact_action_agreement(self):
        row = self.result["cases"]["Uniform"]
        self.assertEqual(row["history_count"], 64)
        self.assertEqual(row["differing_history_count"], 0)
        self.assertEqual(row["differing_history_mass"], "0")
        self.assertEqual(row["expected_lookahead_gain_nats"], 0)

    def test_changed_actions_weighted_by_joint_passive_law(self):
        row = self.result["cases"]["Chain 80 percent"]
        weights = (Fraction(4, 5), Fraction(1, 20), Fraction(3, 20))
        passive = [law(graph, None) for graph in load_config(FIXTURE).graphs]
        mass = Fraction(0)
        for record in row["histories"]:
            if record["greedy_index"] != record["lookahead_index"]:
                first, second = (OUTCOMES.index(outcome) for outcome in record["passive_history"])
                mass += sum(weight * cells[first] * cells[second]
                            for weight, cells in zip(weights, passive, strict=True))
        self.assertEqual(mass, Fraction(12369, 25600))
        self.assertEqual(Fraction(row["differing_history_mass"]), mass)
        self.assertGreater(row["expected_lookahead_gain_nats"], 0)
