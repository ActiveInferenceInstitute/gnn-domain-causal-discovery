"""Finite adaptive causal campaigns with partial readouts and noisy audits."""

from functools import cache
from itertools import product
from math import log

from gnn_research.probability import normalize, posterior
from gnn_research.runtime import rng


SPEC = {
    "question": "When should a bounded investigator observe, intervene, audit assignment, or stop?",
    "finding": "Paired graph decision loss and query cost under shared uncertain compliance",
    "limitation": "The three candidate graphs and compact mechanism family omit broader structural misspecification.",
    "unit": "graph decision loss plus query cost per campaign",
    "baseline": "greedy",
    "proposal": "adaptive",
    "direction": "min",
    "development": "calibrated_campaigns",
    "heldout": "shifted_compliance_and_audit",
    "roles": {"graph": "HiddenState", "compliance": "HiddenState", "readout": "Observation", "action": "Action"},
    "parameters": {"budget": 5, "credit_fee": 0.003, "audit_accuracy": 0.83, "observe_cost": 1,
                   "intervene_cost": 2, "audit_cost": 3},
}

BUDGET = SPEC["parameters"]["budget"]
FEE = SPEC["parameters"]["credit_fee"]
AUDIT = SPEC["parameters"]["audit_accuracy"]
GRAPHS = ("chain", "fork", "collider")
LATENTS = tuple(product(GRAPHS, (0.68, 0.84), (0.30, 0.84)))
PRIOR = tuple((0.39, 0.38, 0.23)[GRAPHS.index(g)] / 4 for g, _, _ in LATENTS)
COST = {"stop": 0, "observe": SPEC["parameters"]["observe_cost"],
        **{"set_"+k:SPEC["parameters"]["intervene_cost"] for k in "yxz"},
        **{"audit_"+k:SPEC["parameters"]["audit_cost"] for k in "yxz"}}
RULES = ("random", "greedy", "adaptive_masked", "adaptive")


def assigned(action):
    return None if action == "observe" else action[-1]


def nodes(graph):
    if graph == "chain":
        return ("x", "y", "z")
    if graph == "fork":
        return ("y", "x", "z")
    if graph == "collider":
        return ("x", "z", "y")
    raise ValueError(graph)


def node_chance(graph, q, node, values):
    if graph == "chain" and node == "y":
        return q if values["x"] else 1 - q
    if graph == "fork" and node == "x":
        return q if values["y"] else 1 - q
    if graph != "collider" and node == "z":
        return q if values["y"] else 1 - q
    if graph == "collider" and node == "y":
        return (1 - q, 0.50, q)[values["x"] + values["z"]]
    return 0.5


def public_bits(action, values):
    if action == "observe":
        return values["x"], values["y"]
    return (values["x"],) if assigned(action) == "y" else (values["y"],)


def emission(state, action, accuracy=AUDIT):
    graph, q, compliance = state
    target = assigned(action)
    order = nodes(graph)
    distribution = {}
    for success in (False, True) if target else (False,):
        success_mass = (compliance if success else 1 - compliance) if target else 1.0
        for bits in product((0, 1), repeat=3):
            seen = {}
            mass = success_mass
            for node, bit in zip(order, bits):
                p = 1.0 if success and node == target else node_chance(graph, q, node, seen)
                mass *= p if bit else 1 - p
                seen[node] = bit
            projection = public_bits(action, seen)
            for audit in (0, 1) if action.startswith("audit") else (None,):
                key = projection if audit is None else (*projection, audit)
                likelihood = 1.0 if audit is None else (accuracy if audit == success else 1 - accuracy)
                distribution[key] = distribution.get(key, 0.0) + mass * likelihood
    return distribution


@cache
def kernel(action):
    rows = [emission(state, action) for state in LATENTS]
    return {outcome: tuple(row[outcome] for row in rows) for outcome in rows[0]}


def graph_probability(belief):
    return tuple(sum(weight for weight, latent in zip(belief, LATENTS) if latent[0] == graph)
                 for graph in GRAPHS)


def stop_risk(belief):
    return 1 - max(graph_probability(belief))


def feasible(remaining, audits=True):
    return tuple(action for action, cost in COST.items()
                 if cost <= remaining and (audits or not action.startswith("audit")))


def branches(belief, action):
    for likelihood in kernel(action).values():
        mass = sum(p * q for p, q in zip(belief, likelihood))
        if mass > 0:
            yield mass, posterior(belief, likelihood)


