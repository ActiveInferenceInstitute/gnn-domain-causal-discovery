# Developer guide

[Project entry](../README.md) · [Methods](methods.md) · [Bounded causal discovery API](api/index.md) · [Contribute](HANDOFF.md) · [Working agreement](../AGENTS.md) · [Program standards](https://github.com/ActiveInferenceInstitute/gnn-research/blob/main/STANDARDS.md)

Run the offline checks from the root with `PYTHON=python3.15 sh run.sh check` and `PYTHON=python3.14 sh run.sh check`. Git and a POSIX shell are required. The reference path works from this checkout alone. See [the paper](../paper/gnn-domain-causal-discovery.pdf) and [the build guide](manuscript/README.md) for the separate rendering prerequisites. The [study descriptions](../studies/synthesis.md) explain the paired comparisons. Use `--sample` to select the dataset independently of the backend. The original control and its fixtures are documented below.

- `fixtures/small.json` defines the baseline candidates, prior, and trial schedule, plus an evaluator-only fourth mechanism for the confounding challenge.
- `src/gnn_causal_discovery/scm.py` defines configuration parsing, exact causal laws, and the seeded event generator. `bayes.py` and `design.py` consume the immutable public observations and implement Bayesian updates and policies.
- `simulation.py` pairs policies and scores terminal forecasts in the evaluator. `experiment.py` attaches revision metadata and writes separate canonical JSON artifacts.
- `tests/test_domain.py` independently calculates regime laws from the raw schema and checks exact update, search, replay, and scoring results.
- `scripts/paper_data.py` regenerates `evidence/pilot.json` from local calculations and traces. The [manuscript methods](manuscript/02_methods.md) define the design objective and scoring rules.

No credentials, network, or sibling clone are required. Evidence describes a synthetic fixture and development pilot.

## Reproduction and publication

[Study methods](methods.md) · [Paper and build instructions](manuscript/README.md) · [Release checklist](release.md) · [Pilot data](../evidence/pilot.json) · [Change log](../CHANGELOG.md)
