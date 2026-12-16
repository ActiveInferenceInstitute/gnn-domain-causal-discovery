"""Finite graph inference with audited soft interventions."""

from math import exp, log1p
from random import Random

SPEC = dict(
    name="Audit-conditioned causal discovery",
    question="When does conditioning on an imperfect compliance audit improve graph recovery?",
    unit="graph misclassification loss per campaign", direction="min",
    baseline="marginal_readout", proposal="audit_conditioned",
    latent="graph_direction", observation="intervention_readouts", action="graph_prediction",
    mechanism="Condition graph likelihoods on noisy per-trial evidence of intervention completion.",
    stress="Lower actual compliance and audit accuracy while holding the planning model fixed.",
    recovery="Brier loss for the posterior probability of a fork.",
    limitation="The two graph candidates and independent Bernoulli trials omit richer mechanisms.",
    parameters=dict(trials=18, compliance=0.62, accuracy=0.85, strength=0.34,
                    model_compliance=0.62, model_accuracy=0.85),
    settings=dict(development={}, mechanism=dict(compliance=0.40, accuracy=0.94),
                  stress=dict(compliance=0.22, accuracy=0.58)),
)


def generate(seed, p):
    rng = Random(seed)
    fork = rng.randrange(2)
    trials = []
    for _ in range(p["trials"]):
        completed = rng.random() < p["compliance"]
        audit = completed if rng.random() < p["accuracy"] else not completed
        readout = rng.random() < 0.5 + p["strength"] * (completed and fork)
        trials.append(dict(completed=completed, audit=audit, readout=readout))
    return dict(fork=fork, trials=trials)


def observe(world, p):
    return dict(readouts=[dict(audit=row["audit"], readout=row["readout"])
                          for row in world["trials"]])


def decide(obs, p, arm):
    # Under either graph the audit has the same marginal distribution.
    compliance = p["model_compliance"]
    log_odds = 0.0
    for row in obs["readouts"]:
        if arm == "audit_conditioned":
            sensitivity = p["model_accuracy"] if row["audit"] else 1 - p["model_accuracy"]
            numerator = compliance * sensitivity
            denominator = numerator + (1 - compliance) * (1 - sensitivity)
            conditional = numerator / denominator if denominator else compliance
        else:
            conditional = compliance
        signal = 2 * p["strength"] * conditional
        log_odds += log1p(signal if row["readout"] else -signal)
    if log_odds >= 0:
        probability = 1 / (1 + exp(-log_odds))
    else:
        odds = exp(log_odds)
        probability = odds / (1 + odds)
    return dict(predict_fork=probability >= 0.5, probability=probability)


def score(world, decision, p):
    return dict(score=int(world["fork"] != decision["predict_fork"]),
                recovery=(world["fork"] - decision["probability"]) ** 2)
