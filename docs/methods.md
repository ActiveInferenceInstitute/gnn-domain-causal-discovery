# Bounded causal discovery methods

The fixture compares three fully specified causal hypotheses for binary variables in order `X,Y,Z`. A separate challenge places all three measurements downstream of an unobserved binary root `H`. Each experiment receives two passive outcomes and sets one variable in each of two further trials. One intervention costs one credit. One unit of model time is a complete trial.

## Configuration and model binding

`fixtures/small.json` uses `gnn-causal-discovery/config-v1`. Each graph lists one rational Bernoulli-one table per node in topological order. With parents `[X,Z]`, table indices 0 through 3 correspond to `00,01,10,11`. Nodes without parents take a one-entry table. The canonical configuration digest is SHA-256 of sorted, indented UTF-8 JSON with a final newline. The model digest is SHA-256 of the exact GNN file bytes. `experiment.py --check-model` checks the state dimensions, graph and event axes, conditional tables, prior, action encoding, clock, connection declarations, and named executable bindings. The CLI accepts a configuration whose canonical digest matches the fixture bound by this GNN model.

For action $a=(j,b)$ the regime law is

$$
p_g(o\mid a)=\sum_h\mathbf{1}\{o_j=b\}
   \prod_{i\ne j}p_g(x_i\mid x_{\mathrm{pa}_g(i)}),
$$

where $x$ is the complete state and the latent summation is vacuous for the three candidates. The observational law has no point mass and retains every factor. For the chain and fork the shared observational probability of `111` is `7/20`. After setting `Y=1` it is `2/5` in the chain and `7/10` in the fork. The collider gives `1/4` under that assignment. With a uniform prior the corresponding posterior is exactly `(8/27,14/27,5/27)`.

Bayes multiplies each graph probability by the regime likelihood and divides by the sum over graphs. Passive likelihoods are equal between the matched pair, so their odds are invariant to passive observations. Updating on a fixed set of realized regime–outcome pairs is invariant to record order because the likelihood factors commute. Decision paths can depend on the order in which observations arrive. The latent challenge is used by the evaluator and has no posterior weight.

## Decision and event order

1. Construct the immutable pre-action view from the observed history and remaining intervention count. The two scheduled free observations occupy trials 0 and 1.
2. At trials 2 and 3, update the belief from that view and choose a single intervention. Uniform random samples from the six assignments. Greedy minimizes expected next posterior entropy. Lookahead enumerates all positive-mass outcomes and chooses the first assignment with minimum expected terminal entropy assuming an optimal final action for each realized branch.
3. The evaluator generates the actual outcome by sampling the selected world's factors in topological order. It replaces the assigned node's factor with the assigned bit and samples all other nodes normally. Each node's uniform comes from a new Python `Random` instance seeded with the big-endian integer SHA-256 of `<seed>/world/<zero-based trial>/<node>`. Policy sampling uses the distinct `<seed>/policy/<zero-based trial>/` address. The chooser sees that sampler and has no replay seed argument. Trial addresses couple policies and worlds on the same numbered trial.
4. Append the assigned action, observed coordinates in `X,Y,Z` order, and this trial's cost to the public history. Debit one intervention credit for each hard assignment in the baseline. Store uniforms and complete state separately in the evaluator trace. No prospective or incompatible-world outcomes enter the public view.
5. At the end of trial 3, update the terminal posterior with the final observed event, mark `budget_exhausted`, and stop. The public outcome includes the terminal posterior and maximum-posterior graph. The evaluator scores that forecast.

At equal remaining depth, action candidates are ordered `X=0,X=1,Y=0,Y=1,Z=0,Z=1`. Any action whose expected entropy is within `1e-12` nats of the computed minimum qualifies for the deterministic tie rule. The terminal graph tie rule uses fixture order. Models accept complete binary triples only. Missing coordinates, incompatible observed assignments, and extra fields in typed views are input errors. The likelihood has no missing-data model. The replay file discloses its reproducibility seed as outer metadata. It is an audit artifact and the policy entry point accepts only the public view, candidate mechanisms, prior, and isolated sampler.

## Traces and scores

The CLI writes the public trace at the documented argument location and stores its counterpart at the same stem with `.evaluator.json`. Each write replaces its own destination atomically. The files share the configuration and model digests and the execution revision. The evaluator stores SHA-256 of the canonical public JSON excluding `execution`, allowing a reader to reject artifacts from inconsistent runs. The replay records zero-based trial indices, frame costs, current histories, assigned values, and terminal total. Byte comparison excludes the `execution` object.

