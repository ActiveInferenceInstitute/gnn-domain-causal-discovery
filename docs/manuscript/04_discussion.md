# Interpretation and limits

A separating experiment can be identifiable in principle and still have low practical value at limited compliance and budget. Audit value can come from distinguishing graph mechanisms indirectly through better interpretation of a failed or successful experiment. That makes audit quality relevant to transfer. The assumed-law optimum uses an audit on one branch, while the shifted evaluation gives neither a precise adaptive advantage nor an observed gain from audit access relative to masked adaptive planning.

The candidate mechanism set assumes that failed manipulation leaves the old regime unchanged and omits unmeasured common causes. Audits can have asymmetric or graph-dependent errors, and a successful assignment may change collateral mechanisms. The history proof addresses equality of observable kernels for the available experiment family. It gives no claim of identifiability under arbitrary interventions or against out-of-family graphs [@yang2018characterizing].

An empirical evaluation would predefine target actions, authorized success measurements and observable readouts in a system with independently known topology or well-validated interventions. Latent compliance and audit accuracy should be estimated on separate calibration campaigns, with imperfect assignment attempts retained. Freeze candidate mechanisms and stopping loss before deploying each policy. Compare whole campaigns at a common ceiling and report spend, edge recovery, posterior calibration, and held-out predictive performance alongside discrete graph errors.

# Two linked experiments

The first experiment isolates a mechanism in the original problem. The second asks a distinct question with a new observation and decision model. Both use synthetic worlds. The development sample comprises 64 seeds. Two held-out settings reuse 128 new seeds, so estimates across these settings are dependent. Each contrast uses a single paired difference per world. A world containing multiple agents, events or factorial cells contributes one observation.

## Audit quality and partial compliance in graph discovery

A soft intervention can leave two causal structures difficult to distinguish when investigators cannot tell which assignments were completed. The earlier campaign model purchases noisy audit bits along with partial readouts. Here the intervention target and trial count are fixed so that conditioning on audit information can be evaluated without simultaneous changes to a query schedule. The comparison uses a chain and a fork with equal prior probability and a binary response recorded after each attempt to set the shared node.

Let $G=1$ denote the fork, $C=1$ denote completion, and $\gamma$ denote the increase in the response probability for a completed assignment under the fork. The public response $X$ and binary audit $A$ satisfy

