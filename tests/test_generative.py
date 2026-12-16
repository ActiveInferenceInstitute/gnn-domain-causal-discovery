import unittest

from scripts import generative as study


class CampaignTests(unittest.TestCase):
    def test_passive_kernel_equivalence_for_full_xy(self):
        for q in (0.68, 0.84):
            a = study.emission(("chain", q, 0.3), "observe")
            b = study.emission(("fork", q, 0.84), "observe")
            for observation, mass in a.items():
                self.assertAlmostEqual(mass, b[observation])

    def test_intervention_and_fair_audit_witness(self):
        case = study.microcase()
        self.assertAlmostEqual(case["intervention_gap"], 0.18)
        self.assertAlmostEqual(case["fair_audit_gap"], 0)
        for graph in study.GRAPHS:
            for action, mass in study.emission((graph, 0.8, 0.6), "set_y").items():
                audited = study.emission((graph, 0.8, 0.6), "audit_y", 0.5)
                self.assertAlmostEqual(audited[(*action, 0)], mass / 2)
                self.assertAlmostEqual(audited[(*action, 1)], mass / 2)

    def test_kernel_mass_and_audit_marginalization(self):
        for state in study.LATENTS:
            for node in "xyz":
                audit = study.emission(state, "audit_" + node)
                plain = study.emission(state, "set_" + node)
                self.assertAlmostEqual(sum(audit.values()), 1)
                for readout, mass in plain.items():
                    self.assertAlmostEqual(sum(audit[(*readout, flag)] for flag in (0, 1)), mass)

    def test_adaptive_feasibility_and_risk_ordering(self):
        greedy_value, greedy_action = study.select(study.PRIOR, study.BUDGET, "greedy")
        adaptive_value, adapt_action = study.select(study.PRIOR, study.BUDGET, "adaptive")
        masked_value, _ = study.select(study.PRIOR, study.BUDGET, "adaptive_masked")
        self.assertNotEqual(greedy_action, adapt_action)
        self.assertLess(adaptive_value, greedy_value)
        self.assertLess(adaptive_value, masked_value)
        full_greedy_risk = study.compiled_policy_risk(study.PRIOR, study.BUDGET, "greedy")
        self.assertLess(adaptive_value, full_greedy_risk)
        self.assertLess(full_greedy_risk, greedy_value)
        self.assertEqual(study.select(study.PRIOR, 0, "adaptive")[1], "stop")

    def test_public_trace_obeys_budget_and_hides_success(self):
        result = study.world(50000, study.SPEC["heldout"])
        for run in result["public"].values():
            self.assertLessEqual(run["spent"], study.BUDGET)
            self.assertEqual(run["trials"][-1]["action"], "stop")
            for row in run["trials"]:
                self.assertNotIn("success", row)
                self.assertNotIn("nodes", row)
                observed = row.get("observation")
                if observed:
                    self.assertEqual(len(observed), 2 if row["action"] == "observe"
                                     or row["action"].startswith("audit") else 1)

    def test_hidden_parameters_influence_first_action_only_through_evidence(self):
        for mode in ("greedy", "adaptive", "adaptive_masked"):
            a, _ = study.run_policy(50000, study.make_world(50000, study.SPEC["heldout"]), mode)
            b, _ = study.run_policy(50001, study.make_world(50001, study.SPEC["heldout"]), mode)
            self.assertEqual(a["trials"][0]["action"], b["trials"][0]["action"])
