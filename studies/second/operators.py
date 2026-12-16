"""Identification with a randomized encouragement and latent confounding."""

from random import Random
from statistics import fmean

SPEC = dict(
    name="Encouragement under latent confounding",
    question="When does randomized encouragement recover a causal effect more accurately than treatment association?",
    unit="squared effect error per sample", direction="min",
    baseline="as_treated", proposal="assignment_instrument",
    latent="unmeasured_confounder", observation="assignment_treatment_outcome", action="effect_estimate",
    mechanism="Use the randomized assignment contrast and measured first stage to estimate the effect of receipt.",
    stress="Reduce the first stage and increase the strength of common causes.",
    recovery="Absolute error in the homogeneous treatment effect.",
    limitation="Instrument exclusion, random assignment, and a constant treatment effect hold by construction.",
    parameters=dict(per_arm=450, first_stage=0.36, treatment_confounding=0.63,
                    outcome_confounding=0.67, magnitude=0.20, min_first_stage=0.10),
    settings=dict(development={}, mechanism=dict(outcome_confounding=0.0),
                  stress=dict(first_stage=0.12, treatment_confounding=0.76, outcome_confounding=0.72)),
)


def generate(seed, p):
    rng = Random(seed)
    effect = rng.choice((-1, 1)) * p["magnitude"]
    rows = []
    # Balanced assignment is independent of each participant's unobserved liability.
    for z in (0, 1):
        for _ in range(p["per_arm"]):
            u = rng.choice((-0.5, 0.5))
            d = int(rng.random() < 0.5 + p["first_stage"] * (z - 0.5) + p["treatment_confounding"] * u)
            mean = 0.5 + effect * (d - 0.5) + p["outcome_confounding"] * u
            rows.append(dict(z=z, d=d, y=int(rng.random() < mean), u=u))
    return dict(effect=effect, rows=rows)


def observe(world, p):
    return dict(sample=[[row["z"], row["d"], row["y"]] for row in world["rows"]])


def contrast(sample, strata, value):
    low = [row[value] for row in sample if not row[strata]]
    high = [row[value] for row in sample if row[strata]]
    return fmean(high) - fmean(low) if low and high else 0.0


def decide(obs, p, arm):
    sample = obs["sample"]
    if arm == "as_treated":
        estimate = contrast(sample, 1, 2)
    else:
        first_stage = contrast(sample, 0, 1)
        estimate = contrast(sample, 0, 2) / first_stage if first_stage >= p["min_first_stage"] else 0.0
        estimate = max(-1.0, min(estimate, 1.0))
    return dict(estimate=estimate)


def score(world, decision, p):
    error = world["effect"] - decision["estimate"]
    return dict(score=error ** 2, recovery=abs(error))
