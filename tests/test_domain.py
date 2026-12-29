"""Independent finite enumerator and causal intervention counterexamples."""

import json
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import log
from pathlib import Path
from random import Random

from examples.policy_decision import decision
from src.gnn_causal_discovery.bayes import Observation, View, infer
from src.gnn_causal_discovery.binding import FIXTURE, MODEL, ROOT, check_model
from src.gnn_causal_discovery.design import Policy, action_values, choose, expected_entropy
from src.gnn_causal_discovery.scm import ACTIONS, OUTCOMES, Action, json_bytes, law, load_config
from src.gnn_causal_discovery.simulation import run


def independent_law(spec: dict, target: str | None, assign: int | None) -> dict:
    nodes = sorted(factor["node"] for factor in spec["factors"])
    result: dict = {}
    for bits in product((0, 1), repeat=len(nodes)):
        row = dict(zip(nodes, bits, strict=True))
        power = F(1)
        if target is not None and row[target] != assign:
            power = F(0)
        for factor in spec["factors"]:
            variable = factor["node"]
            if variable == target:
                continue
            code = "".join(str(row[p]) for p in factor["parents"])
            probability = F(factor["p_one"][int(code or "0", 2)])
            power *= probability if row[variable] else 1 - probability
        output = tuple(row[key] for key in ("X", "Y", "Z"))
        result[output] = result.get(output, F()) + power
    return result


def independent_log_loss(specs: list[dict], truth: dict, posterior: dict) -> float:
    total = 0.0
    for node, bit in product("XYZ", (0, 1)):
        expected = independent_law(truth, node, bit)
        candidates = [independent_law(model, node, bit) for model in specs]
        for row, weight in expected.items():
            if weight:
                forecast = sum(
                    F(posterior[model["name"]]) * prediction[row]
                    for model, prediction in zip(specs, candidates, strict=True)
                )
                total -= float(weight) * log(forecast)
    return total / 6


def independent_draw(spec: dict, assignment: dict | None, seed: int, trial: int) -> dict:
    uniforms = {}
    state = {}
    fixed = {assignment["target"]: assignment["value"]} if assignment else {}
    for row in spec["factors"]:
        node = row["node"]
        digest = sha256(f"{seed}/world/{trial}/{node}".encode()).hexdigest()
        uniforms[node] = Random(int(digest, 16)).random()
        key = sum(state[parent] * 2**index for index, parent in enumerate(reversed(row["parents"])))
        p_one = F(row["p_one"][key])
        state[node] = fixed.get(node, int(uniforms[node] < p_one))
    return {"trial": trial, "uniforms": uniforms, "state": state}


