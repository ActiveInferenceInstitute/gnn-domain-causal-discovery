"""Exact finite structural causal models and independently addressed draws."""

import json
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import product
from pathlib import Path
from random import Random

CONFIG = "gnn-causal-discovery/config-v1"
TIME_UNIT = "trial"
NODES = ("X", "Y", "Z")
BITS = (0, 1)
type Outcome = tuple[int, ...]
OUTCOMES = tuple(product(BITS, repeat=len(NODES)))


def json_bytes(value: object) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n").encode()


def address(seed: int, stream: str, trial: int, node: str = "") -> Random:
    return Random(int.from_bytes(sha256(f"{seed}/{stream}/{trial}/{node}".encode()).digest()))


@dataclass(frozen=True, slots=True, order=True)
class Action:
    target: str
    value: int

    def __post_init__(self) -> None:
        if self.target not in NODES or type(self.value) is not int or self.value not in BITS:
            raise ValueError("Invalid intervention target or binary value")


ACTIONS = tuple(Action(node, bit) for node in NODES for bit in BITS)
REGIMES = (None, *ACTIONS)


@dataclass(frozen=True, slots=True)
class Factor:
    node: str
    parents: tuple[str, ...]
    p_one: tuple[Fraction, ...]

    def probability(self, state: dict[str, int]) -> Fraction:
        index = 0
        for parent in self.parents:
            index = 2 * index + state[parent]
        return self.p_one[index]


@dataclass(frozen=True, slots=True)
class Graph:
    name: str
    factors: tuple[Factor, ...]

    @property
    def edges(self) -> frozenset[tuple[str, str]]:
        return frozenset(
            (parent, factor.node) for factor in self.factors for parent in factor.parents
        )


@dataclass(frozen=True, slots=True)
class Config:
    passive_reads: int
    intervention_budget: int
    intervention_cost: int
    prior: tuple[Fraction, ...]
    graphs: tuple[Graph, ...]
    challenge: Graph
    digest: str


def _unique(pairs: list[tuple[str, object]]) -> dict:
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError("Duplicate configuration key")
    return value


def _graph(raw: dict, expected_nodes: set[str]) -> Graph:
    if not isinstance(raw, dict) or set(raw) != {"name", "factors"}:
        raise ValueError("Unknown graph fields")
    if not isinstance(raw["name"], str) or not raw["name"]:
        raise ValueError("Every graph must have a name")
    if not isinstance(raw["factors"], list):
        raise ValueError("Factors must be ordered topologically")
    seen = set()
    factors = []
    for row in raw["factors"]:
        if not isinstance(row, dict) or set(row) != {"node", "parents", "p_one"}:
            raise ValueError("Unknown factor fields")
        node = row["node"]
        if not isinstance(node, str) or node not in expected_nodes or node in seen:
            raise ValueError("Unknown or repeated factor node")
        if (
            not isinstance(row["parents"], list)
            or any(not isinstance(parent, str) or parent not in seen for parent in row["parents"])
            or len(set(row["parents"])) != len(row["parents"])
        ):
            raise ValueError("Parent indices must be unique and topologically earlier")
        parents = tuple(row["parents"])
        if not isinstance(row["p_one"], list) or not all(isinstance(x, str) for x in row["p_one"]):
            raise ValueError("Conditional tables must use rational strings")
        rate = tuple(Fraction(x) for x in row["p_one"])
        if len(rate) != 2 ** len(parents) or any(not 0 < p < 1 for p in rate):
            raise ValueError("Conditional tables must be complete and strictly interior")
        factors.append(Factor(node, parents, rate))
        seen.add(node)
    if seen != expected_nodes:
        raise ValueError("Graph is missing factors")
    return Graph(raw["name"], tuple(factors))


def load_config(path: Path) -> Config:
    raw = json.loads(path.read_text(), object_pairs_hook=_unique)
    fields = {
        "schema",
        "nodes",
        "passive_reads",
        "intervention_budget",
        "intervention_cost",
        "prior",
        "graphs",
        "challenge",
    }
    if not isinstance(raw, dict) or set(raw) != fields or raw["schema"] != CONFIG:
        raise ValueError("Unknown or incomplete configuration schema")
    if raw["nodes"] != list(NODES):
        raise ValueError("The public model uses the ordered nodes X, Y, Z")
    passive, budget, cost = (
        raw[name] for name in ("passive_reads", "intervention_budget", "intervention_cost")
    )
    if any(type(value) is not int for value in (passive, budget, cost)) or (
        not 0 <= passive <= 32 or not 1 <= budget <= 2 or not 1 <= cost <= 100
    ):
        raise ValueError("Invalid passive reads, intervention horizon, or cost")
    if not isinstance(raw["graphs"], list) or len(raw["graphs"]) != 3:
        raise ValueError("There must be exactly three candidate graphs")
    graphs = tuple(_graph(row, set(NODES)) for row in raw["graphs"])
    challenge = _graph(raw["challenge"], {*NODES, "H"})
    if len({graph.name for graph in (*graphs, challenge)}) != 4:
        raise ValueError("Graph labels must be unique")
    if (
        not isinstance(raw["prior"], list)
        or len(raw["prior"]) != len(graphs)
        or not all(isinstance(x, str) for x in raw["prior"])
    ):
        raise ValueError("Provide one rational prior weight for each graph")
    prior = tuple(Fraction(x) for x in raw["prior"])
    if sum(prior) != 1 or any(weight <= 0 for weight in prior):
        raise ValueError("The prior must be positive and sum to one")
    return Config(
        passive, budget, cost, prior, graphs, challenge, sha256(json_bytes(raw)).hexdigest()
    )


@cache
def law(graph: Graph, action: Action | None) -> tuple[Fraction, ...]:
    """Enumerate the observed joint law, marginalizing any latent node."""
    outcomes = dict.fromkeys(OUTCOMES, Fraction())
    for bits in product(BITS, repeat=len(graph.factors)):
        state = {}
        mass = Fraction(1)
        for value, factor in zip(bits, graph.factors, strict=True):
            if action is not None and factor.node == action.target:
                mass *= value == action.value
            else:
                p = factor.probability(state)
                mass *= p if value else 1 - p
            state[factor.node] = value
        outcomes[tuple(state[node] for node in NODES)] += mass
    return tuple(outcomes.values())


def draw(graph: Graph, action: Action | None, seed: int, trial: int) -> tuple[Outcome, dict]:
    """Draw one realized world without passing its noise to any observer."""
    noise = {
        factor.node: address(seed, "world", trial, factor.node).random() for factor in graph.factors
    }
    state = {}
    for factor in graph.factors:
        state[factor.node] = (
            action.value
            if action is not None and factor.node == action.target
            else int(noise[factor.node] < factor.probability(state))
        )
    return tuple(state[node] for node in NODES), {"uniforms": noise, "state": state}