@cache
def select(belief, remaining, mode):
    """Exact risk-to-go or one-action stopping approximation."""
    candidates = [(stop_risk(belief), "stop")]
    for action in feasible(remaining, mode != "adaptive_masked"):
        if action == "stop":
            continue
        cost = COST[action]
        future = sum(mass * (stop_risk(after) if mode == "greedy" else
                            select(after, remaining - cost, mode)[0])
                     for mass, after in branches(belief, action))
        candidates.append((FEE * cost + future, action))
    return min(candidates, key=lambda candidate: candidate[0])


@cache
def compiled_policy_risk(belief, remaining, mode):
    """Evaluate a deterministic campaign through each feasible public branch."""
    _, action = select(belief, remaining, mode)
    if action == "stop":
        return stop_risk(belief)
    cost = COST[action]
    return FEE * cost + sum(
        mass * compiled_policy_risk(after, remaining - cost, mode)
        for mass, after in branches(belief, action))


def make_world(seed, scenario):
    if scenario == "calibrated_campaigns":
        graph, q, compliance = rng(seed, "campaign-state").choices(LATENTS, PRIOR)[0]
        accuracy = AUDIT
    elif scenario == "shifted_compliance_and_audit":
        graph = rng(seed, "heldout-graph").choices(GRAPHS, (0.36, 0.40, 0.24))[0]
        q = rng(seed, "heldout-mechanism").choice((0.72, 0.89))
        compliance = rng(seed, "heldout-compliance").choice((0.18, 0.71))
        accuracy = 0.70
    else:
        raise KeyError(scenario)
    trial_noise = []
    for t in range(BUDGET):
        trial_noise.append({
            label: rng(seed, "campaign-trial", t, label).random()
            for label in ("x", "y", "z", "success", "audit")
        })
    return {"state": (graph, q, compliance), "audit_accuracy": accuracy, "noise": trial_noise}


def trial(exogenous, t, action):
    graph, q, compliance = exogenous["state"]
    noise = exogenous["noise"][t]
    target = assigned(action)
    success = target is not None and noise["success"] < compliance
    values = {}
    for node in nodes(graph):
        values[node] = 1 if success and target == node else int(noise[node] < node_chance(graph, q, node, values))
    projection = public_bits(action, values)
    if action.startswith("audit"):
        correct = noise["audit"] < exogenous["audit_accuracy"]
        projection = (*projection, int(success == correct))
    return projection, {"nodes": values, "success": success}


def run_policy(seed, exogenous, mode):
    belief = PRIOR
    budget = BUDGET
    steps = []
    private = []
    for t in range(BUDGET + 1):
        if mode == "random":
            choices = tuple(action for action in feasible(budget) if action != "stop")
            action = rng(seed, "random-policy", t).choice(choices) if choices else "stop"
        else:
            _, action = select(belief, budget, mode)
        entry = {"t": t, "action": action, "budget_before": budget}
        if action == "stop":
            steps.append(entry)
            break
        observation, hidden = trial(exogenous, t, action)
        budget -= COST[action]
        belief = posterior(belief, kernel(action)[observation])
        steps.append({**entry, "observation": observation, "cost": COST[action]})
        private.append(hidden)
    gp = graph_probability(belief)
    guess = GRAPHS[max(range(len(GRAPHS)), key=gp.__getitem__)]
    return {"trials": steps, "p_graph": dict(zip(GRAPHS, gp)), "guess": guess, "spent": BUDGET - budget}, private


def world(seed, scenario):
    exogenous = make_world(seed, scenario)
    graph = exogenous["state"][0]
    runs = {mode: run_policy(seed, exogenous, mode) for mode in RULES}
    return {
        "scores": {mode: int(public["guess"] != graph) + FEE * public["spent"]
                   for mode, (public, _) in runs.items()},
        "recovery": {mode: -log(public["p_graph"][graph]) for mode, (public, _) in runs.items()},
        "public": {mode: public for mode, (public, _) in runs.items()},
        "truth": {"state": exogenous["state"], "audit_accuracy": exogenous["audit_accuracy"],
                  "trials": {mode: private for mode, (_, private) in runs.items()}},
    }


def microcase():
    chain = ("chain", 0.8, 0.6)
    fork = ("fork", 0.8, 0.6)
    passive_chain = sum(mass for outcome, mass in emission(chain, "observe").items() if outcome[0])
    passive_fork = sum(mass for outcome, mass in emission(fork, "observe").items() if outcome[0])
    readout = [emission(state, "set_y")[(1,)] for state in (chain, fork)]
    audited = [emission(state, "audit_y", 0.5)[(1, 1)] for state in (chain, fork)]
    return {"passive_gap": passive_fork - passive_chain,
            "intervention_gap": readout[1] - readout[0],
            "fair_audit_gap": normalize(audited)[1] - normalize(readout)[1]}
