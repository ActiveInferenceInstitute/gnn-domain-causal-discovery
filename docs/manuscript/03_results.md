# Results

The prospective replication supplies the primary contrast for each study on 512 fresh paired labels per setting. In Study I the primary stress gain of audit conditioning over marginal readout was -0.01758 (paired SE 0.01691) in graph misclassification loss per campaign (wins 33, ties 437, losses 42), while the mechanism gain was 0.07617 (SE 0.01727) and the single-factor restoration of audit accuracy raised the gain to 0.08984 (SE 0.01934). In Study II the primary stress gain of the assignment instrument over as-treated association was 0.2514 (SE 0.00306) in squared effect error per sample (wins 505, ties 0, losses 7), while the mechanism gain was -0.007354 (SE 0.0004825) and removing outcome confounding at a weak first stage lowered the gain to -0.05004 (SE 0.003389). Positive values favor the proposed policy in both studies, and the two units are not comparable. The sections below report the full evidence chain behind these primary contrasts, including development samples, independent validation, earlier controls and exploratory analyses.

## Earlier controls and exact identification

The first fixture supplies an exact identification check. In the chain, passive observation and conditioning on $Y=1$ give $P(X=1)=7/8$, whereas setting $Y=1$ gives $P(X=1)=1/2$. In the fork, passive observation also gives $7/8$ and setting $Y=1$ retains $7/8$; the separating intervention gap is $3/8$ ([@fig:panel1], consistent with [@prop:causal-separating-witness] and the worked instance in [@ex:chain-fork-witness]). Under the fixture prior, expected terminal entropy is 0.86916 nats for random acquisition and 0.81113 nats for both greedy and two-step lookahead, with zero difference in first action across all 64 passive histories ([@fig:panel2]). Across the 30 in-family pilot episodes (seeds 0 to 9 crossed with the three candidate graphs), mean held-out interventional loss was 1.19700 nats for random, 1.18971 nats for greedy and 1.18971 nats for lookahead; the paired greedy-minus-random difference was -0.00729 nats. Greedy and lookahead matched the true graph in 19 of 30 in-family episodes versus 13 of 30 for random, and reduced mean directed edge errors from 1.4 edges to 1.0667 edges ([@fig:panel3], [@fig:panel4]). The evaluator-only confounded challenge, excluded from the prior, produced higher held-out cross-entropy (1.32124 nats for greedy and lookahead, 1.31786 for random), illustrating the cost of a mechanism outside the candidate family.

A prior-sensitivity follow-up reweighted the same three mechanisms. Greedy and lookahead chose different first actions in 2 of 5 settings: under the Chain 80 percent prior, 48.32% of passive-history mass changed action (12 of 64 histories), and under the Chain and collider prior 20.45% changed (8 of 64); the remaining three settings showed no change ([@fig:panel5]). The largest expected lookahead gain was 0.000567 nats. These settings reweight fixed mechanisms rather than add independent evidence.

