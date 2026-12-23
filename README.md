# Experimental identification under incomplete compliance and confounding

[Read the paper](paper/gnn-domain-causal-discovery.pdf) · [Manuscript source](docs/manuscript/) · [Reproduce the work](docs/release.md) · [Evidence](evidence/) · [Contribute](docs/HANDOFF.md) · [Source on main](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery/tree/main)

Daniel Ari Friedman · Active Inference Institute · [daniel@activeinference.institute](mailto:daniel@activeinference.institute)

**Preprint** · [DOI 10.5281/zenodo.25581505](https://doi.org/10.5281/zenodo.25581505) · [Concept DOI 10.5281/zenodo.25247922](https://doi.org/10.5281/zenodo.25247922) · [Source release v2026.12.23](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery/tree/v2026.12.23) · [Zenodo record 25581505](https://zenodo.org/records/25581505) · [alphaXiv AI Track discussion](https://www.alphaxiv.org/abs/2612.experimental-identification-compliance-confounding) · [Exploratory analysis](exploratory/) · [Offline HTML](paper/gnn-domain-causal-discovery.html)

For software citations, use the [GNN release index](https://github.com/ActiveInferenceInstitute/.github/blob/main/standards/gnn-releases.md) and the [core archive](https://doi.org/10.5281/zenodo.25306355). For an exact replay, follow the original engine revisions recorded with each result. The calendar date groups releases and does not override those pins.

## Audit-conditioned causal discovery

When does conditioning on an imperfect compliance audit improve graph recovery?

Condition graph likelihoods on noisy per-trial evidence of intervention completion. The score measures graph misclassification loss per campaign. Lower raw scores are better.

[Design](studies/primary/discussion.md) · [GNN model](studies/primary/model.gnn.md) · [Operators](studies/primary/operators.py) · [Settings](settings/primary.json) · [Earlier results](evidence/primary.json) · [Validation results](evidence/validation-primary.json)

## Encouragement under latent confounding

When does randomized encouragement recover a causal effect more accurately than treatment association?

Use the randomized assignment contrast and measured first stage to estimate the effect of receipt. The score measures squared effect error per sample. Lower raw scores are better.

[Design](studies/second/discussion.md) · [GNN model](studies/second/model.gnn.md) · [Operators](studies/second/operators.py) · [Settings](settings/second.json) · [Earlier results](evidence/second.json) · [Validation results](evidence/validation-second.json)

Both studies use paired synthetic worlds. Keep their units separate. Each policy acts on the observations it can access by the decision deadline. The evaluator can use hidden states when scoring those choices. A tied score can arise even when the actions differ.

[Research context](studies/synthesis.md) · [Formal assumptions](formal/README.md) · [Shared methods](https://github.com/ActiveInferenceInstitute/gnn-research) · [Independent checks](https://github.com/ActiveInferenceInstitute/gnn-benchmarks)

## Run the offline checks

Use Python 3.14 or 3.15, Git and a POSIX shell. Run the commands from the repository root. Only execute trusted local study components.

```sh
export PYTHON=python3.15
sh run.sh quick
sh run.sh check
PYTHON=python3.14 sh run.sh check
```

## Compare the same sample across engines

Choose `primary` or `second` and specify the sample explicitly. The `historical` ledgers contain the original study runs. The `validation` ledgers use an independent generator and evaluator. The `registered` sample belongs to the subsequent public protocol. Run its full verification after the corresponding draw and evidence have been committed.

```sh
PYTHON=python3.15 sh run.sh round verify --all
sh run.sh inference primary --sample registered --backend reference
sh run.sh inference second --sample validation --backend reference
sh run.sh inference primary --sample historical --backend reference
```

For the optional native checks, keep the same study and sample. Use a configured CPU JAX environment with 64-bit precision. RxInfer requires Julia and its pinned project dependencies. Install them before an offline run.

```sh
PYTHON=/path/to/jax/bin/python sh run.sh inference primary --sample registered --backend jax
PYTHON=python3.15 sh run.sh inference primary --sample registered --backend rxinfer
```

Compare only estimates that share the same labels, observation rules and prior. The two settings within a sample reuse worlds. Compute the change within each matched world before estimating its uncertainty. These simulations require separate empirical validation.

## Replay the earlier studies

```sh
sh run.sh study plan second
sh run.sh study verify primary
sh run.sh validate --all --quick
sh run.sh full
python3.15 examples/trace.py second
```

The earlier paired studies each use 64 development worlds and 128 worlds in each of two evaluation settings. The [validation summary](evidence/validation-summary.json) covers 512 fresh labels per study under each setting. Preserve the old ledgers when comparing new implementations.

## Earlier controls and reproduction notes

[Study protocol](docs/generative.md) · [Shared methodology](vendor/gnn_research/METHODS.md) · [Claims](docs/claims.md) · [Build the paper](docs/manuscript/README.md) · [License](LICENSE)

The original controls retain their historical model names and file identifiers. The new study protocols use separate records. The [developer guide](docs/README.md) covers the original fixtures.

**When should an investigator change the system?**

This offline experiment compares uniform random, greedy information gain, and exact two-step planning at a common intervention budget. A three-node chain and fork agree on every passive outcome. Setting the middle node separates their predictions. A collider provides a distinguishable control and a fourth world introduces an evaluator-only latent common cause.

[Methods and trace contract](docs/methods.md) · [Executable GNN model](models/bounded-intervention.gnn.md) · [Developer guide](docs/README.md) · [Contribute](docs/HANDOFF.md) · [Program standards](https://github.com/ActiveInferenceInstitute/gnn-research/blob/main/STANDARDS.md)

### Run the bounded experiment

Use Python 3.14 or newer. The project uses the standard library and needs no credentials.

```sh
sh run.sh
python3 experiment.py --check-model
python3 experiment.py --config fixtures/small.json --seed 17 --output output/run-17.json
python3 scripts/paper_data.py
```

The replay writes a public trace and `output/run-17.evaluator.json`. The evaluator file contains the true world, node uniforms, and causal scores. Use `--world fork`, `--world collider`, or `--world confounded` to select another synthetic world. The [audited evidence](evidence/pilot.json) records the exact prior-weighted design calculation and paired development runs. Greedy and lookahead choose the same first intervention for all 64 two-observation histories in this fixture. The pilot uses fixed synthetic mechanisms.

### Run the synthetic reference

```sh
python3 reference.py
```

The original offline v1 reference is a separate filtering regression over two independent trials under `do(Y=1)`, observing first `X=1` and then `X=0`. It checks the reference GNN digest against the stored parser record and emits one `gnn-research/reference-v1` JSON object. Inspect [the expected output](tests/expected.json).

[Agent instructions](AGENTS.md) · [Citation](CITATION.cff) · [License](LICENSE)

### Follow-up analysis

Can changing only prior weights break the first-action agreement?

Greedy and lookahead chose different first actions in 2 of 5 settings. The largest expected lookahead gain was 0.000567 nats. The prior choices are exploratory and each setting reweights the same three fixed mechanisms.

Regenerate just this [analysis](evidence/robustness.json) with `sh run.sh robustness`. The [calculation](scripts/robustness.py) and [tests](tests/test_robustness.py) accompany the results. Run `sh run.sh evidence` for both the original pilot and the follow-up. Use `git diff --exit-code -- evidence` to check the regenerated records.

Reproduce the model comparison with `sh run.sh model`. Use `sh run.sh robustness` for sensitivity analysis. The [extension](evidence/extension.json), [integration checks](evidence/integration.json) and [assumption checks](evidence/domain-check.json) record different parts of the audit. Read the [public baseline and citation notes](docs/release.md) before interpreting them.
