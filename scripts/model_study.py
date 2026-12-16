"""Exact two-assay discrimination with unobserved assignment failure."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from fractions import Fraction
from itertools import product
from reference import compute, read_model
from src.gnn_causal_discovery.binding import FIXTURE
from src.gnn_causal_discovery.scm import Action, OUTCOMES, law, load_config


def projection(graph, rate: Fraction, width: int):
    """Observe X alone or XY. A failed assignment follows the passive law."""
    if not 0 <= rate <= 1 or width not in (1, 2):
        raise ValueError("Rate outside the unit interval or unsupported readout")
    passive, assigned = law(graph, None), law(graph, Action("Y", 1))
    masses = {}
    for observation, p, q in zip(OUTCOMES, passive, assigned, strict=True):
        key = "".join(map(str, observation[:width]))
        masses[key] = masses.get(key, Fraction()) + (1 - rate) * p + rate * q
    if sum(masses.values()) != 1:
        raise ArithmeticError("Non-normalized channel")
    return masses


def pair_loss(chain, fork):
    """Bayes misclassification risk, equal priors and two independent assays."""
    if chain.keys() != fork.keys() or any(sum(a.values()) != 1 for a in (chain, fork)):
        raise ValueError("Incompatible outcome laws")
    return sum(min(chain[x] * chain[y], fork[x] * fork[y]) for x, y in product(chain, repeat=2)) / 2


def build():
    graphs = {g.name: g for g in load_config(FIXTURE).graphs}
    chain, fork = graphs["chain"], graphs["fork"]
    params = read_model()["parameters"]
    generic = compute(params)
    rates = []
    for rate in map(lambda k: Fraction(k, 4), range(5)):
        row = {"compliance": str(rate)}
        for width, key in enumerate(("X", "XY"), 1):
            a, b = projection(chain, rate, width), projection(fork, rate, width)
            risk = pair_loss(a, b)
            row[key] = {
                "bayes_error": str(risk), "percent": round(float(risk) * 100, 2),
                "chain": {k: str(v) for k, v in a.items()},
                "fork": {k: str(v) for k, v in b.items()},
            }
            if width == 1:
                # Observe X=1 then X=0, matching the reference filter's convention.
                adapted = compute(params | {"emission_yes": float(a["1"]), "emission_no": float(b["1"])})
                exact = a["1"] * a["0"] / (a["1"] * a["0"] + b["1"] * b["0"])
                if abs(adapted["last_posterior"] - float(exact)) > 1e-12:
                    raise ArithmeticError("Filter and direct odds disagree")
                row["chain_after_10"] = str(exact)
        rates.append(row)
    return {
        "question": "Does observing the assigned node help discriminate chain and fork when assignment can fail?",
        "finding": (f"At half compliance the two-trial Bayes error is {rates[2]['X']['percent']}% with X alone "
                    f"and {rates[2]['XY']['percent']}% with both X and Y."),
        "limitation": "Two equally likely mechanisms, known compliance and repeated attempts to set Y to one.",
        "rates": rates, "generic_control": generic,
        "generic_posterior_percent": round(generic["last_posterior"] * 100, 2),
        "ideal_domain_posterior_percent": round(float(Fraction(rates[-1]["chain_after_10"])) * 100, 2),
    }

def recompute() -> bytes:
    return (json.dumps(build(), indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


if __name__ == "__main__":
    (ROOT / "evidence/model-study.json").write_bytes(recompute())
