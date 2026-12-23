# Reproducibility

## Evidence map

All quantitative claims in the manuscript trace to retained records under `evidence/`, `exploratory/` and `studies/`. Table [@tbl:evidence-map] maps the principal files to their role and to the figures and tables that display them.

| Evidence file | Content | Manuscript use |
|---|---|---|
| `evidence/pilot.json` | Fixture design, exact entropy, 40 pilot episodes and paired differences | [@fig:panel1], [@fig:panel2], [@fig:panel3], [@fig:panel4] |
| `evidence/robustness.json` | Prior-sensitivity histories and differing first-action mass | [@fig:panel5] |
| `evidence/extension.json` | Fixed-schedule exact two-trial Bayes error across readouts | [@fig:panel6] |
| `evidence/domain-check.json` | Imperfect-audit flip-rate comparison with calibrated and perfect-fit models | [@tbl:audit-noise], [@prop:fair-audit-odds] |
| `evidence/model-study.json` | Separate known-compliance two-assay comparison | Earlier controls and `docs/claims.md` |
| `evidence/generative.json`, `evidence/trials.jsonl`, `evidence/evaluator.jsonl` | Adaptive-campaign public and evaluator records | [@tbl:campaign-risks], [@tbl:campaign-heldout], [@fig:panel7] |
| `evidence/primary.json`, `evidence/second.json` | Original paired studies: 64 development and 128 mechanism and stress worlds each | [@tbl:study1-original], [@tbl:study2-original] |
| `evidence/validation-primary.json`, `evidence/validation-second.json`, `evidence/validation-summary.json` | Independent validation on 512 fresh paired worlds per setting | [@tbl:validation], [@tbl:study1-diagnostics] |
| `evidence/diagnostics-primary.json`, `evidence/diagnostics-second.json` | Study I channel-misspecification diagnostics and Study II threshold replay | [@tbl:study1-diagnostics], Results text |
| `evidence/public-primary.json`, `evidence/public-second.json`, `evidence/public-summary.json` | Preregistered prospective replication on 512 fresh public labels per study | [@tbl:replication] |
| `exploratory/primary.json`, `exploratory/second.json`, `exploratory/margins.json` | Exploratory two-factor grids, endpoint changes and omission bounds | [@tbl:sensitivity-study1], [@tbl:sensitivity-study2], [@fig:sensitivity], [@tbl:omissions] |
| `evidence/inference.json`, `evidence/jax-primary.json`, `evidence/jax-second.json`, `evidence/rx-*.json` | Paired posterior predictive and cross-engine numerical checks | [@tbl:win-probabilities] |
| `evidence/acquisition.json`, `evidence/report-market.json`, `evidence/integration.json` | Earlier optional sensing, priced-report and ontology checks | Reproducibility and `docs/claims.md` |

: Evidence map from retained files to manuscript displays and claims. {#tbl:evidence-map}

## Environment and commands

Use Python 3.14 or 3.15 from the repository root. Run `sh run.sh check` for the full test suite and `python3.15 scripts/number_equations.py --check` to verify display labels. Run `sh run.sh quick` for receipt integrity and two world replays, and `sh run.sh evidence` to evaluate both environments and the earlier controls. After regenerating evidence, check that no tracked record changed with `git diff --exit-code -- evidence data`. The independent examples and proposed field checks are documented in `docs/generative.md`. The paired contrasts and their denominators are stored in `evidence/generative.json`; join its trial and evaluator ledgers on phase and seed. Each scenario defines a controlled population, and the results cannot estimate variability across choices of simulator.

The paper build requires the pinned Template checkout described in [the manuscript build guide](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery/blob/main/docs/manuscript/README.md). From a clean revision with `TEMPLATE_ROOT` set and the renderer environment installed:

```sh
export PYTHON=python3.15
sh run.sh check
sh run.sh paper
```

The build regenerates the figures and registry, validates the combined PDF and web output, and writes `output/offline.html`, reports and the source receipt. The repository copy of the built paper and receipt lives under `paper/`.

## Evidence and proof scope

The versioned GNN reader [@gnnsoftware], ontology export [@ontologyvfive] and finite-law routines [@fepsoftware] are authenticated locally. The round-trip check binds the numerical settings and declared roles in `models/v2.gnn.md` to the experiment. A valid graph can still omit a causal dependency. The Lean module `formal/Domain.lean` states the assumptions of the mathematical results, with `formal/Paired.lean` and `formal/Integrated.lean` supplying the paired and decision-boundary statements. Its proofs cover the stated identities and implications. Simulation accuracy, implementation fidelity and correspondence with observations require separate checks.

The separate comparison of experiments [@blackwell1953] prices a degraded report for logarithmic prediction. Its units are nats, and policy rankings under other losses require their own evaluation. The companion guide gives the derivations and the separate proofs. The implementation of each control remains in this repository. A local rendering environment and the separate proof environment are required only for those additional checks.

## Replaying the paired studies

The GNN graph binds parameters and routes observations, while Python operators implement the dynamics. For potential future readings, the policy enforces timed access; a valid graph alone cannot establish that timing is correct. Run `sh run.sh full` to replay the controls and both studies. The identities in `formal/Paired.lean` have a separate Lean check. Implementation fidelity and empirical validity require additional evidence.

The paired inference record (`evidence/inference.json`) preserves arm order, phase counts, predictive probabilities and seed-level shift summaries. The shared implementation uses the Python standard library. The distribution includes separately audited JAX and RxInfer runs, together with their software versions and numerical tolerances. Run `sh run.sh inference primary --sample historical` and repeat with `second`.

## Reproducing the independent comparison

Run the two independent experiments with `sh run.sh validate --all`. Use `sh run.sh study primary --backend jax` for a batched policy replay or `sh run.sh inference second --sample validation --backend rxinfer` for a fresh factor-graph fit. The study folders contain the protocol and random draw. The two validation ledgers and development diagnostics are stored separately in `evidence/`. Mathematical obligations and their assumptions are indexed in `formal/obligations.json` and `formal/integrated-obligations.json`.

The additional Lean checks address uninformative readout, inclusive tenth and fallback error. The ontology bridge resolves the hidden state, observation and action roles. Outcome denotes the evaluator output in the executable study graph; the ontology bridge leaves that role undeclared.

## Public protocol and evidence

Access the [public repository](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery). The paper uses simulated observations. The original controls, independent validation and prospective replication have different draw records and must be analyzed separately. Results include ties and adverse comparisons. The DOI on the cover identifies this preprint. The public repository retains a dated copy of the original reservation.

The [registration commit](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery/tree/0d5d68986b1535f08346aa4aa3e68b1db8894ece) fixes both protocols. Run `sh run.sh round verify --all` to regenerate the public paired ledgers. Select `--sample registered` for posterior inference. A separate JAX replay checks actions against the reference policy. RxInfer fits the decisive and conditional rates for each setting; a conditional rate with no decisive outcomes retains its prior.

## Sensitivity analysis and source access

Use [the versioned source](https://github.com/ActiveInferenceInstitute/gnn-domain-causal-discovery/tree/v2026.12.23) to reproduce the figures. The `exploratory` directory records the additional analysis. The [formal checks](https://github.com/ActiveInferenceInstitute/gnn-research/tree/v2026.12.23.1/formal/recovery-check) separate calculations on recorded scores from conditional statements proved in Lean. The earlier experiments retain their own labels, protocols and numerical checks.

## Authorship and AI assistance

Daniel Ari Friedman is the named author. Codex and Sol assisted with code, numerical analysis, formalization, literature review, figures and writing. This is a preprint. The computational checks do not constitute independent peer review.