class DomainTests(unittest.TestCase):
    def setUp(self) -> None:
        self.config = load_config(FIXTURE)
        self.spec = json.loads(FIXTURE.read_text())

    def test_hand_computed_intervention_and_posterior(self) -> None:
        chain, fork, _ = self.config.graphs
        action = Action("Y", 1)
        i = OUTCOMES.index((1, 1, 1))
        self.assertEqual(law(chain, action)[i], F(2, 5))
        self.assertEqual(law(fork, action)[i], F(7, 10))
        view = View((Observation(action, (1, 1, 1), 1),), 1)
        self.assertEqual(
            infer(self.config.graphs, self.config.prior, view), (F(8, 27), F(14, 27), F(5, 27))
        )

    def test_passive_matches_exactly_but_collider_differs(self) -> None:
        chain, fork, collider = self.config.graphs
        self.assertEqual(law(chain, None), law(fork, None))
        self.assertNotEqual(law(chain, None), law(collider, None))
        prior = (F(1, 4), F(1, 2), F(1, 4))
        for values in OUTCOMES:
            view = View((Observation(None, values, 0),), 2)
            weights = infer(self.config.graphs, prior, view)
            self.assertEqual(weights[0] / weights[1], F(1, 2))

    def test_conditioning_counterexample(self) -> None:
        graph = self.config.graphs[0]
        natural = dict(zip(OUTCOMES, law(graph, None), strict=True))
        conditional = sum(p for (x, y, _), p in natural.items() if x == y == 1)
        conditional /= sum(p for (_, y, _), p in natural.items() if y == 1)
        intervention = sum(
            p for (x, _, _), p in zip(OUTCOMES, law(graph, Action("Y", 1)), strict=True) if x == 1
        )
        self.assertEqual(conditional, F(7, 8))
        self.assertEqual(intervention, F(1, 2))
        self.assertNotEqual(conditional, intervention)
        with self.assertRaisesRegex(ValueError, "conflicts"):
            Observation(Action("Y", 1), (1, 0, 1), 1)

    def test_independent_law_normalization_and_latent_challenge(self) -> None:
        for graph, spec in zip(
            (*self.config.graphs, self.config.challenge),
            (*self.spec["graphs"], self.spec["challenge"]),
            strict=True,
        ):
            for action in (None, *ACTIONS):
                target, value = (action.target, action.value) if action else (None, None)
                computed = independent_law(spec, target, value)
                probs = law(graph, action)
                self.assertEqual(sum(probs), 1)
                self.assertEqual(probs, tuple(computed[row] for row in OUTCOMES))
        truth = self.config.challenge
        self.assertEqual(law(truth, Action("Y", 1))[OUTCOMES.index((1, 1, 1))], F(41, 100))
        _, result = run(self.config, 17, "confounded")
        for run_row in result["runs"]:
            self.assertIsNone(run_row["scores"]["directed_edge_errors"])
            self.assertGreater(run_row["scores"]["heldout_cross_entropy_nats"], 0)

    def test_lookahead_matches_an_independent_two_move_tree(self) -> None:
        interventions = tuple(product("XYZ", (0, 1)))
        likelihood = {
            query: [independent_law(spec, *query) for spec in self.spec["graphs"]]
            for query in interventions
        }

        def children(weights: tuple, query: tuple) -> list:
            result = []
            for row in OUTCOMES:
                masses = [
                    p * table[row] for p, table in zip(weights, likelihood[query], strict=True)
                ]
                probability = sum(masses)
                if probability:
                    result.append((probability, tuple(m / probability for m in masses)))
            return result

        def scalar(weights: tuple) -> float:
            return -sum(float(p) * log(p) for p in weights if p)

        def last(weights: tuple) -> float:
            return min(
                sum(float(prob) * scalar(after) for prob, after in children(weights, query))
                for query in interventions
            )

        brute_force = [
            sum(float(prob) * last(after) for prob, after in children(self.config.prior, query))
            for query in interventions
        ]
        for expected, actual in zip(
            brute_force, action_values(self.config.graphs, self.config.prior, 2), strict=True
        ):
            self.assertAlmostEqual(expected, actual)
        optim = expected_entropy(self.config.graphs, self.config.prior, Policy.LOOKAHEAD, 2, 2)
        greedy = expected_entropy(self.config.graphs, self.config.prior, Policy.GREEDY, 2, 2)
        random = expected_entropy(self.config.graphs, self.config.prior, Policy.RANDOM, 2, 2)
        self.assertLessEqual(optim, greedy + 1e-12)
        self.assertLess(greedy, random)

    def test_public_boundary_and_allowed_update(self) -> None:
        class Hidden:
            @property
            def truth(self) -> str:
                raise AssertionError("Attempted hidden access")

        injection = {"remaining": 2, "history": (), "truth": Hidden()}
        with self.assertRaises(TypeError):
            View(**injection)
        with self.assertRaisesRegex(ValueError, "public View"):
            choose(self.config.graphs, self.config.prior, injection, Policy.GREEDY, Random(17))
        action = Action("Y", 1)
        left = View((Observation(action, (0, 1, 1), 1),), 1)
        right = View((Observation(action, (1, 1, 1), 1),), 1)
        self.assertGreater(
            infer(self.config.graphs, self.config.prior, right)[1],
            infer(self.config.graphs, self.config.prior, left)[1],
        )
        with self.assertRaisesRegex(ValueError, "all three"):
            Observation(None, (1, 0), 0)

    def test_bad_policy_name_does_not_default_or_draw(self) -> None:
        rng = Random(19)
        before = rng.getstate()
        for remaining in (0, 1, 2):
            for name in ("", "greddy", "LOOKAHEAD", "random "):
                with self.subTest(remaining=remaining, name=name):
                    with self.assertRaises(ValueError):
                        decision(self.config, View((), remaining), name, rng)
                    self.assertEqual(before, rng.getstate())

    def test_named_policy_preserves_choice_belief_entropy_and_draws(self) -> None:
        config = self.config
        for remaining in (0, 1, 2):
            view = View((Observation(None, (1, 1, 1), 0),), remaining)
            for policy in Policy:
                with self.subTest(remaining=remaining, policy=policy):
                    reference, actual = Random(17), Random(17)
                    action, posterior = choose(config.graphs, config.prior, view, policy, reference)
                    expected = expected_entropy(config.graphs, posterior, policy, 0, remaining)
                    self.assertEqual(
                        decision(config, view, policy.value, actual), (action, posterior, expected)
                    )
                    self.assertEqual(actual.getstate(), reference.getstate())

    def test_agent_accepts_only_the_policy_random_stream(self) -> None:
        view = View((), 2)
        with self.assertRaisesRegex(TypeError, "policy random stream"):
            choose(self.config.graphs, self.config.prior, view, Policy.RANDOM, 17)
        rng = Random(17)
        expected = rng.choice(ACTIONS)
        chosen, belief = choose(
            self.config.graphs, self.config.prior, view, Policy.RANDOM, Random(17)
        )
        self.assertEqual(chosen, expected)
        self.assertEqual(belief, self.config.prior)

    def test_budget_and_common_trial_noise(self) -> None:
        public, evaluator = run(self.config, 17, "fork")
        a, b, c = public["runs"]
        self.assertEqual(a["frames"][:2], b["frames"][:2])
        self.assertEqual(a["frames"][:2], c["frames"][:2])
        for index, row in enumerate(public["runs"]):
            self.assertEqual(row["outcome"]["spent"], 2)
            self.assertEqual(
                [f["decision"]["kind"] for f in row["frames"]],
                ["observe", "observe", "intervene", "intervene"],
            )
            self.assertEqual([f["pre_action"]["remaining"] for f in row["frames"]], [2, 2, 2, 1])
            for t, hidden in enumerate(evaluator["runs"][index]["events"]):
                self.assertEqual(hidden["uniforms"], evaluator["runs"][0]["events"][t]["uniforms"])
                self.assertEqual(
                    tuple(hidden["state"][node] for node in "XYZ"),
                    row["frames"][t]["observed"]["values"],
                )
        self.assertNotIn("truth", public)

    def test_binding_rejects_conditional_drift(self) -> None:
        self.assertEqual(check_model(), sha256(MODEL.read_bytes()).hexdigest())
        with tempfile.TemporaryDirectory() as tmp:
            altered = Path(tmp) / "model.md"
            altered.write_text(MODEL.read_text().replace('"9/10"', '"8/10"', 1))
            with self.assertRaisesRegex(ValueError, "ConditionalTables"):
                check_model(altered)

    def test_cli_rejects_config_outside_the_model_binding(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            directory = Path(tmp)
            replacement = directory / "changed.json"
            replacement.write_bytes(json_bytes({**self.spec, "passive_reads": 1}))
            path = directory / "trace.json"
            result = subprocess.run(
                [
                    sys.executable,
                    "experiment.py",
                    "--config",
                    str(replacement),
                    "--seed",
                    "17",
                    "--output",
                    str(path),
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("does not match the executable GNN model", result.stderr)
            self.assertFalse(path.exists())
            self.assertFalse(path.with_suffix(".evaluator.json").exists())

    def test_cli_determinism_and_independent_readback(self) -> None:
        episodes = []
        with tempfile.TemporaryDirectory() as tmp:
            for label in ("first", "second"):
                path = Path(tmp) / f"{label}.json"
                subprocess.run(
                    [
                        sys.executable,
                        "experiment.py",
                        "--config",
                        str(FIXTURE),
                        "--seed",
                        "17",
                        "--output",
                        str(path),
                    ],
                    cwd=ROOT,
                    check=True,
                    capture_output=True,
                )
                public = json.loads(path.read_bytes())
                evaluator = json.loads(path.with_suffix(".evaluator.json").read_bytes())
                self.assertEqual(public.pop("execution"), evaluator.pop("execution"))
                self.assertEqual(sha256(json_bytes(public)).hexdigest(), evaluator["public_sha256"])
                episodes.append((public, evaluator))
        self.assertEqual(json_bytes(episodes[0]), json_bytes(episodes[1]))
        public, evaluator = episodes[0]
        truth = next(g for g in self.spec["graphs"] if g["name"] == evaluator["truth"])
        for normal, checked in zip(public["runs"], evaluator["runs"], strict=True):
            estimate = normal["outcome"]["map_graph"]
            model = next(g for g in self.spec["graphs"] if g["name"] == estimate)
            edges = [
                {
                    (parent, factor["node"])
                    for factor in spec["factors"]
                    for parent in factor["parents"]
                }
                for spec in (truth, model)
            ]
            self.assertEqual(len(edges[0] ^ edges[1]), checked["scores"]["directed_edge_errors"])
            for frame, event in zip(normal["frames"], checked["events"], strict=True):
                self.assertEqual(
                    event, independent_draw(truth, frame["decision"]["action"], 17, frame["trial"])
                )
            score = independent_log_loss(self.spec["graphs"], truth, normal["outcome"]["posterior"])
            self.assertAlmostEqual(score, checked["scores"]["heldout_cross_entropy_nats"])
