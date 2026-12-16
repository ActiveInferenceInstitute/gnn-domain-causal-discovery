# Developer guide

[Project entry](../README.md) · [Methods](methods.md) · [Codex handoff](HANDOFF.md) · [Working agreement](../AGENTS.md) · [Program standards](https://github.com/ActiveInferenceInstitute/gnn-research/blob/main/STANDARDS.md)

Run the offline gate with `PYTHON=python3.12 sh run.sh` or `PYTHON=python3.13 sh run.sh`. It discovers domain and reference tests and checks the starter GNN parser record. Use `uv run --frozen --offline python -m unittest discover -s tests` for a locked environment. The domain model uses a project-specific procedural binding checked by `python3 experiment.py --check-model` and by the domain tests.

- `fixtures/small.json` defines the baseline candidates, prior, and trial schedule, plus an evaluator-only fourth mechanism for the confounding challenge.
- `src/gnn_causal_discovery/scm.py` defines configuration parsing, exact causal laws, and the seeded event generator. `bayes.py` and `design.py` consume the immutable public observations and implement Bayesian updates and policies.
- `simulation.py` pairs policies and scores terminal forecasts in the evaluator. `experiment.py` attaches revision metadata and writes separate canonical JSON artifacts.
- `tests/test_domain.py` independently calculates regime laws from the raw schema and checks exact update, search, replay, and scoring results.
- `scripts/paper_data.py` regenerates `evidence/pilot.json` from local calculations and traces. The [manuscript methods](manuscript/02_methods.md) define the design objective and scoring rules.

No credentials, network, or sibling clone are required. Evidence describes a synthetic fixture and development pilot.

## Reproduction and publication

[Study methods](methods.md) · [Paper and build instructions](manuscript/README.md) · [Release checklist](release.md) · [Pilot data](../evidence/pilot.json) · [Change log](../CHANGELOG.md)
