# Evidence and claim provenance

| Claim | Source or executable measurement | Scope |
|---|---|---|
| Intervention types differ and their evidential value depends on assumptions. | Eberhardt and Scheines (2007), abstract and sections on hard and soft interventions, [article](https://doi.org/10.1086/525638). The abstract explicitly links intervention choice to the experimental setup and assumptions. | Our mixture uses passive and hard intervention factors. |
| General interventions can support refined equivalence classes. | Yang et al. (2018), abstract and §2, [proceedings](https://proceedings.mlr.press/v80/yang18a.html). Section 2 explains how a general intervention changes factors for its targets. | The manuscript ranks discrimination in two specified mechanisms and does not estimate an equivalence class. |
| Adding an audit reduces two-trial classification risk and removes posterior misspecification from the shared versus independent compliance model. | scripts/extension.py::joint, risk, excess_log_loss and schedule_risks → evidence/extension.json, rows and best. src/gnn_causal_discovery/scm.py::law supplies passive and hard assignment laws. | Exact rational risk in an equally weighted pair. Posterior log loss uses floating-point logarithms. |
| A downstream readout does not reduce error conditional on Y. | fixtures/small.json gives both mechanisms the same Z factor. The cancellation proof and scripts/extension.py yield identical risk with either readout. | Conditional equality in the specified chain and fork. |
| Earlier exact entropy, prior sweep and known-compliance results. | evidence/pilot.json, evidence/robustness.json, evidence/model-study.json and evidence/acquisition.json. | Separate fixture experiments. |

Graph-dependent compliance, uncertainty in the conditional tables, asymmetric audit errors and settings with unknown targets remain unverified.

## Imperfect audit

- At 5% error per audit bit the calibrated rule achieves 35.1714% classification error versus 35.3516% with no audit. If those noisy readings are treated as perfect, error rises to 35.6804% with fair guesses on ties and unsupported histories. Exact risks and support failures are in [domain-check.json](../evidence/domain-check.json), produced by [domain_check.py](../scripts/domain_check.py).
- The [Lean proof](../formal/Domain.lean) checks cancellation of chance-level audit factors in the graph posterior. The [tests](../tests/test_domain_check.py) independently check the uniform two-bit audit law, risk order and support-failure fraction. The stress test holds the mechanisms and compliance mixture fixed and uses symmetric, independent audit errors.

## Binding the formal and numerical controls

Read [the exact domain statements](../formal/Domain.lean) alongside [the domain experiment](../evidence/domain-check.json), its [implementation](../scripts/domain_check.py) and [tests](../tests/test_domain_check.py). The proof obligation and the reproducible numerical comparison have different scopes.

The [price and classification comparison](../evidence/report-market.json) comes from [the finite experiment](../scripts/report_market.py), with [negative controls](../tests/test_report_market.py). [ReportMarket.lean](../formal/ReportMarket.lean) treats supported decoders under a finite prior. [PaidRead.lean](../formal/PaidRead.lean) handles the single reading and the inclusion of fixed plans. [Blackwell (1953)](https://doi.org/10.1214/aoms/1177729032) supplies the comparison-of-experiments context. The publication metadata and DOI were cross-checked against the local benchmark bibliography and the FEP Formal bibliography. The particular swap kernel, price rule and measurements are local derivations.

## Generative study

When should a bounded investigator observe, intervene, audit assignment, or stop?

The [study protocol](generative.md) specifies the estimand and an independent small example. The [matched results](../evidence/generative.json) bind the settings, implementation, two ledgers and split-level summaries. The contrast is adaptive minus greedy. The three candidate graphs and compact mechanism family omit broader structural misspecification.
