# Bounded causal discovery API

These are checkout-local Python interfaces for the original hard-intervention control, not an installed package or an entry point for the later compliance and encouragement studies. See the [methods](../methods.md) for the experiment and trace contract.

## Configuration and exact posterior

- [`scm.load_config(path)`](../../src/gnn_causal_discovery/scm.py) takes a `pathlib.Path` such as [`fixtures/small.json`](../../fixtures/small.json) and returns a `Config`. Pass its `graphs` (three candidates in fixture order) and parallel `prior` (`Fraction` weights) to the inference and design functions. The loader checks the schema and `X,Y,Z` order, topologically ordered factors with complete rational Bernoulli tables, unique graph names, a positive prior summing to one, and integer limits: 0–32 passive reads, 1–2 interventions, and 1–100 credits per intervention. `config.challenge` is not a posterior candidate.
- `scm.Action(target, value)` is a hard assignment to `X`, `Y`, or `Z` with integer bit `0` or `1`; `None` denotes a passive read. `scm.law(graph, action)` returns eight `Fraction` probabilities in `scm.OUTCOMES` order (`000` through `111`). It keeps every factor for a passive read, replaces the assigned node's factor for an intervention, and sums out latent states if present.
- [`bayes.Observation(action, values, cost)` and `bayes.View(history, remaining)`](../../src/gnn_causal_discovery/bayes.py) are immutable. Supply a full tuple of three integer bits in `X,Y,Z` order, consistent with the assignment, and an integer cost of zero for passive reads or positive for interventions. A view takes a tuple of `Observation` objects and an integer remaining intervention count from 0 to 2, not a remaining credit balance. Invalid field values rejected by domain validation raise `ValueError`; missing or unexpected constructor arguments raise `TypeError`.
- `bayes.update(graphs, prior, action, outcome)` multiplies each graph weight by its regime likelihood and returns `(predictive_mass, posterior)`. The posterior is a tuple of normalized `Fraction` weights in graph order, or `()` if the predictive mass is zero. `bayes.infer(graphs, prior, view)` applies these updates to the history and returns the exact posterior; it rejects a non-`View` or a record with no predictive mass with `ValueError`. The fixture's chain and fork have identical passive likelihoods, so passive reads cannot change their odds.

## Schedule, decisions, and entropy

[`simulation.trial_clock(config)`](../../src/gnn_causal_discovery/simulation.py) returns the zero-based range of passive reads plus interventions. The fixture schedules free reads on trials 0 and 1, then one hard assignment costing one credit on each of trials 2 and 3. The caller runs the passive phase, passes the history before each intervention, and appends the realized observation afterward. `choose` does not advance the clock or spend a credit.

[`design.choose(graphs, prior, view, policy, policy_random)`](../../src/gnn_causal_discovery/design.py) returns `(action, posterior)` for the supplied history. It infers first, then requires a separate sampler of exactly type `random.Random` (`TypeError` for subclasses, including `SystemRandom`). Pass `Policy.RANDOM`, `Policy.GREEDY`, or `Policy.LOOKAHEAD` to `choose` and `design.expected_entropy`. Convert a caller-supplied name with `Policy(name)` before either call, even at zero budget. This conversion accepts the exact strings `random`, `greedy`, and `lookahead` and raises `ValueError` for other strings. The registered functions do not validate raw strings. With interventions left, an unrecognized string selects lookahead. With none left, the functions ignore the policy. At zero remaining interventions, `choose` returns `(None, posterior)` without drawing from the sampler.

| Policy | Intervention choice |
| --- | --- |
| `random` | Uniform over the six assignments. |
| `greedy` | Minimize expected posterior entropy after the next observation. |
| `lookahead` | Minimize expected terminal entropy over the remaining interventions, allowing the next choice to depend on each positive-mass outcome. |

Deterministic choices take the first assignment within `1e-12` nats of the minimum, in `X=0,X=1,Y=0,Y=1,Z=0,Z=1` order. `bayes.entropy(belief)` returns Shannon entropy as a float in nats. `design.expected_entropy(graphs, belief, policy, passive, remaining)` returns expected **terminal** entropy in nats, starting from the supplied belief. It enumerates future passive reads first, then integrates over intervention outcomes and policy choices without sampling. With no future trials it returns the current entropy; with zero interventions but pending passive reads it still integrates those reads.

## Check a policy name supplied by a caller

From the checkout root, [the decision example](../../examples/policy_decision.py) accepts a public view after the passive reads. It converts the supplied name to a `Policy` before choosing an action or computing the expected terminal entropy. An invalid name raises `ValueError` even at zero budget and leaves the policy random stream unchanged.

```python
from pathlib import Path
from random import Random

from examples.policy_decision import decision
from src.gnn_causal_discovery.bayes import Observation, View
from src.gnn_causal_discovery.scm import load_config

config = load_config(Path("fixtures/small.json"))
history = (Observation(None, (0, 0, 0), 0), Observation(None, (1, 1, 1), 0))
view = View(history, config.intervention_budget)
action, posterior, terminal = decision(config, view, "greedy", Random(17))
assert action is not None and sum(posterior) == 1 and terminal >= 0
```

This example imports through `src.gnn_causal_discovery`. Use that same prefix for all its inputs. The direct example below uses `PYTHONPATH=src` in a separate process. Mixing both import paths creates distinct Python classes and fails the strict view checks.

## Evaluator boundary

`scm.draw(graph, action, seed, trial)` is for the evaluator: it samples factors topologically (forcing any assigned bit) and returns `(observed_triple, {"uniforms": ..., "state": ...})`. It uses a separately addressed `scm.address(seed, "world", trial, node)` sampler per node. Replay passes only `scm.address(seed, "policy", trial)` to `choose`, alongside the public view, candidates and prior. Do not pass truth, latent state, world noise, replay seed, or evaluator scores into a policy. `simulation.run(config, seed, world=None)` compares all three policies and returns `(public, evaluator)` dictionaries. The public runs record frames and the terminal MAP graph (ties use fixture order) and posterior (rational strings keyed by graph name). The evaluator records truth, hidden events and scores, including mean held-out predictive cross-entropy across six assignments; structural scores are `None` for the out-of-candidate confounded world.

## Read-only example

From the repository root, run this block with `PYTHONPATH=src` and Python 3.14 or 3.15 (`-B` disables bytecode writes). It uses only the checkout and standard library. The example supplies two passive reads and a hard `Y=1` read, then asks lookahead for the last intervention. It asserts the exact posterior in chain, fork, collider order and checks that the remaining intervention lowers expected entropy. The line printed is `512/1533, 128/219, 125/1533`; this is the posterior before the next action, not an evaluator score.

```python
from fractions import Fraction
from pathlib import Path
from random import Random

from gnn_causal_discovery.bayes import Observation, View, entropy
from gnn_causal_discovery.design import Policy, choose, expected_entropy
from gnn_causal_discovery.scm import Action, load_config

config = load_config(Path("fixtures/small.json"))
view = View((
    Observation(None, (0, 0, 0), 0),
    Observation(None, (1, 1, 1), 0),
    Observation(Action("Y", 1), (1, 1, 1), config.intervention_cost),
), remaining=config.intervention_budget - 1)
policy = Policy("lookahead")
action, posterior = choose(config.graphs, config.prior, view, policy, Random(17))
assert action is not None
assert posterior == (Fraction(512, 1533), Fraction(896, 1533), Fraction(125, 1533))
assert expected_entropy(config.graphs, posterior, policy, 0, view.remaining) < entropy(posterior)
print(", ".join(map(str, posterior)))
```
