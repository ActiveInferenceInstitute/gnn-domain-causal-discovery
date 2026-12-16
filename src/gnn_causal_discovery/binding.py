"""Validate procedural axes, mechanisms and decision bindings offline."""

import json
import re
from hashlib import sha256
from pathlib import Path

from .bayes import Observation, infer
from .design import Policy, choose
from .scm import NODES, OUTCOMES, REGIMES, TIME_UNIT, Action, Config, Factor, draw, law, load_config
from .simulation import score, trial_clock

ROOT = Path(__file__).resolve().parents[2]
FIXTURE = ROOT / "fixtures" / "small.json"
MODEL = ROOT / "models" / "bounded-intervention.gnn.md"


def name(symbol: object) -> str:
    if hasattr(symbol, "__qualname__"):
        return symbol.__qualname__
    return f"{symbol.__objclass__.__name__}.{symbol.__name__}"


def check_model(path: Path = MODEL, *, config: Config | None = None) -> str:
    raw = path.read_bytes()
    parsed = re.split(r"^## (.+)$", raw.decode(), flags=re.MULTILINE)
    names = parsed[1::2]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate GNN section")
    actual = {
        key: value.strip().splitlines() for key, value in zip(names, parsed[2::2], strict=True)
    }
    fixture_config = load_config(FIXTURE)
    if config is not None and config.digest != fixture_config.digest:
        raise ValueError("Configuration does not match the executable GNN model")
    config = fixture_config
    graphs, nodes, trials = len(config.graphs), len(NODES), len(trial_clock(config))
    policies, outcomes, regimes = len(Policy), len(OUTCOMES), len(REGIMES)
    factors = {
        "graphProbability": (Config.prior, (graphs,), "float"),
        "mechanism": (Factor.probability, (graphs, nodes), "float"),
        "regimeLaw": (law, (graphs, regimes, outcomes), "float"),
        "noise": (draw, (trials, nodes), "float"),
        "observed": (Observation.values, (policies, trials, nodes), "int"),
        "posterior": (infer, (policies, trials, graphs), "float"),
        "intervention": (choose, (policies, trials), "int"),
        "cost": (Observation.cost, (policies, trials), "int"),
        "terminalLoss": (score, (policies,), "float"),
    }
    required = {
        "StateSpaceBlock": [
            f"{key}[{','.join(map(str, shape))},type={kind}]"
            for key, (_, shape, kind) in factors.items()
        ],
        "FactorBindings": [f"{key}={name(data[0])}" for key, data in factors.items()],
        "AxisBindings": [
            f"graph={graphs}:Config.graphs",
            f"node={nodes}:NODES",
            f"trial={trials}:trial_clock",
            f"regime={regimes}:REGIMES",
            f"outcome={outcomes}:OUTCOMES",
            f"policy={policies}:Policy",
        ],
        "PriorBindings": [f"graphProbability={name(Config.prior)}"],
        "ActionSpace": [
            "observe",
            f"target={name(Action.target)}",
            f"value={name(Action.value)}",
            "stop",
            *Policy,
        ],
        "Time": ["DiscreteTrial", f"ModelTimeHorizon={trials}", f"TimeUnit={TIME_UNIT}"],
        "Connections": [
            "mechanism>regimeLaw",
            "intervention>regimeLaw",
            "regimeLaw>observed",
            "noise>observed",
            "observed>posterior",
            "graphProbability>posterior",
            "posterior>intervention",
            "intervention>cost",
            "posterior>terminalLoss",
        ],
    }
    for section, value in required.items():
        if actual.get(section) != value:
            raise ValueError(f"Model drift in {section}")
    fixture = json.loads(FIXTURE.read_text())
    for metadata in ("schema", "challenge", "graphs"):
        fixture.pop(metadata)
    pairs = [line.split("=", 1) for line in actual["InitialParameterization"]]
    init = {key: json.loads(value) for key, value in pairs}
    if init != fixture or len(init) != len(pairs):
        raise ValueError("Model drift in InitialParameterization")
    table = json.loads("\n".join(actual["ConditionalTables"]))
    fixture = json.loads(FIXTURE.read_text())
    if table != {"graphs": fixture["graphs"], "challenge": fixture["challenge"]}:
        raise ValueError("Model drift in ConditionalTables")
    return sha256(raw).hexdigest()
