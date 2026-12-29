"""Choose one public intervention and compute expected entropy for a named policy."""

from random import Random

from src.gnn_causal_discovery.bayes import Belief, View
from src.gnn_causal_discovery.design import Policy, choose, expected_entropy
from src.gnn_causal_discovery.scm import Action, Config


def decision(
    config: Config, view: View, name: str, policy_random: Random
) -> tuple[Action | None, Belief, float]:
    """Evaluate a policy after the passive phase, including at zero budget."""
    policy = Policy(name)
    action, posterior = choose(config.graphs, config.prior, view, policy, policy_random)
    expected = expected_entropy(config.graphs, posterior, policy, 0, view.remaining)
    return action, posterior, expected
