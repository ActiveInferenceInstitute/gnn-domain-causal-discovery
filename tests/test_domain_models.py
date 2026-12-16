import unittest

from studies.primary import operators as audit
from studies.second import operators as instrument


class AuditTests(unittest.TestCase):
    def test_hand_posterior(self):
        p = audit.SPEC["parameters"] | dict(model_compliance=0.5, model_accuracy=0.75, strength=0.4)
        obs = {"readouts": [{"audit": True, "readout": True}]}
        # Successful assignment given the positive audit has probability 3/4.
        # The fork likelihood is 0.8 and the chain likelihood is 0.5.
        decision = audit.decide(obs, p, "audit_conditioned")
        self.assertAlmostEqual(decision["probability"], 8 / 13)
        self.assertAlmostEqual(audit.score({"fork": 0}, decision, p)["recovery"], (8 / 13) ** 2)

    def test_fair_audit_and_truth_mask(self):
        p = audit.SPEC["parameters"] | {"model_accuracy": 0.5}
        world = audit.generate(14, p)
        obs = audit.observe(world, p)
        self.assertEqual(obs, audit.observe(world | {"fork": 1 - world["fork"]}, p))
        self.assertEqual(set(obs["readouts"][0]), {"audit", "readout"})
        self.assertEqual(audit.decide(obs, p, "audit_conditioned"), audit.decide(obs, p, "marginal_readout"))


class InstrumentTests(unittest.TestCase):
    def test_wald_ratio_and_score(self):
        p = instrument.SPEC["parameters"]
        obs = {"sample": [[0, 0, 0], [0, 0, 1], [0, 0, 0], [0, 1, 1],
                          [1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 0, 0]]}
        # First stage is 3/4 - 1/4, and reduced form is 3/4 - 1/2.
        decision = instrument.decide(obs, p, "assignment_instrument")
        self.assertEqual(decision, {"estimate": 0.5})
        self.assertEqual(instrument.decide(obs, p, "as_treated"), {"estimate": 0.75})
        self.assertAlmostEqual(instrument.score({"effect": 0.2}, decision, p)["score"], 0.09)

    def test_weak_stage_and_truth_mask(self):
        p = instrument.SPEC["parameters"]
        obs = {"sample": [[0, 0, 0], [1, 0, 1]]}
        self.assertEqual(instrument.decide(obs, p, "assignment_instrument")["estimate"], 0.0)
        world = instrument.generate(1, p)
        modified = world | {"effect": 100, "rows": [row | {"u": 7} for row in world["rows"]]}
        self.assertEqual(instrument.observe(world, p), instrument.observe(modified, p))