$$
\Pr(X=1\mid G,C)=\frac{1}{2}+\gamma GC,
\qquad
\Pr(A=C\mid C)=q.
$$ {#eq:mc402e46c0279}
The audits are independent of the response given graph and completion. The graph and completion indicators are reserved for evaluation. Both policies see the intervention readouts and use the same nominal completion probability. The response-only policy marginalizes completion without the audit. The audit-conditioned policy substitutes the posterior completion probability given the audit in each graph likelihood. Both select the graph with larger posterior probability under an equal prior.

The matched development and evaluation campaigns draw a single graph per campaign. One evaluation condition combines lower completion with better audit quality. The stress condition reduces both completion and true audit accuracy relative to the planning model. Conditional likelihoods should concentrate useful response evidence among trials that likely completed, although a misspecified audit can overstate separation. Direction errors and Brier loss distinguish graph choice from calibrated belief.

This finite model assumes graph-invariant compliance and a symmetric audit channel. A pilot with recorded adherence would estimate false positive and false negative rates separately using blinded adjudication. A preregistered evaluation would then freeze the fitted channel and compare graph recovery and calibration in benchmark systems with known intervention targets and mechanism directions. The two-graph comparison makes no identification claim beyond that setting.

### Paired estimates

The comparator is marginal readout. The proposed rule is audit conditioned. The score measures graph misclassification loss per campaign, with lower scores preferred. The difference subtracts the comparator from the proposed rule. The last column counts identical scores.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 0.2188 | 0.1094 | -0.1094 | 0.04519 | 55 |
| Mechanism | 128 | 0.2422 | 0.1562 | -0.08594 | 0.04003 | 101 |
| Stress | 128 | 0.3281 | 0.3359 | 0.007812 | 0.04223 | 99 |

The stress contrast is imprecise relative to its distance from zero. The proposed rule improves the score in 14 stress worlds and worsens it in 15. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Brier loss for the posterior probability of a fork. Its stress means are 0.23 for the comparator and 0.2436 for the proposal.

The two graph candidates and independent Bernoulli trials omit richer mechanisms.

## Randomized encouragement with incomplete receipt

The graph comparison leaves open a distinct question about estimating an effect. When treatment receipt depends on a liability that also affects the outcome, the observed treatment contrast combines causal response and differences in liability. Randomized encouragement changes treatment propensity while preserving the assignment groups' expected liability. The model compares an as-treated contrast with an instrumental estimate from the same balanced experiment.

Each participant has a binary latent liability $U$, a randomized assignment $Z$, a recorded receipt $D$, and a recorded binary outcome $Y$. The assignment shifts the probability of receipt. Liability shifts both receipt and the outcome risk. A homogeneous effect $\tau$ enters the outcome mean on the risk-difference scale, and assignment influences the outcome only through receipt. Under those assumptions the population contrasts obey

$$
\mathbb E[Y\mid Z=1]-\mathbb E[Y\mid Z=0]
=
\tau\bigl(\mathbb E[D\mid Z=1]-\mathbb E[D\mid Z=0]\bigr).
$$ {#eq:m648fffd57862}
The two policies observe the same assignment, receipt, and outcome records. The as-treated estimator compares observed outcome means by receipt. The instrumental estimator divides the observed assignment contrast in outcomes by the corresponding contrast in receipt. The intended rule returns zero below a predeclared first-stage cutoff (see the corrected boundary analysis below) and clips estimates to the possible risk-difference range. The evaluator uses the simulated effect to compute squared and absolute errors.

Matched worlds expose the bias and variance tradeoff. Eliminating liability from the outcome removes the shared cause of receipt and response, which should favor the more precise as-treated contrast. The weak-encouragement stress condition preserves confounding while raising instrumental sampling error and triggering the first-stage rule more often. The sign and magnitude of the effect are generated before assignment outcomes and remain hidden from both policies.

The exclusion restriction and homogeneous additive effect hold by construction. For empirical validation, randomized encouragement data with measured adherence could support a preregistered comparison of first-stage strength and assignment effects. Negative-control outcomes could assess direct assignment pathways, and a benchmark intervention with independent randomized receipt could provide a reference effect. Weak-instrument uncertainty and plausible exclusion failures should be reported separately in that evaluation.

### Paired estimates

The comparator is as treated. The proposed rule is assignment instrument. The score measures squared effect error per sample, with lower scores preferred. The difference subtracts the comparator from the proposed rule. The last column counts identical scores.

| Setting | Worlds | Comparator | Proposed | Difference | Paired SE | Ties |
|:---|---:|---:|---:|---:|---:|---:|
| Development | 64 | 0.1746 | 0.007958 | -0.1666 | 0.003653 | 0 |
| Mechanism | 128 | 0.0009635 | 0.0079 | 0.006936 | 0.0008869 | 0 |
| Stress | 128 | 0.3088 | 0.04623 | -0.2626 | 0.005354 | 0 |

Under stress the mean favors the proposed rule. The proposed rule improves the score in 127 stress worlds and worsens it in 1. Stored decision records differ in 128 worlds. The recovery measure is defined as follows. Absolute error in the homogeneous treatment effect. Its stress means are 0.555 for the comparator and 0.1809 for the proposal.

Instrument exclusion, random assignment, and a constant treatment effect hold by construction.

## Interpreting the contrasts

In [@fig:paired], a positive value favors the proposed policy after orienting each outcome to its preferred direction. Intervals describe Monte Carlo uncertainty under each specified generator. Reusing a seed across settings need not preserve every draw when program branches change. The intervals do not address model misspecification, repeated comparisons or uncertainty about real population parameters. A tie in a finite simulation leaves open differences on other histories.

![Squares show the original 128 pairs and circles the 512 new pairs. Whiskers extend 1.96 paired standard errors either side of each mean. Panels use different units.](figures/paired.png){#fig:paired width=100% fig-alt="Original and independently generated estimates under mechanism and stress. Positive differences favor the proposed rule."}

## How the advantage changes under stress

A score improvement counts as a win. We estimate the chance of a decisive pair and, conditional on a difference, the chance of a win. Both probabilities have independent symmetric beta priors with half-unit shapes. The table gives the posterior predictive probability of a win in a fresh simulation under each setting. When every pair ties, the conditional win probability stays at its prior.

For the magnitude comparison we orient each score difference $g$ so positive favors the proposal. We keep the same seed label $i$ across the two settings and calculate

$$
s_i=g_{i,\mathrm{stress}}-g_{i,\mathrm{mechanism}}.
$$ {#eq:md0883ca386be}

Shift is the mean of these changes in each study’s own score units. SD is the posterior standard deviation of the mean under uniform simplex weights on the observed seed labels. It describes sensitivity to their relative weights and cannot capture outcomes absent from the simulations.

| Study | Mechanism | Stress | Shift | SD |
|:---|---:|---:|---:|---:|
| Graph | 0.1485 | 0.1105 | −0.09375 | 0.04852 |
| Effect | 0.166 | 0.9845 | 0.2695 | 0.005391 |

The encouragement estimator reverses its ranking as common causes strengthen and the first stage weakens. The joint change cannot identify which mechanism drives the reversal. The separate development diagnostic crosses first-stage strength and confounding at fixed sample size and reports results by cutoff. The graph audit loses much of its advantage as the observation law shifts.

JAX computes the paired moments and predictive probabilities [@jaxteam]. RxInfer independently fits both probability factors [@bagaev2023]. Both use the same outcome records. Agreement checks the computations, while the simulation assumptions require separate validation.

# Independent validation

A mismatched audit model reversed the graph comparison under stress. The encouragement estimate benefited from confounding in its comparator, yet a constant zero estimate remained a demanding control. In the following table, study I measures graph classification error and study II measures mean squared effect error. A positive gain favors the proposed policy. Each row has 512 paired comparisons. SE denotes the Monte Carlo standard error.

| Study and setting | Gain | SE | Wins | Ties | Losses |
|:---|---:|---:|---:|---:|---:|
| I · mechanism | 0.08789 | 0.01671 | 61 | 435 | 16 |
| I · stress | -0.04102 | 0.01706 | 28 | 435 | 49 |
| II · mechanism | -0.007313 | 0.0005492 | 112 | 1 | 399 |
| II · stress | 0.2471 | 0.003596 | 500 | 0 | 12 |

## Study I. Audit-conditioned causal discovery

Yang, Katcoff and Uhler characterize which graph distinctions are identifiable under general interventions [@yang2018characterizing]. Here the candidate graphs and response laws are specified in advance. The remaining question concerns the effect of imperfectly observed completion on classification and posterior calibration within that restricted family.

Each trial has eight possible combinations of receipt, audit and response. The validation simulator constructs their joint probabilities and draws one cell per attempt. A second calculation integrates out receipt, groups the observable pairs into four categories and sums the Brier loss over all multinomial counts. This gives a population reference for the implemented posterior under the specified law.

Crossing compliance of 0.22 and 0.40 with audit accuracy of 0.58 and 0.94 separates declining compliance from a noisier audit. At the lowest pair the fixed model gives expected Brier loss 0.291, compared with 0.225 if the investigator knows both channel parameters. At the highest pair the corresponding risks are 0.130 and 0.126. The larger gap in the first comparison measures a cost of misspecification conditional on this two-graph family. A measured audit could also depend on the response after conditioning on receipt, violating the likelihood used here.

A prospective replication should estimate the channel on adjudicated attempts and hold out entire campaigns. Compare predicted graph probabilities with known directions and separately inspect audit errors stratified by response.

Stress changed the mean gain by -0.1289 (paired SE 0.02276). The probability or graph label differed in every world. The selected graph changed in 77 of 512 worlds under each setting. The recovery endpoint was Brier loss for the posterior probability of a fork. Its proposed-minus-comparator contrast was -0.06223 under the mechanism and 0.01854 under stress.

Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from 0.0552 to 0.05571.

## Study II. Encouragement under latent confounding

Staiger and Stock analyze the behavior of instrumental-variable procedures as the instrument becomes weakly associated with the endogenous predictor [@staiger1994weak]. In the balanced experiment here, the observed receipt contrast can fall near zero and amplify noise in the outcome contrast. Clipping and fallback change the sampling distribution further, so the risk comparison applies to the complete decision rule.

The threshold operates on counts. With 450 assignments per group a difference of exactly 45 receipts qualifies at the 0.10 cutoff. Subtracting rounded proportions rejected that boundary on historical stress seeds 60005, 60019 and 60096. Rational comparison restores these cases. Twelve checks span differences of 44, 45 and 46 at four initial receipt counts.

The corrected stress replay returns zero in 34 of 128 samples, down from 37. Mean squared error rises from 0.04623 to 0.04786. Conditional on acceptance it is 0.05070. Since every simulated effect has magnitude 0.20, the constant zero predictor attains 0.04000 across the entire sample. Frequent fallback can therefore conceal weak identification. The conditional error describes a selected subset and cannot establish the benefit of accepting a marginal sample.

On the fresh stress sample, squared error averaged 0.29868 for association and 0.05162 for encouragement. The zero rule again attained 0.04. This ranking is specific to the stipulated effect magnitude.

An independent generator samples the joint liability, receipt and outcome law within assignment groups. Varying encouragement strength, outcome confounding and the cutoff tests the sensitivity of the fallback frequency and estimation risk. For empirical assessment, freeze the rule before observing responses, retain every assignment denominator and report weak-instrument uncertainty and negative controls alongside the estimate.

Stress changed the mean gain by 0.2544 (paired SE 0.003638). The complete policy outputs differed in 512 mechanism worlds and 512 stress worlds. The recovery endpoint was absolute error in the homogeneous treatment effect. Its proposed-minus-comparator contrast was 0.04552 under the mechanism and -0.3602 under stress.

Changing the symmetric beta shape from one half to one changed the predicted probability of a stress win from 0.9747 to 0.9728.

# Prospective replication and sensitivity

We committed each protocol and the executable scoring rules to the public repository before drawing any labels for this replication. We used 512 fresh labels per study. Each label defines a matched comparison under the mechanism and stress settings. A diagnostic run restores one factor in the stress setting to its mechanism value. It shares that label and contributes no extra independent observation.

The primary estimate is the mean gain under stress. A positive gain favors the proposed policy in the study’s own units. Write $g_i(s)$ for the signed gain on label $i$ in setting $s$. If $r$ restores a single factor of the stress setting $s$, the paired sensitivity estimate and its Monte Carlo standard error are

$$
d_i = g_i(r)-g_i(s), \qquad
\bar d=\frac{1}{n}\sum_i d_i, \qquad
\mathrm{SE}(\bar d)=\sqrt{\frac{\sum_i(d_i-\bar d)^2}{n(n-1)}}.
$$ {#eq:pairedrestore}

The effect in [@eq:pairedrestore] measures how the policy comparison changes. A positive value can arise even when both policies deteriorate. Parentheses below give paired standard errors. A tie means equal utility on one label. The last column counts ties on which the full reference outputs differ, including differences in reported probabilities.

## Audit-conditioned causal discovery

Does improving the compliance audit alter posterior recovery before graph decisions change? The diagnostic changes `accuracy` from 0.58 to 0.94. We measure gain in graph misclassification loss per campaign.

| Setting | Gain (SE) | Wins | Ties | Losses | Changed ties |
|:---|---:|---:|---:|---:|---:|
| Mechanism | 0.07617 (0.01727) | 60 | 431 | 21 | 431 |
| Stress | −0.01758 (0.01691) | 33 | 437 | 42 | 437 |
| Restored | 0.08984 (0.01934) | 74 | 410 | 28 | 410 |

Stress minus mechanism was −0.09375 (0.0219). Restoration minus stress was 0.1074 (0.02557). The recovery endpoint was brier loss for the posterior probability of a fork. Its stress difference, proposed minus baseline, was 0.01441 (0.008496).

Restoring audit accuracy moved the gain from slightly negative to positive. Many distinct outputs incur the same classification loss. Probabilistic recovery and the final graph choice answer different questions here.

**Decision boundary.** Under a fixed fork probability, the excess expected Brier loss is the squared distance from that probability. Forecasts on the same side of the decision threshold can give identical classifications and different Brier losses.

## Encouragement under latent confounding

Does removing outcome confounding eliminate the benefit of encouragement when the first stage remains weak? The diagnostic changes `outcome_confounding` from 0.72 to 0.0. We measure gain in squared effect error per sample.

| Setting | Gain (SE) | Wins | Ties | Losses | Changed ties |
|:---|---:|---:|---:|---:|---:|
| Mechanism | −0.007354 (0.0004825) | 90 | 0 | 422 | 0 |
| Stress | 0.2514 (0.00306) | 505 | 0 | 7 | 0 |
| Restored | −0.05004 (0.003389) | 34 | 0 | 478 | 0 |

Stress minus mechanism was 0.2588 (0.003126). Restoration minus stress was −0.3015 (0.004412). The recovery endpoint was absolute error in the homogeneous treatment effect. Its stress difference, proposed minus baseline, was −0.3646 (0.005407).

Removing outcome confounding reversed the ranking while encouragement stayed weak. The advantage under stress therefore depends on the competing estimate being biased enough to compensate for the instrument’s sampling variability.

**Decision boundary.** With 450 observations per arm, a receipt-count gap of 45 reaches the one-tenth first-stage cutoff exactly. When the ratio is admitted and unclipped, it beats the zero fallback in squared error exactly when it has the same strict sign as the effect and less than twice its magnitude.

## Limits of the comparison

The two studies use different labels. The three settings within a study reuse labels, and the paired errors preserve this dependence. The restoration changes one parameter at the stressed values of all others. Its effect can differ at another point in the model. The Lean results establish conditional statements. The matching executable checks test their boundaries on constructed examples. Neither step establishes that the assumed data-generating process holds in the field.
