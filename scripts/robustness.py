"""Compare greedy and depth-two designs under alternate graph priors."""

import json
import sys
from fractions import Fraction
from itertools import product
from math import fsum
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.gnn_causal_discovery.bayes import update  # noqa: E402
from src.gnn_causal_discovery.binding import FIXTURE  # noqa: E402
from src.gnn_causal_discovery.design import action_values, minimize  # noqa: E402
from src.gnn_causal_discovery.scm import ACTIONS, OUTCOMES, load_config  # noqa: E402

WEIGHTS = {
    "Uniform": (1, 1, 1),
    "Chain-heavy": (7, 2, 1),
    "Fork-heavy": (2, 7, 1),
    "Chain 80 percent": (80, 5, 15),
    "Chain and collider": (45, 5, 50),
}


def summarize(graphs, prior, passive_reads):
    histories = []
    for history in product(OUTCOMES, repeat=passive_reads):
        belief, probability = prior, Fraction(1)
        for outcome in history:
            mass, belief = update(graphs, belief, None, outcome)
            probability *= mass
        one_step = action_values(graphs, belief, 1)
        two_step = action_values(graphs, belief, 2)
        greedy, lookahead = minimize(one_step), minimize(two_step)
        histories.append({
            "passive_history": history,
            "history_mass": str(probability),
            "posterior": [str(value) for value in belief],
            "greedy_index": greedy,
            "lookahead_index": lookahead,
            "one_step_expected_entropy": [round(value, 12) for value in one_step],
            "two_step_expected_entropy": [round(value, 12) for value in two_step],
            "weighted_entropy_gain": float(probability) * (two_step[greedy] - two_step[lookahead]),
        })

    changed = [row for row in histories if row["greedy_index"] != row["lookahead_index"]]
    weighted = sum(Fraction(row["history_mass"]) for row in changed)
    gain = fsum(row.pop("weighted_entropy_gain") for row in histories)
    return {
        "prior": [str(value) for value in prior],
        "histories": histories,
        "history_count": len(histories),
        "differing_history_count": len(changed),
        "differing_history_mass": str(weighted),
        "differing_history_percent": round(float(weighted) * 100, 9),
        "expected_lookahead_gain_nats": round(gain, 12),
    }


def build():
    config = load_config(FIXTURE)
    cases = {
        label: summarize(
            config.graphs, tuple(Fraction(weight, sum(weights)) for weight in weights),
            config.passive_reads,
        )
        for label, weights in WEIGHTS.items()
    }
    largest = max(cases.values(), key=lambda row: row["expected_lookahead_gain_nats"])
    return {
        "question": "Can changing only prior weights break the first-action agreement?",
        "finding": (
            f"Greedy and lookahead chose different first actions in "
            f"{sum(row['differing_history_count'] > 0 for row in cases.values())} of {len(cases)} settings. "
            f"The largest expected lookahead gain was {largest['expected_lookahead_gain_nats']:.6f} nats."
        ),
        "limitation": "The prior choices are exploratory and each setting reweights the same three fixed mechanisms.",
        "graph_order": [graph.name for graph in config.graphs],
        "action_order": [f"{action.target}={action.value}" for action in ACTIONS],
        "passive_reads": config.passive_reads,
        "intervention_budget": config.intervention_budget,
        "cases": cases,
        "panel": {
            "title": "First-action sensitivity to prior",
            "unit": "percent of passive mass",
            "labels": list(cases),
            "values": [row["differing_history_percent"] for row in cases.values()],
            "caption": "A changed first action is weighted by the probability of its passive history under that prior.",
        },
    }


def recompute() -> bytes:
    """Recompute the follow-up without changing the saved evidence."""
    result = build()
    return (json.dumps(result, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


if __name__ == "__main__":
    target = Path(__file__).resolve().parents[1] / "evidence/robustness.json"
    target.write_bytes(recompute())