![Changing only the prior weights breaks greedy and lookahead first-action agreement in 2 of 5 settings: 48.32% of passive-history mass (12 of 64 histories) under the Chain 80 percent prior and 20.45% of passive-history mass (8 of 64 histories) under the Chain and collider prior; the largest expected lookahead gain is 0.000567 nats.](figures/panel-5.png){#fig:panel5 width=94% fig-alt="Horizontal lollipop chart of percent of passive-history mass where greedy and lookahead first actions differ across five priors, with prior weights and differing-history counts beside each row: Uniform (1/3 each) 0.00% (0/64); Chain-heavy (70/20/10) 0.00% (0/64); Fork-heavy (20/70/10) 0.00% (0/64); Chain 80 percent (80/5/15) 48.32% (12/64); Chain and collider (45/5/50) 20.45% (8/64); 64 passive histories per setting."}

In the fixed-schedule comparison with hidden compliance shared within each pair, exact two-trial Bayes error was 38.428% with the X-only readout, 35.352% with XY or XYZ, and 34.912% with XY plus a recorded success bit or XYZ plus a success bit ([@fig:panel6]). Adding Z did not change the exact risk; the assigned-node readout and the recorded success bit both reduced error. A separate two-assay model with known compliance equal to one half gave 38.87% with X alone and 34.77% with both X and Y; unlike the fixed-schedule experiment, it treats compliance as known rather than as a hidden shared rate.

![Exact two-trial Bayes error with an unknown intervention success probability shared within each pair is 38.428% with X alone, 35.352% with XY or XYZ, and 34.912% with a recorded success bit (+a); adding Z does not change the exact risk.](figures/panel-6.png){#fig:panel6 width=94% fig-alt="Horizontal bar chart of exact two-trial Bayes error in percent: X 38.428 (787/2048), XY 35.352 (181/512), XYZ 35.352 (181/512), XY+a 34.912 (715/2048), XYZ+a 34.912 (715/2048); exact equally weighted chain-fork pair; lower is better."}

A further control measured the cost of treating a noisy compliance audit as perfect ([@tbl:audit-noise]). At a 5% audit flip probability, the calibrated rule achieved 35.1714% error compared with 35.3516% with no audit, while treating those readings as perfect raised error to 35.6804%. At a fair flip probability of one half, the calibrated risk equals the unaudited risk and the graph posterior is unchanged, as stated in [@prop:fair-audit-odds]. The probability of histories impossible under the perfect-audit model increased from 0 at zero error to 23.05% at chance.

| Audit flip probability | Calibrated error (%) | Perfect-audit model error (%) | Impossible histories under perfect model (%) |
|---:|---:|---:|---:|
| 0 | 34.91 | 34.91 | 0.00 |
| 1/20 | 35.17 | 35.68 | 2.48 |
| 1/10 | 35.35 | 36.45 | 4.92 |
| 1/4 | 35.35 | 38.74 | 12.01 |
| 1/2 | 35.35 | 42.53 | 23.05 |

: Imperfect-audit control: exact Bayes error under the calibrated model, error when noisy audit bits are treated as perfect, and the probability of histories impossible under the perfect-audit model. {#tbl:audit-noise}

## Adaptive campaign design and held-out performance

Under the fitted campaign law, the greedy one-step policy begins by attempting to set X and has expected one-query-and-stop risk 0.56320. Exact adaptive design begins by attempting to set Y and attains full-campaign risk 0.55092; masking audits from adaptive planning raises the risk to 0.55183, so audit access improves the assumed-law optimum by 0.00091. When greedy replans after each observed result, its full-campaign risk is 0.55176 ([@tbl:campaign-risks]). These are exact policy values under the fitted prior and kernel, not realized campaign averages.

| Policy | Planning rule | Assumed-law risk |
|---|---|---:|
| Adaptive | Exact value recursion over all reachable results | 0.55092 |
| Adaptive masked | Exact value recursion with audited actions removed | 0.55183 |
| Greedy | One-step lookahead with replanning | 0.55176 |
| Greedy (one-query stop) | Single query then stop | 0.56320 |

: Exact assumed-law campaign risk for the adaptive, audit-masked and greedy policies, together with the one-query-and-stop value of the greedy first action. {#tbl:campaign-risks}

Across 128 held-out campaigns under the shifted generator, mean graph decision loss plus query cost was 0.56969 (SE 0.04410) for greedy, 0.58963 (SE 0.04382) for masked adaptive, 0.61511 (SE 0.04344) for adaptive, and 0.63219 (SE 0.04313) for random ([@tbl:campaign-heldout], [@fig:panel7]). The paired adaptive-minus-greedy difference was 0.04542 (paired SE 0.05959) across 128 worlds, with adaptive lower in 49 worlds, higher in 32 and tied in 47; the development estimate was 0.02947 (SE 0.07374) across 64 worlds, with lower loss in 24, higher in 12 and ties in 28. These differences are imprecise and do not establish a realized advantage for adaptive design. Greedy used all five credits and audited in all 128 held-out campaigns, whereas adaptive averaged 4.52 credits and audited in 87 campaigns. Mean graph log loss was 1.06172 for greedy and 1.08665 for adaptive ([@tbl:campaign-heldout]). Because the held-out generator changes audit error, compliance and mechanism prior together, the realized contrast cannot be attributed to a single shift.

| Policy | Mean held-out loss (SE) | Mean graph log loss (SE) | Mean credits spent | Audits used |
|---|---:|---:|---:|---:|
| Greedy | 0.56969 (0.04410) | 1.06172 (0.02688) | 5.00 | 128 |
| Adaptive | 0.61511 (0.04344) | 1.08665 (0.02881) | 4.52 | 87 |
| Adaptive masked | 0.58963 (0.04382) | 1.08188 (0.02872) | 3.84 | 0 |
| Random | 0.63219 (0.04313) | 1.09479 (0.02581) | 5.00 | 83 |

: Held-out adaptive-campaign performance over 128 campaigns: graph decision loss plus query cost per campaign (lower better), graph log loss, credit use and audit counts. {#tbl:campaign-heldout}

![Across 128 held-out campaigns, mean graph decision loss plus query cost per campaign is 0.56969 for greedy, 0.58963 for adaptive masked, 0.61511 for adaptive and 0.63219 for random; the paired adaptive-minus-greedy difference is 0.04542 (SE 0.05959).](figures/panel-7.png){#fig:panel7 width=94% fig-alt="Point and error-bar chart of mean graph decision loss plus query cost per campaign across 128 held-out campaigns: Greedy 0.56969, Adaptive masked 0.58963, Adaptive 0.61511, Random 0.63219; whiskers span 1.96 standard errors; paired adaptive-minus-greedy difference 0.04542 (SE 0.05959); lower is better."}

## Original paired studies

The original paired samples used 64 development worlds and 128 worlds in each of the mechanism and stress settings. For Study I, the comparator is marginal readout and the proposed rule is audit-conditioned; the score is graph misclassification loss per campaign, lower scores are preferred, the difference subtracts the comparator from the proposal, and the last column counts identical scores ([@tbl:study1-original]). The proposed rule improved the development and mechanism scores but under stress gave a small positive difference (worse mean loss) with a confidence interval spanning zero. The stress contrast was favorable in 14 worlds, adverse in 15 and tied in 99; stored decision records differed in all 128 worlds of each evaluation setting. Brier recovery stress means were 0.23 for marginal readout and 0.2436 for audit conditioning.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 0.2188 | 0.1094 | -0.1094 | 0.04519 | 55 |
| Mechanism | 128 | 0.2422 | 0.1562 | -0.08594 | 0.04003 | 101 |
| Stress | 128 | 0.3281 | 0.3359 | 0.007812 | 0.04223 | 99 |

: Study I original paired estimates: graph misclassification loss per campaign, lower preferred; difference is proposed (audit-conditioned) minus comparator (marginal readout). {#tbl:study1-original}

For Study II, the comparator is as-treated association and the proposed rule is the assignment instrument; the score is squared effect error per sample, the difference subtracts the comparator from the proposal, and ties are zero in every setting ([@tbl:study2-original]). The assignment instrument reduced squared error under development and stress but increased it in the mechanism setting, where outcome confounding was removed and the as-treated estimator was already nearly unbiased and more precise. The proposed rule improved the score in 127 stress worlds and worsened it in 1; stored decision records differed in all 128 worlds of each evaluation setting. Absolute error stress means were 0.555 for as-treated association and 0.1809 for the assignment instrument.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 0.1746 | 0.007958 | -0.1666 | 0.003653 | 0 |
| Mechanism | 128 | 0.0009635 | 0.0079 | 0.006936 | 0.0008869 | 0 |
| Stress | 128 | 0.3088 | 0.04623 | -0.2626 | 0.005354 | 0 |

: Study II original paired estimates: squared effect error per sample, lower preferred; difference is proposed (assignment instrument) minus comparator (as treated). {#tbl:study2-original}

A posterior predictive check based on independent symmetric beta priors with shape one half summarizes the probability that the proposal beats its comparator in a fresh simulation from the same generator ([@tbl:win-probabilities]). In Study I the predictive win probability under mechanism was 0.1485 (predictive loss probability 0.0647) and under stress was 0.1105 (loss probability 0.1182); the paired stress-minus-mechanism shift in mean gain was -0.09375 (posterior SD 0.04852 under uniform simplex weights on the observed labels). In Study II the corresponding win probabilities were 0.166 under mechanism (loss probability 0.830) and 0.9845 under stress (loss probability 0.0116); the shift in mean gain was 0.2695 (posterior SD 0.005391). The advantage of the encouragement estimator reverses as common causes strengthen and the first stage weakens; the joint change in the two settings cannot identify which mechanism drives the reversal. The graph audit loses much of its advantage as the observation law shifts. JAX computed paired moments and predictive probabilities [@jaxteam], and RxInfer independently fitted both probability factors [@bagaev2023] using the same outcome records; agreement checks computations while the simulation assumptions require separate validation.

| Study | Mechanism win probability | Stress win probability | Shift in mean gain | Posterior SD of shift |
|:---|---:|---:|---:|---:|
| Graph loss | 0.1485 | 0.1105 | -0.09375 | 0.04852 |
| Effect loss | 0.166 | 0.9845 | 0.2695 | 0.005391 |

: Posterior predictive probability of a win in a fresh simulation under symmetric beta priors of shape one half, together with the paired stress-minus-mechanism shift in mean gain and its posterior standard deviation under uniform simplex weights on the observed labels. {#tbl:win-probabilities}

## Independent validation

Independent validation used 512 fresh paired worlds per study in the mechanism and stress settings, generated and scored by separate implementations ([@tbl:validation]). Study I showed a positive mechanism gain of 0.08789 (SE 0.01671) and a negative stress gain of -0.04102 (SE 0.01706), extending the sign pattern of the original paired estimates to fresh labels with a larger and more precisely estimated negative stress contrast. Study II showed a small negative mechanism gain of -0.007313 (SE 0.0005492) and a large positive stress gain of 0.2471 (SE 0.003596). Stress changed the Study I mean gain by -0.1289 (paired SE 0.02276) relative to mechanism, and changed the Study II mean gain by 0.2544 (paired SE 0.003638). In both studies the complete policy outputs differed in all 512 mechanism worlds and all 512 stress worlds. In Study I the score changed in 77 of 512 worlds under each setting, while Study II had one tie in the mechanism setting and none under stress.

| Study and setting | Mean comparator | Mean proposed | Gain | Paired SE | Wins | Ties | Losses |
|:---|---:|---:|---:|---:|---:|---:|---:|
| I: mechanism | 0.2637 | 0.1758 | 0.08789 | 0.01671 | 61 | 435 | 16 |
| I: stress | 0.3984 | 0.4395 | -0.04102 | 0.01706 | 28 | 435 | 49 |
| II: mechanism | 0.001234 | 0.008547 | -0.007313 | 0.0005492 | 112 | 1 | 399 |
| II: stress | 0.2987 | 0.05162 | 0.2471 | 0.003596 | 500 | 0 | 12 |

: Independent validation on 512 fresh paired worlds per study and setting. Gain is oriented so positive favors the proposed policy; units are graph misclassification loss per campaign (Study I) and squared effect error per sample (Study II). {#tbl:validation}

Study I diagnostics crossed compliance 0.22 and 0.40 with audit accuracy 0.58 and 0.94 ([@tbl:study1-diagnostics]). At the lowest pair the fixed planning model gave expected Brier loss 0.291 compared with 0.225 if the investigator knows both channel parameters; at the highest pair the corresponding risks were 0.130 and 0.126. The larger gap in the first comparison measures a cost of misspecification conditional on the two-graph family. Recovery, defined as Brier loss for the posterior probability of a fork, had a proposed-minus-comparator contrast of -0.06223 (SE 0.008219) under mechanism and 0.01854 (SE 0.008632) under stress. Changing the symmetric beta shape from one half to one changed the predicted stress win probability from 0.0552 to 0.05571.

| Compliance | Audit accuracy | Fixed-model Brier loss | Oracle Brier loss |
|---:|---:|---:|---:|
| 0.22 | 0.58 | 0.291 | 0.225 |
| 0.22 | 0.94 | 0.1873 | 0.1769 |
| 0.40 | 0.58 | 0.2169 | 0.1819 |
| 0.40 | 0.94 | 0.130 | 0.126 |

: Study I validation diagnostics: expected Brier loss under the fixed planning model and under oracle knowledge of the observation channel. {#tbl:study1-diagnostics}

The Study II threshold operates on counts. With 450 assignments per group a difference of exactly 45 receipts qualifies at the 0.10 cutoff; subtracting rounded proportions rejected that boundary on historical stress seeds 60005, 60019 and 60096, and rational comparison restored those cases. Twelve checks span differences of 44, 45 and 46 at four initial receipt counts ([@prop:first-stage-boundary]). The corrected stress replay returns zero in 34 of 128 samples, down from 37; mean squared error rises from 0.04623 to 0.04786, and conditional on acceptance it is 0.05070. Since every simulated effect has magnitude 0.20, the constant zero predictor attains 0.04000 across the entire sample. Frequent fallback can therefore conceal weak identification, and the conditional error describes a selected subset rather than establishing a benefit from accepting marginal samples. Cutoff sensitivity at first stage 0.12 and outcome confounding 0.72 gave 2 fallbacks and MSE 0.07482 at cutoff 0.05, 19 fallbacks and MSE 0.03679 at cutoff 0.10, and 60 fallbacks and MSE 0.03956 at cutoff 0.15; at first stage 0.36 and outcome confounding 0.72 there were zero fallbacks and MSE 0.006611 at every cutoff. On the fresh stress validation sample, squared error averaged 0.29868 for association and 0.05162 for encouragement, with the zero rule again at 0.04. The recovery endpoint was absolute error in the homogeneous effect; its proposed-minus-comparator contrast was 0.04552 (SE 0.002507) under mechanism and -0.3602 (SE 0.005822) under stress. Changing the symmetric beta shape from one half to one changed the predicted stress win probability from 0.9747 to 0.9728.

## Prospective replication

The prospective replication used 512 fresh public labels per study with common labels across the mechanism, stress and single-factor restoration settings ([@tbl:replication]). The primary stress contrast was negative for Study I (-0.01758, SE 0.01691) and strongly positive for Study II (0.2514, SE 0.00306). For Study I, stress minus mechanism was -0.09375 (paired SE 0.0219) and restoration minus stress was 0.1074 (SE 0.02557); restoring audit accuracy from 0.58 to 0.94 moved the gain from slightly negative to positive. The recovery endpoint was Brier loss for the posterior probability of a fork, with a stress proposed-minus-baseline contrast of 0.01441 (SE 0.008496). For Study II, stress minus mechanism was 0.2588 (SE 0.003126) and restoration minus stress was -0.3015 (SE 0.004412); removing outcome confounding reversed the ranking while encouragement stayed weak. The recovery endpoint was absolute error in the homogeneous effect, with a stress proposed-minus-baseline contrast of -0.3646 (SE 0.005407). In every phase of both studies the complete policy outputs differed in all 512 worlds, where ties are counted as unchanged only if the full reference outputs match.

| Study and setting | Gain (SE) | Wins | Ties | Losses | Changed ties |
|:---|---:|---:|---:|---:|---:|
| I: mechanism | 0.07617 (0.01727) | 60 | 431 | 21 | 431 |
| I: stress | -0.01758 (0.01691) | 33 | 437 | 42 | 437 |
| I: restored | 0.08984 (0.01934) | 74 | 410 | 28 | 410 |
| II: mechanism | -0.007354 (0.0004825) | 90 | 0 | 422 | 0 |
| II: stress | 0.2514 (0.00306) | 505 | 0 | 7 | 0 |
| II: restored | -0.05004 (0.003389) | 34 | 0 | 478 | 0 |

: Prospective replication on 512 fresh paired labels per study and setting. Positive gain favors the proposed policy; parentheses give paired Monte Carlo standard errors; changed ties count ties on which the full reference outputs differ. {#tbl:replication}

## Exploratory sensitivity

The following diagnostics were chosen after examining the registered outcomes. All calculations reuse the public labels, so they describe behavior inside the simulators and supply no independent replication. The paired interaction in [@eq:two-factor-interaction] measures how the endpoint change under one parameter shift depends on a second parameter.

### Graph error avoided

Does calibrating assumed compliance change the value of a better audit? The proposal `audit_conditioned` competes with `marginal_readout`; gain is measured in graph misclassification loss per campaign, and the two gain columns vary `model_compliance` ([@tbl:sensitivity-study1], [@fig:sensitivity]). The original endpoint change was 0.10742 (SE 0.025572) and the alternative endpoint change was 0.11719 (SE 0.030095); their paired interaction was 0.0097656 (SE 0.027989) in the same units. At the original setting of the second parameter, moving between endpoints changed released observations for 512 labels, the pair of policy outputs for 512 and the pair of scores for 291; the gain changed for 162 labels and the winning policy switched strictly for 5. A policy output can include a probability even when the terminal action stays the same. Better audit accuracy first lowers and then raises the advantage of conditioning on compliance: both settings cross from negative to positive between 0.67 and 0.76. A changed posterior can preserve the final graph choice, so the posterior record alone overstates decision sensitivity.

| Audit accuracy | Original model compliance 0.62, gain (SE) | Alternate model compliance 0.22, gain (SE) |
|---:|---:|---:|
| 0.58 | -0.017578 (0.016913) | -0.025391 (0.021829) |
| 0.67 | -0.033203 (0.018385) | -0.025391 (0.023838) |
| 0.76 | 0.021484 (0.017351) | 0.042969 (0.021863) |
| 0.85 | 0.037109 (0.019383) | 0.060547 (0.022216) |
| 0.94 | 0.089844 (0.019341) | 0.091797 (0.022689) |

: Exploratory two-factor grid for Study I: paired gain in graph misclassification loss per campaign across audit accuracy and assumed compliance, with 512 shared labels per cell. {#tbl:sensitivity-study1}

### Squared effect error avoided

Does a stronger encouragement contrast change sensitivity to outcome confounding? The proposal `assignment_instrument` competes with `as_treated`; gain is measured in squared effect error per sample, and the two gain columns vary `first_stage` ([@tbl:sensitivity-study2], [@fig:sensitivity]). The original endpoint change was -0.30149 (SE 0.0044117) and the alternative endpoint change was -0.29349 (SE 0.0025549); their paired interaction was 0.007996 (SE 0.0038957) in the same units. At the original setting of the second parameter, moving between endpoints changed released observations for 512 labels, the pair of policy outputs for 512 and the pair of scores for 512; the gain changed for 512 labels and the winning policy switched strictly for 475. Reducing outcome confounding moves the advantage of the assignment instrument through zero even with stronger encouragement. In the original context, 475 labels reverse the better estimator between endpoints; the greater variance of an instrumental estimate matters when confounding bias is small.

| Outcome confounding | Original first stage 0.12, gain (SE) | Alternate first stage 0.22, gain (SE) |
|---:|---:|---:|
| 0.72 | 0.25145 (0.0030599) | 0.27302 (0.0024043) |
| 0.54 | 0.11969 (0.0031618) | 0.14533 (0.0022919) |
| 0.36 | 0.025077 (0.0031949) | 0.054517 (0.00199) |
| 0.18 | -0.029779 (0.0031571) | -0.0031 (0.0019569) |
| 0.0 | -0.050039 (0.0033888) | -0.02047 (0.0015805) |

: Exploratory two-factor grid for Study II: paired gain in squared effect error per sample across outcome confounding and first-stage strength, with 512 shared labels per cell. {#tbl:sensitivity-study2}

![Two-factor exploratory sensitivity of the paired gains. Audit accuracy generally raises the Study I gain across the grid under both assumed-compliance settings, while outcome confounding raises the Study II gain under both first-stage settings (so reducing outcome confounding lowers it); points are paired mean gains over 512 shared labels and whiskers span 1.96 paired standard errors.](figures/sensitivity-forest.png){#fig:sensitivity width=94% fig-alt="Two-panel forest sensitivity plot: Study I gain in graph misclassification loss per campaign across audit accuracy levels 0.58 to 0.94 for model compliance 0.62 and 0.22, interaction 0.00977 (SE 0.02799); Study II gain in squared effect error per sample across outcome confounding levels 0.72 to 0.0 for first stage 0.12 and 0.22, interaction 0.00800 (SE 0.00390); zero lines included; 512 paired labels per point."}

### What is recovery worth?

Let $g$ denote mean gain and $r$ the proposed policy's mean recovery loss minus the baseline's. A nonnegative weight $t$ converts recovery units into score units. For this hypothetical tradeoff, [@eq:recovery-tradeoff] holds:

$$
U(t)=g-tr,\qquad
(\forall t\geq 0,\ U(t)>0)\ \Longleftrightarrow\ (g>0\ \land\ r\leq 0).
$$ {#eq:recovery-tradeoff}

The equivalence in [@eq:recovery-tradeoff] follows by testing zero and allowing arbitrarily large weights. Recovery may already contribute to the primary score; the weight measures an additional preference and needs a separate justification before practical use.

### How concentrated is a strict lead?

Orient individual contributions $x_i$ toward the leading arm. For any threshold $z\geq 0$, removing a set $D$ of at most $k$ labels discards a total bounded by [@eq:omission-bound]:

$$
\sum_{i\in D} x_i\ \leq\ kz+\sum_i\max(0,x_i-z).
$$ {#eq:omission-bound}

Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label; a zero denotes an initial tie, and if every pair favors one policy no such prefix exists. The bound in [@eq:omission-bound] holds regardless of the probability that a particular pair goes missing ([@tbl:omissions]). The baseline's advantage for graph classification under stress can disappear after nine targeted omissions, while the proposal's stress advantage for effect estimation survives any 493 omissions. Weighting recovery loss more heavily cannot reverse either ranking because the respective leading arm also has the lower mean recovery loss. The accompanying Lean development proves the conditional inequalities and checks recorded comparisons; the proofs do not establish field validity or the appropriateness of any recovery weight.

| Setting | Study I omissions | Study II omissions |
|:---|---:|---:|
| Mechanism | 39 | 289 |
| Stress | 9 | 494 |
| Restored | 46 | 434 |

: Smallest number of targeted label omissions that can erase the leading arm's advantage while retaining at least one label; zero indicates an initial tie and a value equal to the sample size would indicate that every pair favors the same arm. {#tbl:omissions}

## What the evidence supports, and what it does not

**Supported inside the simulated families.** In Study II, the stress advantage of the assignment instrument over as-treated association is large relative to its paired Monte Carlo standard error in both independent validation (0.2471, SE 0.003596) and prospective replication (0.2514, SE 0.00306), and restoration of outcome confounding while the first stage remains weak reverses the ranking (-0.05004, SE 0.003389). In Study I, audit conditioning improves graph misclassification loss in the mechanism setting in both validation (0.08789, SE 0.01671) and replication (0.07617, SE 0.01727), and the exploratory grid shows a broad transition toward benefit as audit accuracy rises under both assumed-compliance settings. The exact fixture laws, chance-audit invariance and Brier decomposition in [@prop:causal-separating-witness], [@prop:fair-audit-odds] and [@prop:brier-boundary] are established conditional identities rather than empirical estimates. The adaptive campaign's assumed-law ordering is exact for its stated kernel: adaptive at 0.55092 improves on masked adaptive at 0.55183 and greedy at 0.55176, with the first action changing from X under greedy to Y under adaptive.

**Secondary, exploratory or imprecise.** In Study I the stress point estimate is negative in independent validation (-0.04102, SE 0.01706) and prospective replication (-0.01758, SE 0.01691); the replication interval includes zero and both estimates are small relative to the mechanism gains. The two-factor interactions are small relative to their paired standard errors in Study I (0.0097656, SE 0.027989) and modest in Study II (0.007996, SE 0.0038957); they describe particular stress contexts and not global equivalence of mechanisms. The omission bound shows that the Study I stress advantage is fragile to a small number of targeted labels, whereas the Study II stress advantage is much more concentrated. The adaptive campaign's held-out adaptive-minus-greedy contrast (0.04542, SE 0.05959) is compatible with no difference and with both positive and negative differences, and its development contrast (0.02947, SE 0.07374) is likewise imprecise.

**Not established.** The results do not show that auditing is generally beneficial, that conditioning on any compliance record dominates marginal readout, that the advice to instrument always wins, or that the first-stage guard recovers a point effect without sampling risk. The constant zero predictor attains 0.04000 squared error in Study II because every simulated effect has magnitude 0.20, so a lower mean squared error for the guarded estimator can partially reflect fallback frequency. The simulation assumes graph-invariant compliance, symmetric audit errors, independent trials, random assignment, exclusion, a homogeneous additive effect and a restricted graph family; it does not establish that these assumptions hold in any field system, nor does it identify effects under arbitrary interventions, heterogeneous treatment effects or unmeasured confounding beyond the stated latent-liability generator. No claim of external validity, peer review or field replication is made.
