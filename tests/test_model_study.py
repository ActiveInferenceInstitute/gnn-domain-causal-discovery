from fractions import Fraction
import json
import unittest

from scripts.model_study import ROOT, build, projection, pair_loss, load_config, FIXTURE


class ComplianceTests(unittest.TestCase):
    def test_graph_order_cannot_change_hypotheses(self):
        from types import SimpleNamespace
        from unittest.mock import patch

        expected = build()
        config = SimpleNamespace(graphs=tuple(reversed(load_config(FIXTURE).graphs)))
        with patch("scripts.model_study.load_config", return_value=config):
            self.assertEqual(build(), expected)

    def test_channel_endpoints_and_interpolation(self):
        graphs = {g.name: g for g in load_config(FIXTURE).graphs}
        chain, fork = graphs["chain"], graphs["fork"]
        for rate in (Fraction(0), Fraction(1, 2), Fraction(1)):
            self.assertEqual(projection(chain, rate, 1)["1"], Fraction(1, 2))
            self.assertEqual(projection(fork, rate, 1)["1"], Fraction(1, 2) + rate * Fraction(3, 8))
            for graph in (chain, fork):
                xy = projection(graph, rate, 2)
                self.assertEqual(xy["00"] + xy["10"], (1 - rate) / 2)
        with self.assertRaises(ValueError):
            projection(chain, Fraction(-1), 1)

    def test_independent_error_and_projection_inequality(self):
        # For a fair chain and a 7/8 fork a MAP rule selects fork only after 11.
        self.assertEqual(pair_loss({"0": Fraction(1, 2), "1": Fraction(1, 2)},
                                   {"0": Fraction(1, 8), "1": Fraction(7, 8)}),
                         (Fraction(1, 4) + 1 - Fraction(49, 64)) / 2)
        data = build()
        for row in data["rates"]:
            self.assertLessEqual(Fraction(row["XY"]["bayes_error"]), Fraction(row["X"]["bayes_error"]))
        self.assertEqual(data, json.loads((ROOT / "evidence/model-study.json").read_bytes()))
