"""Enumerate the joint trial law, marginalizing hidden completion for the risk audit."""
from itertools import product
from math import comb, fsum
from random import Random


def _law(fork, p):
    for c, a, x in product((False, True), repeat=3):
        receipt = p["compliance"] if c else 1 - p["compliance"]
        report = p["accuracy"] if a == c else 1 - p["accuracy"]
        response = .5 + (1 if x else -1) * p["strength"] * c * fork
        yield (c, a, x), receipt * report * response


def generate(seed, p):
    rng = Random(seed)
    fork = int(rng.random() < .5)
    cells, masses = zip(*_law(fork, p))
    return dict(fork=fork, trials=[dict(completed=c, audit=a, readout=x)
                                  for c, a, x in rng.choices(cells, masses, k=p["trials"])])


def score(world, decision, p):
    miss = decision["probability"] if not world["fork"] else 1 - decision["probability"]
    return dict(score=int(bool(decision["predict_fork"]) ^ bool(world["fork"])),
                recovery=miss * miss, posterior=decision["probability"])


def _risk(op, p):
    n = p["trials"]
    # Counts in the four observable cells suffice for the likelihood ratio.
    values = []
    for fork in (0, 1):
        prob = [fsum(m for (_, a, x), m in _law(fork, p) if (a, x) == pair)
                for pair in product((0, 1), repeat=2)]
        for i in range(n + 1):
            for j in range(n - i + 1):
                for k in range(n - i - j + 1):
                    counts = (i, j, k, n-i-j-k)
                    mass, remaining = .5, n
                    reads = []
                    for b, count in enumerate(counts):
                        mass *= comb(remaining, count) * prob[b]**count
                        remaining -= count
                        reads += [dict(audit=b//2, readout=b%2)] * count
                    decision = op.decide(dict(readouts=reads), p, op.SPEC["proposal"])
                    values.append((mass, mass * (fork - decision["probability"])**2))
    total, loss = map(fsum, zip(*values))
    if abs(total - 1) > 1e-10:
        raise ArithmeticError("multinomial mass")
    return loss


def diagnostics(op):
    p = op.SPEC["parameters"]
    return {f"brier_c{c}_q{q}_{mode}": _risk(op, p | dict(compliance=c, accuracy=q) | update)
            for c, q in product((.22, .4), (.58, .94))
            for mode, update in (("fixed", {}), ("oracle", dict(model_compliance=c, model_accuracy=q)))}
