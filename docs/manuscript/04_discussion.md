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


# Exploratory sensitivity of the comparisons

We chose the following diagnostics after examining the registered outcomes. All calculations reuse the public labels. The comparisons describe what happens inside the simulators and supply no independent replication.

## Changing two assumptions together

Write $g_i(a,b)$ for the oriented gain on label $i$. The registered parameter moves from the stressed value $a_0$ to the restored value $a_1$. We repeat that comparison after changing a second parameter from $b_0$ to $b_1$. For each label we calculate

$$
I_i = [g_i(a_1,b_1)-g_i(a_0,b_1)]-[g_i(a_1,b_0)-g_i(a_0,b_0)].
$$ {#eq:twofactors}

The interaction in [@eq:twofactors] has the units of gain. We average it over 512 labels and calculate the standard error from the paired interactions. A small interaction can coexist with different gains throughout the grid. In a sequential simulation the same random stream can yield a different event sequence after the first parameter change.

## Graph error avoided

Does calibrating assumed compliance change the value of a better audit?

The proposal `audit_conditioned` competes with `marginal_readout`. Gain is measured in graph misclassification loss per campaign. The two gain columns vary `model_compliance`.

| Accuracy | Original 0.62, gain (SE) | Alternate 0.22, gain (SE) |
| --- | --- | --- |
| 0.58 | -0.017578 (0.016913) | -0.025391 (0.021829) |
| 0.67 | -0.033203 (0.018385) | -0.025391 (0.023838) |
| 0.76 | 0.021484 (0.017351) | 0.042969 (0.021863) |
| 0.85 | 0.037109 (0.019383) | 0.060547 (0.022216) |
| 0.94 | 0.089844 (0.019341) | 0.091797 (0.022689) |

The original endpoint change was 0.10742 (0.025572). The alternative change was 0.11719 (0.030095). Their paired interaction was **0.0097656 (0.027989)** in the same units.

At the original setting of the second parameter, moving between endpoints changed the released observations for 512 labels, the pair of policy outputs for 512 and the pair of scores for 291. The gain changed for 162 labels. The winning policy switched strictly for 5. A policy output can include a probability even when the terminal action stays the same.

Better audit accuracy first lowers and then raises the advantage of conditioning on compliance. Both settings cross from negative to positive between 0.67 and 0.76. A changed posterior can preserve the final graph choice, so the posterior record alone overstates decision sensitivity.

## Squared effect error avoided

Does a stronger encouragement contrast change sensitivity to outcome confounding?

The proposal `assignment_instrument` competes with `as_treated`. Gain is measured in squared effect error per sample. The two gain columns vary `first_stage`.

| Outcome confounding | Original 0.12, gain (SE) | Alternate 0.22, gain (SE) |
| --- | --- | --- |
| 0.72 | 0.25145 (0.0030599) | 0.27302 (0.0024043) |
| 0.54 | 0.11969 (0.0031618) | 0.14533 (0.0022919) |
| 0.36 | 0.025077 (0.0031949) | 0.054517 (0.00199) |
| 0.18 | -0.029779 (0.0031571) | -0.0031 (0.0019569) |
| 0.0 | -0.050039 (0.0033888) | -0.02047 (0.0015805) |

The original endpoint change was -0.30149 (0.0044117). The alternative change was -0.29349 (0.0025549). Their paired interaction was **0.007996 (0.0038957)** in the same units.

At the original setting of the second parameter, moving between endpoints changed the released observations for 512 labels, the pair of policy outputs for 512 and the pair of scores for 512. The gain changed for 512 labels. The winning policy switched strictly for 475. A policy output can include a probability even when the terminal action stays the same.

Reducing outcome confounding moves the advantage of the assignment instrument through zero even with stronger encouragement. In the original context, 475 labels reverse the better estimator between endpoints. The greater variance of an instrumental estimate matters when confounding bias is small.

The two cover panels show these gains in their respective units. Bars represent one paired standard error within a cell. A line joins evaluated settings to guide the eye. It does not specify an interpolation law.

## What is recovery worth?

Let $g$ denote mean gain and $r$ the proposed policy’s mean recovery loss minus the baseline’s. A nonnegative weight $t$ converts recovery units into score units. For this hypothetical tradeoff,

$$
U(t)=g-tr,\qquad
(\forall t\geq 0,\ U(t)>0)\ \Longleftrightarrow\ (g>0\ \land\ r\leq 0).
$$ {#eq:recoverysign}

The equivalence in [@eq:recoverysign] follows by testing zero and allowing arbitrarily large weights. Recovery may already contribute to the primary score. The weight measures an additional preference and needs a separate justification before practical use.

## How concentrated is a strict lead?

Orient individual contributions $x_i$ toward the leading arm. For any threshold $z\geq 0$, removing a set $D$ of at most $k$ labels discards a total bounded by

$$
\sum_{i\in D} x_i\ \leq\ kz+\sum_i\max(0,x_i-z).
$$ {#eq:omitpairs}

Each term is at most its capped part plus the positive excess. Sorting contributions from largest to smallest attains the worst removal. We report the smallest prefix that can erase the lead while retaining at least one label. A zero denotes an initial tie. If every pair favors one policy, no such prefix exists. The bound in [@eq:omitpairs] holds regardless of the probability that a particular pair goes missing.

| Setting | Study I omissions | Study II omissions |
|:---|---:|---:|
| Mechanism | 39 | 289 |
| Stress | 9 | 494 |
| Restored | 46 | 434 |

The baseline’s advantage for graph classification under stress can disappear after nine targeted omissions. The proposal’s stress advantage for effect estimation survives any 493 omissions. Weighting recovery loss more heavily cannot reverse either ranking because the respective leading arm also has the lower mean recovery loss.

The accompanying Lean development proves the conditional inequalities and checks recorded comparisons. The proofs do not establish field validity or the appropriateness of any recovery weight.

## When a better measurement and a better instrument diverge

An audit changes what the analyst can infer about an attempted intervention. It need not change the intervention itself [@eberhardt2007interventions]. In the stressed graph experiment, every equal-score pair had different recorded outputs. This makes the probability assigned to the true graph an especially useful companion to the winning graph. A threshold can hide a change in confidence, and a wrong audit model can make that confidence unwarranted.

A prospective diagnostic would reserve trials with independently observed completion. Calibrate the audit on earlier trials and score predicted probabilities and graph choices separately in later blocks. Compare an audit with errors that depend on the assigned target against one with a single error rate. A gain confined to the latter simulation would weaken any claim that marginal accuracy alone predicts the value of auditing.

The encouragement experiment scores error against a homogeneous effect. With heterogeneous effects, random assignment, exclusion, monotonicity and a nonzero first stage can instead identify an average for compliers [@angrist1996]. Changing that target would change the meaning of recovery. In a follow-up simulation, vary uptake and outcome confounding independently while retaining the principal strata and their potential outcomes for scoring. Report the assignment effect, the first stage, the frequency of fallback and the error among admitted ratios alongside unconditional error. If the apparent advantage survives only because the fallback suppresses unstable ratios, attribute it to the complete decision rule. A successful comparison under those conditions cannot validate the exclusion restriction in an observational application.
