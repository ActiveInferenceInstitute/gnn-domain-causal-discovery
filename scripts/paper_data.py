"""Regenerate the exact design calculation and matched synthetic development pilot."""

import sys
from fractions import Fraction
from itertools import product
from pathlib import Path
from statistics import mean

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.gnn_causal_discovery.bayes import Observation, View, infer  # noqa: E402
from src.gnn_causal_discovery.binding import FIXTURE, ROOT, check_model  # noqa: E402
from src.gnn_causal_discovery.design import Policy, expected_entropy, policy_actions  # noqa: E402
from src.gnn_causal_discovery.scm import (  # noqa: E402
    OUTCOMES,
    Action,
    json_bytes,
    law,
    load_config,
)
from src.gnn_causal_discovery.simulation import run  # noqa: E402

SEEDS = tuple(range(10))
LABELS = ["Random", "Greedy", "Lookahead"]


def panel(title: str, unit: str, labels: list[str], values: list[float], caption: str) -> dict:
    return {"title": title, "unit": unit, "labels": labels, "values": values, "caption": caption}


def build() -> dict:
    config = load_config(FIXTURE)
    exact = {
        policy: expected_entropy(
            config.graphs, config.prior, policy, config.passive_reads, config.intervention_budget
        )
        for policy in Policy
    }
    first_choice_differences = 0
    passive_histories = 0
    for outcomes in product(OUTCOMES, repeat=config.passive_reads):
        view = View(
            tuple(Observation(None, row, 0) for row in outcomes), config.intervention_budget
        )
        belief = infer(config.graphs, config.prior, view)
        choices = [
            policy_actions(config.graphs, belief, mode, view.remaining)
            for mode in (Policy.GREEDY, Policy.LOOKAHEAD)
        ]
        first_choice_differences += choices[0] != choices[1]
        passive_histories += 1
    worlds = (*config.graphs, config.challenge)
    action = Action("Y", 1)
    contrast = {}
    for graph in config.graphs[:2]:
        observational = list(zip(OUTCOMES, law(graph, None), strict=True))
        conditional = sum(mass for (x, y, _), mass in observational if x == y == 1) / sum(
            mass for (_, y, _), mass in observational if y == 1
        )
        intervention = sum(
            mass for (x, _, _), mass in zip(OUTCOMES, law(graph, action), strict=True) if x == 1
        )
        contrast[graph.name] = {"conditional": str(conditional), "intervention": str(intervention)}

    episodes = []
    for seed, truth in product(SEEDS, worlds):
        public, evaluator = run(config, seed, truth.name)
        episodes.append(
            {
                "seed": seed,
                "truth": evaluator["truth"],
                "in_family": truth in config.graphs,
                "policies": {
                    checked["policy"]: {
                        "cost": replay["outcome"]["spent"],
                        "posterior": replay["outcome"]["posterior"],
                        "actions": [
                            frame["decision"]["action"]
                            for frame in replay["frames"]
                            if frame["decision"]["kind"] == "intervene"
                        ],
                        "scores": checked["scores"],
                    }
                    for replay, checked in zip(public["runs"], evaluator["runs"], strict=True)
                },
            }
        )
    metric_names = ("heldout_cross_entropy_nats", "terminal_entropy_nats", "max_graph_probability")
    summaries = {}
    for key, in_family in (("in_family", True), ("confounded", False)):
        cases = [row for row in episodes if row["in_family"] == in_family]
        summaries[key] = {}
        for policy in Policy:
            scores = [row["policies"][policy]["scores"] for row in cases]
            fields = (
                (*metric_names, "directed_edge_errors", "exact_match")
                if in_family
                else metric_names
            )
            summaries[key][policy] = {name: mean(row[name] for row in scores) for name in fields}
    paired = {}
    for a, b in ((Policy.GREEDY, Policy.RANDOM), (Policy.LOOKAHEAD, Policy.GREEDY)):
        paired[f"{a}_minus_{b}"] = {}
        for metric in ("heldout_cross_entropy_nats", "directed_edge_errors"):
            values = [
                row["policies"][a]["scores"][metric] - row["policies"][b]["scores"][metric]
                for row in episodes
                if row["in_family"]
            ]
            paired[f"{a}_minus_{b}"][metric] = {
                "mean": mean(values),
                "range": [min(values), max(values)],
                "values": values,
            }
    example, example_eval = run(config, 17)
    return {
        "title": "Separating Causal Graphs with Two Interventions",
        "short": "Two-Intervention Discovery",
        "question": "When does a second planned intervention help distinguish causal graphs?",
        "findings": "A hard intervention separates the observationally matched chain and fork, while greedy and two-step design select identical actions in this fixture.",
        "limits": "All evidence comes from fixed synthetic binary mechanisms, including a hidden-cause world omitted from the prior.",
        "panels": [
            panel(
                "Conditioning versus setting Y",
                "P(X = 1)",
                ["Chain observe", "Chain set", "Fork observe", "Fork set"],
                [float(Fraction(p)) for row in contrast.values() for p in row.values()],
                "Setting the middle node changes the chain prediction while the fork retains its causal response.",
            ),
            panel(
                "Expected terminal uncertainty",
                "nats",
                LABELS,
                list(exact.values()),
                "Greedy and two-step search attain the same expected entropy under the fixture prior.",
            ),
            panel(
                "Held-out interventional loss",
                "nats",
                LABELS,
                [row["heldout_cross_entropy_nats"] for row in summaries["in_family"].values()],
                "The predictive comparison scores interventions across all three known graph classes.",
            ),
            panel(
                "Directed graph errors",
                "edges",
                LABELS,
                [row["directed_edge_errors"] for row in summaries["in_family"].values()],
                "Directed edge errors count both an added and a removed arrow when its direction reverses.",
            ),
        ],
        "schema": "gnn-causal-discovery/pilot-v1",
        "design": {
            "seeds": SEEDS,
            "candidate_graphs": [g.name for g in config.graphs],
            "challenge": config.challenge.name,
            "passive_reads": config.passive_reads,
            "budget": config.intervention_budget,
            "unit_intervention_cost": config.intervention_cost,
            "config_sha256": config.digest,
            "model_sha256": check_model(),
            "paired_unit": "one seed and hidden graph",
        },
        "conditioning_intervention": contrast,
        "observational_law_by_graph": {
            g.name: [str(mass) for mass in law(g, None)] for g in worlds
        },
        "outcome_order": OUTCOMES,
        "exact_terminal_entropy_nats": exact,
        "exact_passive_histories": passive_histories,
        "exact_first_choice_differences": first_choice_differences,
        "summary": summaries,
        "paired_differences": paired,
        "episodes": episodes,
        "challenge_marginal_111_after_do_Y_1": str(
            law(config.challenge, action)[OUTCOMES.index((1, 1, 1))]
        ),
        "example_seed_17": {
            "truth": example_eval["truth"],
            "outcomes": [row["outcome"] for row in example["runs"]],
            "scores": [row["scores"] for row in example_eval["runs"]],
        },
    }


def main() -> None:
    evidence = build()
    path = ROOT / "evidence" / "pilot.json"
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(json_bytes(evidence))
    print(f"{len(evidence['episodes'])} matched seed/world episodes with three policies")
    for policy, value in evidence["exact_terminal_entropy_nats"].items():
        print(f"{policy}: exact expected terminal entropy {value:.6f} nats")


if __name__ == "__main__":
    main()
