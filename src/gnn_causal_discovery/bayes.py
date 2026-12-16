"""Immutable public observations and exact finite Bayesian updates."""

from dataclasses import dataclass
from fractions import Fraction
from math import fsum, log

from .scm import BITS, NODES, OUTCOMES, Action, Graph, Outcome, law

type Belief = tuple[Fraction, ...]


@dataclass(frozen=True, slots=True)
class Observation:
    action: Action | None
    values: Outcome
    cost: int

    def __post_init__(self) -> None:
        if (
            type(self.values) is not tuple
            or len(self.values) != len(NODES)
            or any(type(x) is not int or x not in BITS for x in self.values)
        ):
            raise ValueError("An observation must contain all three binary outcomes")
        if type(self.cost) is not int or (
            self.cost != 0 if self.action is None else self.cost <= 0
        ):
            raise ValueError("Passive observations are free and interventions consume budget")
        if self.action is not None and (
            type(self.action) is not Action
            or self.values[NODES.index(self.action.target)] != self.action.value
        ):
            raise ValueError("Outcome conflicts with its hard intervention")


@dataclass(frozen=True, slots=True)
class View:
    history: tuple[Observation, ...]
    remaining: int

    def __post_init__(self) -> None:
        if type(self.history) is not tuple or any(
            type(row) is not Observation for row in self.history
        ):
            raise ValueError("Expected a tuple of public observations")
        if type(self.remaining) is not int or not 0 <= self.remaining <= 2:
            raise ValueError("Invalid remaining intervention count")


def update(
    graphs: tuple[Graph, ...], prior: Belief, action: Action | None, outcome: Outcome
) -> tuple[Fraction, Belief]:
    index = OUTCOMES.index(outcome)
    joint = tuple(
        weight * law(graph, action)[index] for graph, weight in zip(graphs, prior, strict=True)
    )
    marginal = sum(joint, Fraction())
    return marginal, tuple(value / marginal for value in joint) if marginal else ()


def infer(graphs: tuple[Graph, ...], prior: Belief, view: View) -> Belief:
    if type(view) is not View:
        raise ValueError("An immutable public View is required")
    for sample in view.history:
        marginal, prior = update(graphs, prior, sample.action, sample.values)
        if not marginal:
            raise ValueError("Observation has no predictive mass under the candidate set")
    return prior


def entropy(belief: Belief) -> float:
    return -fsum(float(weight) * log(weight) for weight in belief if weight)


def winner(graphs: tuple[Graph, ...], belief: Belief) -> Graph:
    # max returns the first maximizer in fixture order.
    return graphs[max(range(len(graphs)), key=belief.__getitem__)]
