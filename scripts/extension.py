"""Compare two-assay designs under campaign-level compliance uncertainty."""
import json
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import fsum, log
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from gnn_causal_discovery.scm import Action, OUTCOMES, law, load_config

RATES = (Fraction(1, 4), Fraction(3, 4))
SCHEDULES = ((0, 0), (0, 1), (1, 1))
READOUTS = ("X", "XY", "XYZ", "XY+a", "XYZ+a")


def channel(graph, level, rate, readout):
    """Observe the actual assignment node or a separate compliance audit if specified."""
    width = {"X": 1, "XY": 2, "XYZ": 3, "XY+a": 2, "XYZ+a": 3}[readout]
    audited = readout.endswith("+a")
    result = defaultdict(Fraction)
    for success in (False, True):
        weights = rate if success else 1 - rate
        masses = law(graph, Action("Y", level) if success else None)
        for values, mass in zip(OUTCOMES, masses, strict=True):
            key = values[:width] + ((int(success),) if audited else ())
            result[key] += weights * mass
    return dict(result)


def joint(graph, schedule, rates, readout):
    """Average two-channel products over jointly specified assignment rates."""
    result = defaultdict(Fraction)
    for first_rate, second_rate in rates:
        first = channel(graph, schedule[0], first_rate, readout)
        second = channel(graph, schedule[1], second_rate, readout)
        for x, y in product(first, second):
            result[x, y] += first[x] * second[y] / len(rates)
    if sum(result.values()) != 1:
        raise ArithmeticError("Joint law has invalid mass")
    return dict(result)


def risk(chain, fork, fitted=None):
    """Equal-prior error, using an optional fitted classifier and fair ties."""
    if chain.keys() != fork.keys():
        raise ValueError("Incompatible channels")
    if fitted is None:
        return sum(min(chain[x], fork[x]) for x in chain) / 2
    a, b = fitted
    return sum(
        (fork[x] if a[x] > b[x] else chain[x] if b[x] > a[x] else (chain[x] + fork[x]) / 2)
        for x in chain
    ) / 2


def excess_log_loss(actual, fitted):
    """Expected log posterior penalty relative to the correct campaign model."""
    terms = []
    for truth_index, graph_mass in enumerate(actual):
        for history, mass in graph_mass.items():
            if mass:
                posterior = mass / sum(a[history] for a in actual)
                approximate = fitted[truth_index][history] / sum(a[history] for a in fitted)
                terms.append(float(mass) * log(float(posterior / approximate)) / 2)
    return fsum(terms)


def schedule_risks(graphs, schedule, readout):
    def laws(rates):
        return [joint(graph, schedule, rates, readout) for graph in graphs]

    common = tuple((q, q) for q in RATES)
    shared = laws(common)
    independent = laws(tuple(product(RATES, repeat=2)))
    risks = {
        "unknown_shared_rate": risk(*shared),
        "refreshed_model_on_shared_data": risk(*shared, fitted=independent),
        "known_rate": sum(risk(*laws((p,))) for p in common) / len(common),
        "low_rate": risk(*laws((common[0],)), fitted=shared),
        "high_rate": risk(*laws((common[1],)), fitted=shared),
    }
    if not risks["known_rate"] <= risks["unknown_shared_rate"] <= risks["refreshed_model_on_shared_data"]:
        raise ArithmeticError("Bayes or information bound failed")
    return {
        "readout": readout, "schedule": schedule, "risks": {k: str(v) for k, v in risks.items()},
        "percent": {k: float(v) * 100 for k, v in risks.items()},
        "excess_posterior_log_loss": excess_log_loss(shared, independent),
    }


def build():
    config = load_config(ROOT / "fixtures/small.json")
    candidates = {g.name: g for g in config.graphs}
    graphs = [candidates[name] for name in ("chain", "fork")]
    rows = [schedule_risks(graphs, schedule, readout)
            for readout, schedule in product(READOUTS, SCHEDULES)]
    best = [min((r for r in rows if r["readout"] == kind),
                key=lambda r: Fraction(r["risks"]["unknown_shared_rate"])) for kind in READOUTS]
    return {
        "rates": [str(q) for q in RATES], "mixture_prior": "equal",
        "rows": rows, "best": best,
        "plot": {
            "title": "Which intervention details improve graph classification?",
            "unit": "Bayes error (%)",
            "labels": list(READOUTS),
            "values": [r["percent"]["unknown_shared_rate"] for r in best],
            "caption": "Lowest exact two-trial error across fixed schedules. The intervention success probability is hidden and shared within each pair. +a denotes a recorded success indicator.",
        },
    }


def recompute():
    return (json.dumps(build(), indent=2, sort_keys=True, allow_nan=False) + "\n").encode()


if __name__ == "__main__":
    (ROOT / "evidence/extension.json").write_bytes(recompute())
