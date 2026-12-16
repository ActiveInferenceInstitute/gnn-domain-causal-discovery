"""Balanced encouragement from the eight joint cells per assignment."""
from fractions import Fraction
from itertools import product
from random import Random
from statistics import fmean


def generate(seed, p):
    rng = Random(seed)
    tau = p["magnitude"] * (1 if rng.random() < .5 else -1)
    rows = []
    cells = list(product((-.5, .5), (0, 1), (0, 1)))
    for z in (0, 1):
        weights = []
        for u, d, y in cells:
            receipt = .5 + p["treatment_confounding"] * u + p["first_stage"] * (z - .5)
            outcome = .5 + p["outcome_confounding"] * u + tau * (d - .5)
            if not (0 <= receipt <= 1 and 0 <= outcome <= 1):
                raise ValueError("inadmissible risk")
            weights.append(.5 * (receipt if d else 1-receipt) * (outcome if y else 1-outcome))
        rows.extend(dict(z=z, u=u, d=d, y=y)
                    for u, d, y in rng.choices(cells, weights, k=p["per_arm"]))
    return dict(effect=tau, rows=rows)


def _contrast(sample, group, value):
    n = sum(row[group] for row in sample)
    if n in (0, len(sample)):
        return Fraction(0)
    sy = sum(row[value] for row in sample)
    sy1 = sum(row[value] for row in sample if row[group])
    return Fraction(sy1, n) - Fraction(sy-sy1, len(sample)-n)


def _estimate(sample, cutoff):
    d = _contrast(sample, 0, 1)
    if d <= 0 or d < Fraction(str(cutoff)):
        return 0., True
    return float(min(1, max(-1, _contrast(sample, 0, 2)/d))), False


def decide(obs, p, arm):
    rows = obs["sample"]
    value = (float(_contrast(rows, 1, 2)) if arm == "as_treated"
             else _estimate(rows, p["min_first_stage"])[0])
    return dict(estimate=value)


def score(world, decision, p):
    err = decision["estimate"] - world["effect"]
    return dict(score=err * err, recovery=abs(err), signed_error=err)


def diagnostics(op):
    p = op.SPEC["parameters"] | op.SPEC["settings"]["stress"]
    stats = {}
    for gap in (44, 45, 46):
        for base in (0, 90, 223, 397):
            sample = [[z, int(i < base + gap*z), z] for z in (0, 1) for i in range(450)]
            if _estimate(sample, .1)[1] != (gap < 45):
                raise ArithmeticError("cutoff equality")
    changes, accepted, legacy = [], [], []
    for seed in range(60000, 60128):
        w = op.generate(seed, p)
        obs = op.observe(w, p)
        old = op.decide(obs, p, op.SPEC["proposal"])
        estimate, fallback = _estimate(obs["sample"], .1)
        if not fallback:
            accepted.append((estimate-w["effect"])**2)
        legacy.append(score(w, old, p)["score"])
        if abs(old["estimate"] - estimate) > 1e-10:
            changes.append(seed)
    if changes != [60005, 60019, 60096]:
        raise ArithmeticError("threshold regression")
    n = 128 - len(accepted)
    stats.update(boundary_tests=12, corrected_seeds=len(changes), legacy_mse=fmean(legacy),
                 corrected_fallbacks=n, accepted_mse=fmean(accepted),
                 fallback_mse=p["magnitude"]**2, zero_rule_mse=p["magnitude"]**2,
                 corrected_mse=(sum(accepted)+n*p["magnitude"]**2)/128)
    for stage, confounding in product((.12, .36), (0., .72)):
        pars = p | dict(first_stage=stage, treatment_confounding=.63, outcome_confounding=confounding)
        samples = [generate(i, pars) for i in range(10000, 10064)]
        for cutoff in (.05, .10, .15):
            estimates = [_estimate(op.observe(w, pars)["sample"], cutoff) for w in samples]
            key = f"d{stage}_u{confounding}_cut{cutoff}"
            stats[key+"_fallbacks"] = sum(flag for _, flag in estimates)
            stats[key+"_mse"] = fmean((est-w["effect"])**2 for (est, _), w in zip(estimates, samples))
    return stats
