import unittest
from fractions import Fraction

from scripts.domain_check import ROOT, garble, recompute, study


class ImperfectAuditTests(unittest.TestCase):
    def test_half_noise_scales_every_record_and_masks_the_audit(self):
        law = {((1, 0, 0), (0, 1, 1)): Fraction(1)}
        noisy = garble(law, Fraction(1, 2))
        self.assertEqual(len(noisy), 4)
        for record, mass in noisy.items():
            self.assertEqual(mass, Fraction(1, 4))
            self.assertEqual(tuple(readout[:2] for readout in record), ((1, 0), (0, 1)))

    def test_misspecified_audit_can_hurt_and_support_fails(self):
        data = study()["measures"]
        masked = Fraction(data["unaudited_risk"])
        rows = data["rows"]
        calibrated = [Fraction(row["correct_model_risk"]) for row in rows]
        self.assertEqual(calibrated, sorted(calibrated))
        self.assertLess(calibrated[1], masked)
        self.assertEqual(calibrated[2], masked)
        self.assertEqual(calibrated[-1], masked)
        self.assertGreater(Fraction(rows[1]["perfect_model_risk_with_fair_ties"]), masked)
        self.assertEqual(Fraction(rows[1]["probability_impossible_under_perfect_model"]), Fraction(127, 5120))

    def test_reproduction(self):
        self.assertEqual(recompute(), (ROOT / "evidence/domain-check.json").read_bytes())
