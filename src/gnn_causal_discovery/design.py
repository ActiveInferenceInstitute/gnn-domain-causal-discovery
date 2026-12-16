"""Exact two-query design with greedy and uniform random comparisons."""

from collections.abc import Iterator
from enum import StrEnum
from fractions import Fraction
from functools import lru_cache
from math import fsum
from random import Random

from .bayes import Belief, View, entropy, infer, update
from .scm import ACTIONS, OUTCOMES, Action, Graph

TIE_TOLERANCE = 1e-12


class Policy(StrEnum):
    RANDOM = "random"
    GREEDY = "greedy"
    LOOKAHEAD = "lookahead"


def branches(
    graphs: tuple[Graph, ...], belief: Belief, action: Action | None
) -> Iterator[tuple[Fraction, Belief]]:
    for outcome in OUTCOMES:
        prob, posterior = update(graphs, belief, action, outcome)
        if prob:
            yield prob, posterior


def action_values(graphs: tuple[Graph, ...], belief: Belief, depth: int) -> tuple[float, ...]:
    return tuple(
        fsum(
            float(prob) * optimal_entropy(graphs, posterior, depth - 1)
            for prob, posterior in branches(graphs, belief, action)
        )
        for action in ACTIONS
    )


@lru_cache(maxsize=16384)
def optimal_entropy(graphs: tuple[Graph, ...], belief: Belief, depth: int) -> float:
    if depth == 0:
        return entropy(belief)
    return min(action_values(graphs, belief, depth))


def minimize(values: tuple[float, ...]) -> int:
    best = min(values)
    return next(index for index, value in enumerate(values) if value <= best + TIE_TOLERANCE)


def policy_actions(
    graphs: tuple[Graph, ...], belief: Belief, policy: Policy, remaining: int
) -> tuple[Action, ...]:
    if policy == Policy.RANDOM:
        return ACTIONS
    depth = 1 if policy == Policy.GREEDY else remaining
    index = minimize(action_values(graphs, belief, depth))
    return (ACTIONS[index],)


def choose(
    graphs: tuple[Graph, ...], prior: Belief, view: View, policy: Policy, policy_random: Random
) -> tuple[Action | None, Belief]:
    belief = infer(graphs, prior, view)
    if type(policy_random) is not Random:
        raise TypeError("Expected a separate policy random stream")
    if not view.remaining:
        return None, belief
    actions = policy_actions(graphs, belief, policy, view.remaining)
    return policy_random.choice(actions), belief


@lru_cache(maxsize=16384)
def expected_entropy(
    graphs: tuple[Graph, ...], belief: Belief, policy: Policy, passive: int, remaining: int
) -> float:
    """Integrate all future histories under the specified policy and graph prior."""
    if passive:
        return fsum(
            float(prob) * expected_entropy(graphs, next_belief, policy, passive - 1, remaining)
            for prob, next_belief in branches(graphs, belief, None)
        )
    if not remaining:
        return entropy(belief)
    alternatives = policy_actions(graphs, belief, policy, remaining)
    return fsum(
        float(prob) * expected_entropy(graphs, posterior, policy, 0, remaining - 1)
        for action in alternatives
        for prob, posterior in branches(graphs, belief, action)
    ) / len(alternatives)
