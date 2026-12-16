"""Run matched investigation policies with evaluator-only causal truth."""

from dataclasses import asdict
from fractions import Fraction
from math import fsum, log

from .bayes import Belief, Observation, View, entropy, winner
from .design import Policy, choose
from .scm import ACTIONS, NODES, TIME_UNIT, Config, Graph, address, draw, law

PUBLIC = "gnn-causal-discovery/public-v1"
EVALUATOR = "gnn-causal-discovery/evaluator-v1"


def trial_clock(config: Config) -> range:
    return range(config.passive_reads + config.intervention_budget)


def posterior_record(graphs: tuple[Graph, ...], belief: Belief) -> dict[str, str]:
    return {graph.name: str(weight) for graph, weight in zip(graphs, belief, strict=True)}


def score(graphs: tuple[Graph, ...], truth: Graph, belief: Belief) -> dict:
    estimate = winner(graphs, belief)
    by_intervention = {}
    for action in ACTIONS:
        actual = law(truth, action)
        predicted = [
            sum(
                (
                    weight * law(candidate, action)[index]
                    for weight, candidate in zip(belief, graphs, strict=True)
                ),
                Fraction(),
            )
            for index in range(len(actual))
        ]
        by_intervention[f"{action.target}={action.value}"] = -fsum(
            float(value) * log(forecast)
            for value, forecast in zip(actual, predicted, strict=True)
            if value
        )
    return {
        "directed_edge_errors": len(truth.edges ^ estimate.edges) if truth in graphs else None,
        "exact_match": estimate == truth if truth in graphs else None,
        "heldout_cross_entropy_nats": fsum(by_intervention.values()) / len(ACTIONS),
        "heldout_cross_entropy_by_action_nats": by_intervention,
        "terminal_entropy_nats": entropy(belief),
        "max_graph_probability": float(max(belief)),
    }


def replay(config: Config, seed: int, truth: Graph, policy: Policy) -> tuple[dict, dict]:
    rows = []
    evaluator = []
    history: tuple[Observation, ...] = ()
    remaining = config.intervention_budget
    cost = 0
    for trial in trial_clock(config):
        view = View(history, remaining)
        if trial < config.passive_reads:
            action = None
            frame = {"pre_action": asdict(view), "decision": {"kind": "observe", "action": None}}
        else:
            action, belief = choose(
                config.graphs, config.prior, view, policy, address(seed, "policy", trial)
            )
            if action is None:
                raise RuntimeError("Intervention horizon and trial clock disagree")
            frame = {
                "pre_action": asdict(view),
                "posterior": posterior_record(config.graphs, belief),
                "decision": {"kind": "intervene", "action": asdict(action)},
            }
            remaining -= 1
        values, hidden = draw(truth, action, seed, trial)
        price = config.intervention_cost if action is not None else 0
        cost += price
        observation = Observation(action, values, price)
        history += (observation,)
        rows.append(frame | {"trial": trial, "cost": price, "observed": asdict(observation)})
        evaluator.append({"trial": trial, **hidden})
    stop, belief = choose(
        config.graphs,
        config.prior,
        View(history, remaining),
        policy,
        address(seed, "policy", len(history)),
    )
    if stop is not None:
        raise RuntimeError("Unspent intervention quota at terminal stop")
    return (
        {
            "policy": policy,
            "frames": rows,
            "outcome": {
                "status": "budget_exhausted",
                "decision": "stop",
                "spent": cost,
                "posterior": posterior_record(config.graphs, belief),
                "map_graph": winner(config.graphs, belief).name,
            },
        },
        {"policy": policy, "events": evaluator, "scores": score(config.graphs, truth, belief)},
    )


def run(config: Config, seed: int, world: str | None = None) -> tuple[dict, dict]:
    worlds = {graph.name: graph for graph in (*config.graphs, config.challenge)}
    if world is not None and world not in worlds:
        raise ValueError(f"Unknown evaluator world {world!r}")
    truth = worlds[world] if world is not None else config.graphs[0]
    common = {
        "seed": seed,
        "config_sha256": config.digest,
        "time_unit": TIME_UNIT,
        "cost_unit": "intervention credits",
        "nodes": NODES,
        "intervention_budget": config.intervention_budget,
    }
    public = {"schema": PUBLIC, **common, "runs": []}
    evaluator = {
        "schema": EVALUATOR,
        **common,
        "truth": truth.name,
        "truth_edges": sorted(truth.edges),
        "heldout_actions": [asdict(action) for action in ACTIONS],
        "runs": [],
    }
    for policy in Policy:
        decision_trace, truth_trace = replay(config, seed, truth, policy)
        public["runs"].append(decision_trace)
        evaluator["runs"].append(truth_trace)
    return public, evaluator