The directed-edge error is the size of the symmetric difference of the estimated and true edge sets. An edge reversal contributes two. The predictive score is the average of six cross-entropies, one per hard assignment, between the evaluator truth's fresh outcome law and the terminal posterior predictive law. Scores use natural logarithms and are in nats per assay. The challenge returns null for structural error and exact match because the graph families have different vertex sets. Independent tests rebuild the outcome laws and terminal scores from the fixture and serialized public posterior.

## Interpretation

The exact entropy comparison averages over the fixture prior. The paired pilot separately evaluates every candidate and the challenge for seeds 0–9 and retains all 40 blocks. It is a development measurement with fixed candidate parameters. Equal costs, full observation, mechanism stability, and perfect assignments allow direct enumeration. A larger study would need a held-out seed set, evaluation by graph class, calibrated uncertainty over seed clusters, and a stated criterion for when to abstain or stop early.

## Independent GNN reader check

For the source check, set `GNN` to the standalone Generalized Notation Notation checkout at `574a43ed25670d52e1e6c0a8418ab25cb2f47041`. Run `python3 -I bind.py "$GNN"` for the original v1 control and `python3 -I scripts/verify_model.py "$GNN"` for the new domain declaration. Each command authenticates the parser files against the repository pin before loading them. The domain record in `models/domain-reader.json` captures source digest, declared axes, parameter names and connection count. Parsing establishes the declared graph structure. Tests and independent calculations separately exercise the executable semantics.

## Reference emissions and imperfect assignment

The reference graph is static across two binary observations. Its emissions for a positive observation under chain and fork are 0.5 and 0.8. The [assignment experiment](../scripts/model_study.py) keeps the graph fixed and derives the corresponding emissions from the full domain tables. At probability c the command forces Y to one. Otherwise the ordinary passive law applies. Both laws are marginalized over unreported nodes. For X alone the emissions become 0.5 and 0.5 + 3c/8. Hence the archived values coincide with this particular channel when c equals 0.8. The equivalence concerns only the marginal X observations.

For joint observations of X and Y we retain four cells, including zero-probability outcomes. The error calculation compares likelihood products on each of the sixteen ordered pairs. Equal graph weights make half the sum of overlaps the optimal zero-one risk. The assignment success indicator is never observed. This auxiliary experiment leaves the full planning policy and its action validation unchanged.

## Optional sensing and the domain experiment

The observations are two values of X under an intervention on Y. The binary control compares a chain and a fork. It omits the collider and cannot identify unobserved compliance. The reference emission channel is offered once on either side of its state transition. Each observation has an illustrative base fee of 0.05 nats. A skipped read leaves the belief unchanged at that instant.

[The model](../models/acquisition.gnn.md) extends the [frozen control](../models/reference.gnn.md). Its reader receipt records the graph variables and edges. [The executable solver](../scripts/acquisition.py) evaluates all 6 deterministic policies, including schedules that ignore the first outcome. It checks the optimum against a separate recursion. The input prior and observation parameters come from the source-bound reference record. Each loss combines terminal log loss and read fees in nats. A positive saving measures the value of waiting for information before committing to a second purchase.

| Multiplier | Early fee | Late fee | Fixed loss | Conditional loss | Saving |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.0000 | 0.0000 | 0.596645 | 0.596645 | 0.000000 |
| 0.5 | 0.0250 | 0.0250 | 0.646645 | 0.646645 | 0.000000 |
| 1 | 0.0500 | 0.0500 | 0.692475 | 0.692475 | 0.000000 |
| 2 | 0.1000 | 0.1000 | 0.693147 | 0.693147 | 0.000000 |
| 4 | 0.2000 | 0.2000 | 0.693147 | 0.693147 | 0.000000 |
| 8 | 0.4000 | 0.4000 | 0.693147 | 0.693147 | 0.000000 |

At the base fees the best fixed schedule scored 0.692475 nats and the conditional rule scored 0.692475 nats. No grid point gave a measurable reduction from conditioning the last purchase on the first outcome. The [branch probabilities and latent-path scores](../evidence/acquisition.json) are reproducible with `python3 scripts/acquisition.py`. Check the regression against the v1 likelihoods in [the reduction test](../tests/test_acquisition.py). The model comparison uses exact enumeration, so the fee grid has no sampling error. Its conclusions depend on the stated channels and prices.
