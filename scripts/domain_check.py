"""Evaluate graph discrimination with an error-prone record of assignment success."""

import json
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.extension import RATES, joint, load_config, risk  # noqa: E402
SCHEDULE = (0, 1)
FLIP_RATES = (Fraction(0), Fraction(1, 20), Fraction(1, 10), Fraction(1, 4), Fraction(1, 2))


def garble(law, error):
    if not 0 <= error <= Fraction(1, 2):
        raise ValueError("Audit error must be between zero and one half")
    observed = defaultdict(Fraction)
    for (first, second), value in law.items():
        for flip_first, flip_second in product((0, 1), repeat=2):
            px = error if flip_first else 1 - error
            py = error if flip_second else 1 - error
            first_obs = first[:-1] + (first[-1] ^ flip_first,)
            second_obs = second[:-1] + (second[-1] ^ flip_second,)
            observed[first_obs, second_obs] += value * px * py
    return dict(observed)


def impossible_fraction(actual, fitted):
    first, second = actual
    a, b = fitted
    return sum((first[x] + second[x]) / 2 for x in first if a[x] + b[x] == 0)


def study():
    config = load_config(ROOT / "fixtures/small.json")
    candidates = {g.name: g for g in config.graphs}
    graphs = [candidates[name] for name in ("chain", "fork")]
    common = tuple((q, q) for q in RATES)
    ideal = [joint(graph, SCHEDULE, common, "XY+a") for graph in graphs]
    unaudited = [joint(graph, SCHEDULE, common, "XY") for graph in graphs]
    masked_risk = risk(*unaudited)
    rows = []
    for error in FLIP_RATES:
        actual = [garble(graph_law, error) for graph_law in ideal]
        correct = risk(*actual)
        assumed_perfect = risk(*actual, fitted=ideal)
        impossible = impossible_fraction(actual, ideal)
        if not risk(*ideal) <= correct <= min(masked_risk, assumed_perfect):
            raise ArithmeticError("Audit garbling or decision bound failed")
        rows.append({
            "audit_flip_probability": str(error),
            "correct_model_risk": str(correct),
            "correct_model_error_percent": float(correct) * 100,
            "perfect_model_risk_with_fair_ties": str(assumed_perfect),
            "perfect_model_error_percent_with_fair_ties": float(assumed_perfect) * 100,
            "probability_impossible_under_perfect_model": str(impossible),
        })
    return {
        "schema": "gnn-causal-discovery/imperfect-audit-v1",
        "question": "Does a noisy audit improve graph discrimination when its error is measured or ignored?",
        "finding": (
            f"The calibrated audit raises error from {rows[0]['correct_model_error_percent']:.2f}% "
            f"at zero flip probability to {rows[-1]['correct_model_error_percent']:.2f}% at chance, "
            "where the exact risk equals masking the audit."
        ),
        "limitation": (
            "Audit flips are independent symmetric errors conditional on actual success. Wrong audit "
            "models use a fair guess on both impossible histories and ties. No audit cost is modeled."
        ),
        "measures": {
            "schedule": SCHEDULE,
            "unaudited_risk": str(masked_risk),
            "unaudited_error_percent": float(masked_risk) * 100,
            "rows": rows,
        },
    }


def recompute():
    return (json.dumps(study(), indent=2, sort_keys=True, allow_nan=False) + "\n").encode()


if __name__ == "__main__":
    (ROOT / "evidence/domain-check.json").write_bytes(recompute())
