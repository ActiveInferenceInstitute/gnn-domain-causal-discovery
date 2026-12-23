# Evidence and claim provenance

| Claim | Source or executable measurement | Scope |
|---|---|---|
| Intervention types differ and their evidential value depends on assumptions. | Eberhardt and Scheines (2007), abstract and sections on hard and soft interventions, [article](https://doi.org/10.1086/525638). The abstract explicitly links intervention choice to the experimental setup and assumptions. | Our mixture uses passive and hard intervention factors. |
| General interventions can support refined equivalence classes. | Yang et al. (2018), abstract and §2, [proceedings](https://proceedings.mlr.press/v80/yang18a.html). Section 2 explains how a general intervention changes factors for its targets. | The manuscript ranks discrimination in two specified mechanisms and does not estimate an equivalence class. |
| Partial compliance can be analyzed by bounds rather than a single point estimate. | Balke and Pearl (1997), [article](https://doi.org/10.1080/01621459.1997.10474074). | Our simulation uses a point Wald ratio under a homogeneous effect and binary latent liability; bounds are a discussed alternative. |
| Weak instruments destabilize instrumental-variable estimators and require robust reporting. | Staiger and Stock (1994), [report](https://www.nber.org/papers/t0151); Andrews, Stock and Sun (2019), [review](https://doi.org/10.1146/annurev-economics-080218-025643). | We compare squared error of a guarded ratio with as-treated association in finite paired simulators. |
| Instrument validity has testable implications. | Kitagawa (2015), [article](https://doi.org/10.3982/ECTA11974). | Exclusion holds by construction here; the cited test motivates the proposed negative-control and principal-strata validation. |
| Bayesian experimental design is a decision-theoretic comparison of utilities. | Chaloner and Verdinelli (1995), [review](https://doi.org/10.1214/ss/1177009939); Lindley (1956), [article](https://doi.org/10.1214/aoms/1177728069); Blackwell (1953), [article](https://doi.org/10.1214/aoms/1177729032). | Our campaign loss adds graph mistake cost and credit fees; Blackwell pricing is a separate logarithmic-loss control. |
| Adding an audit reduces two-trial classification risk and removes posterior misspecification from the shared versus independent compliance model. | `scripts/extension.py::joint`, `risk`, `excess_log_loss` and `schedule_risks` -> `evidence/extension.json`, rows and best. `src/gnn_causal_discovery/scm.py::law` supplies passive and hard assignment laws. | Exact rational risk in an equally weighted pair. Posterior log loss uses floating-point logarithms. |
| A downstream readout does not reduce error conditional on Y. | `fixtures/small.json` gives both mechanisms the same Z factor. The cancellation proof and `scripts/extension.py` yield identical risk with either readout. | Conditional equality in the specified chain and fork. |
| Earlier exact entropy, prior sweep and known-compliance results. | `evidence/pilot.json`, `evidence/robustness.json`, `evidence/model-study.json` and `evidence/acquisition.json`. | Separate fixture experiments. |

Graph-dependent compliance, uncertainty in the conditional tables, asymmetric audit errors and settings with unknown targets remain unverified.

## Imperfect audit

- At 5% error per audit bit the calibrated rule achieves 35.1714% classification error versus 35.3516% with no audit. If those noisy readings are treated as perfect, error rises to 35.6804% with fair guesses on ties and unsupported histories. Exact risks and support failures are in [domain-check.json](../evidence/domain-check.json), produced by [domain_check.py](../scripts/domain_check.py).
- The [Lean proof](../formal/Domain.lean) checks cancellation of chance-level audit factors in the graph posterior. The [tests](../tests/test_domain_check.py) independently check the uniform two-bit audit law, risk order and support-failure fraction. The stress test holds the mechanisms and compliance mixture fixed and uses symmetric, independent audit errors.

## Paired studies and prospective replication

- Study I and Study II original paired estimates are in `evidence/primary.json` and `evidence/second.json`, with 64 development worlds and 128 worlds in each of mechanism and stress settings. The manuscript tables [@tbl:study1-original] and [@tbl:study2-original] reproduce the retained summaries and orientations; exploratory grid cells are in `exploratory/primary.json` and `exploratory/second.json` and are descriptive only.
- Independent validation on 512 fresh paired worlds per setting is stored in `evidence/validation-primary.json`, `evidence/validation-second.json` and `evidence/validation-summary.json`; the Study I channel-misspecification and Study II threshold replay records are `evidence/diagnostics-primary.json` and `evidence/diagnostics-second.json`. The corrected Study II replay and historical rounding discrepancy are retained in `studies/second/validation.md`.
- The prospective replication on 512 fresh public labels per study and setting is stored in `evidence/public-primary.json`, `evidence/public-second.json` and `evidence/public-summary.json`. The primary stress contrast favors the assignment instrument in Study II and is negative but imprecise for audit conditioning in Study I. Restoration changes one parameter at the stressed values of the others; none of these paired synthetic findings establishes field validity.
- Posterior predictive probabilities and cross-engine summaries are in `evidence/inference.json`, `evidence/jax-primary.json`, `evidence/jax-second.json` and the RxInfer records. These check computations under the shared model; they do not establish the model assumptions.

## Formal decision boundaries and paired identities

- [Domain.lean](../formal/Domain.lean) contains finite-probability statements for public history equality under equal kernels, separating interventions under positive compliance and chance-level audit cancellation. `formal/obligations.json` records the obligations and model digests.
- [Integrated.lean](../formal/Integrated.lean) with `formal/integrated-obligations.json` records the Brier regret identity, same-side classification behavior and the first-stage cutoff and zero-fallback comparison. These statements are conditional algebraic or set-theoretic facts, not empirical validations.
- [Paired.lean](../formal/Paired.lean) records the fair-audit compliance identity and the randomized-encouragement ratio identity. `formal/README.md` describes the scope of each Lean check and the separate replay environments.

## Adaptive campaign and earlier controls

- The adaptive campaign in `scripts/generative.py` follows the specification in `evidence/generative.json`; exact assumed-law risks, point estimates and paired differences are computed by the setup and read by `scripts/illustrate.py` at figure generation time. Public traces and evaluator records are in `evidence/trials.jsonl` and `evidence/evaluator.jsonl`.
- The pilot fixture, exact entropy and conditional-versus-interventional panels are in `evidence/pilot.json`. The prior-sensitivity panel is in `evidence/robustness.json`; the extension schedule panel and impossible-audit table are in `evidence/extension.json` and `evidence/domain-check.json`.
- The separate priced-report and optional-sensing controls are in `evidence/report-market.json` and `evidence/acquisition.json`, with [ReportMarket.lean](../formal/ReportMarket.lean), [PaidRead.lean](../formal/PaidRead.lean), their implementation scripts and independent tests. They belong to the earlier controls and are not pooled with the paired studies.
- The manuscript's formal blocks and numbered displays are auto-numbered by the rendering template; the offline audit in `scripts/offline.py` checks that every block and display resolves consistently in the PDF and portable HTML.

## Generative study

When should a bounded investigator observe, intervene, audit assignment, or stop?

The [study protocol](generative.md) specifies the estimand and an independent small example. The [matched results](../evidence/generative.json) bind the settings, implementation, two ledgers and split-level summaries. The contrast is adaptive minus greedy in graph decision loss plus query cost per campaign. The three candidate graphs and compact mechanism family omit broader structural misspecification. The paired synthetic studies and the adaptive campaign have different units, generators and evidence stages and are reported separately.
