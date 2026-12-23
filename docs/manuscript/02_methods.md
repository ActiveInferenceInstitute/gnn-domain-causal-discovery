# Methods

## Design at a glance

Table [@tbl:design-glance] summarizes the two linked paired studies and the separate adaptive-campaign experiment. Values come from the frozen study designs (`studies/primary/design.json`, `studies/second/design.json`) and the campaign specification in `scripts/generative.py`. The two paired studies use different observation processes, units and generators; their results are never pooled.

| Element | Study I: Audit-conditioned causal discovery | Study II: Encouragement under latent confounding | Adaptive campaign |
|---|---|---|---|
| Question | When does conditioning on an imperfect compliance audit improve graph recovery? | When does randomized encouragement recover a causal effect more accurately than treatment association? | When should a bounded investigator observe, intervene, audit assignment, or stop? |
| Unit of analysis | Paired campaign (seed and hidden graph) | Paired sample (seed and hidden effect) | Paired campaign (seed and latent state) |
| Arms or policies | `marginal_readout` versus `audit_conditioned` | `as_treated` versus `assignment_instrument` | `random`, `greedy`, `adaptive_masked`, `adaptive` |
| Information boundary | Public readouts and audit bits over 18 trials; graph, completion and strength hidden | Public assignment, receipt and outcome records; liability and effect hidden | Public partial readouts, optional audit bit, costs and remaining credits; graph, mechanism and compliance hidden |
| Primary outcome (lower better) | Graph misclassification loss per campaign | Squared effect error per sample | Graph decision loss plus query cost per campaign |
| Recovery endpoint | Brier loss for the posterior probability of a fork | Absolute error in the homogeneous effect | Graph log loss |
| Primary contrast and pairing | Oriented paired gain within matched worlds: comparator minus proposed for the lower-is-better score (positive favors proposed) | Oriented paired gain within matched worlds: comparator minus proposed for the lower-is-better score (positive favors proposed) | Adaptive minus greedy within matched campaigns (positive favors greedy) |
| Sample sizes | 64 development, 128 mechanism, 128 stress; 512 validation; 512 replication | 64 development, 128 mechanism, 128 stress; 512 validation; 512 replication | 64 development; 128 held-out |
| Uncertainty | Paired Monte Carlo standard error; beta-prior sensitivity; exploratory intervals | Paired Monte Carlo standard error; beta-prior sensitivity; exploratory intervals | Exact assumed-law risk; paired Monte Carlo standard error |

: Design at a glance: questions, units, information boundaries, outcomes, pairing and sample sizes for the two linked studies and the adaptive campaign. {#tbl:design-glance}

## Study I: audit-conditioned causal discovery

Each campaign hides a graph direction $G\in\{0,1\}$, with $G=1$ denoting the fork $X\leftarrow Y\to Z$ and $G=0$ the chain $X\to Y\to Z$. An attempted intervention on $Y$ succeeds with probability given by campaign compliance; let $C_t\in\{0,1\}$ record completion on trial $t$. When the attempt completes, the response probability increases by the structural strength $\gamma$ under the fork; the public readout $X_t$ and binary audit $A_t$ satisfy [@eq:study1-channel]:

$$
\Pr(X_t=1\mid G,C_t)=\frac{1}{2}+\gamma G C_t,\qquad
\Pr(A_t=C_t\mid C_t)=a,
$$ {#eq:study1-channel}

where $a\in[1/2,1]$ is the audit accuracy and audits are independent of the response given graph and completion. The design fixes 18 trials, structural strength $\gamma=0.34$ and planning-model compliance and accuracy of 0.62 and 0.85. Development worlds use those planning values. The mechanism setting raises compliance to 0.40 and accuracy to 0.94, while the stress setting lowers them to 0.22 and 0.58; the planning model stays fixed at 0.62 and 0.85 throughout, so stress and mechanism evaluations are misspecified relative to the truth. The response-only comparator `marginal_readout` plugs the nominal compliance into each likelihood. The proposed `audit_conditioned` policy replaces compliance by its posterior probability conditional on the observed audit bit and model parameters. Both policies choose the fork when the posterior probability of $G=1$ reaches $1/2$; under the model, the log-odds update after the 18 records in [@eq:study1-decision] is

$$
\log\frac{\Pr(G=1\mid \text{records})}{\Pr(G=0\mid \text{records})}
= \sum_{t=1}^{18}\log\!\left(1+(2X_t-1)\,2\gamma\,\widehat c_t(A_t)\right),
\qquad
\widehat c_t(1)=\frac{c_{\text{plan}}a_{\text{plan}}}{c_{\text{plan}}a_{\text{plan}}+(1-c_{\text{plan}})(1-a_{\text{plan}})},
$$ {#eq:study1-decision}

with $\widehat c_t(0)$ defined analogously from $1-a_{\text{plan}}$, and $\widehat c_t=c_{\text{plan}}$ for the marginal policy. The score of a campaign is graph misclassification loss, an indicator of a wrong graph choice. The recovery endpoint is Brier loss for the posterior probability assigned to the fork, $(G-\widehat p)^2$, which changes continuously even when the chosen graph does not. Each world is evaluated by paired scores; lower values are preferred, and the orientation of the paired gain is fixed by [@def:oriented-paired-gain].

## Study II: encouragement under latent confounding

Each sampled world contains a hidden binary liability $U$, a randomized assignment $Z$, a recorded receipt $D$ and a recorded binary outcome $Y$, with 450 observations per assignment arm. Assignment is balanced and independent of $U$. Receipt probability depends on $Z$ and on $U$, with its assignment contrast controlled by the first-stage parameter, and the outcome mean depends additively on $D$ through a homogeneous effect $\tau$ of magnitude 0.20 with random sign and linearly on $U$ through the outcome-confounding parameter. Under random assignment, exclusion of a direct assignment effect and a homogeneous additive effect, the population contrasts obey [@eq:encouragement-identity]:

$$
\mathbb E[Y\mid Z=1]-\mathbb E[Y\mid Z=0]
= \tau\bigl(\mathbb E[D\mid Z=1]-\mathbb E[D\mid Z=0]\bigr).
$$ {#eq:encouragement-identity}

The planning parameters set the first stage to 0.36, treatment confounding to 0.63 and outcome confounding to 0.67. Development worlds use those values. The mechanism setting sets outcome confounding to 0.0 while leaving the first stage at its planning value; the stress setting uses first stage 0.12, treatment confounding 0.76 and outcome confounding 0.72. The comparator `as_treated` compares observed outcome means by receipt status. The proposed `assignment_instrument` policy implements the guarded, clipped ratio rule of [@def:first-stage-guard], written explicitly in [@eq:encouragement-estimator]. The score is squared effect error per sample; the recovery endpoint is absolute error in the homogeneous effect.

::: {#def:first-stage-guard .definition title="First-stage-guarded encouragement estimator"}
Let $\bar D_z$ and $\bar Y_z$ be the sample means of receipt and outcome within assignment arm $z\in\{0,1\}$, let $\bar Y_{D=1}$ and $\bar Y_{D=0}$ be the observed outcome means by receipt status, and let $\kappa=0.10$ be the minimum first stage. The as-treated comparator is $\hat\tau_{\mathrm{AT}}=\bar Y_{D=1}-\bar Y_{D=0}$. The proposed rule returns zero when $\bar D_1-\bar D_0<\kappa$, and otherwise returns the assignment contrast in outcomes divided by the first-stage contrast, clipped to the risk-difference interval $[-1,1]$ as stated in [@eq:encouragement-estimator].
:::

$$
\hat\tau_{\mathrm{IV}} =
\begin{cases}
\operatorname{clip}_{[-1,1]}\!\left(\dfrac{\bar Y_1-\bar Y_0}{\bar D_1-\bar D_0}\right), & \bar D_1-\bar D_0\ge\kappa,\\[6pt]
0, & \bar D_1-\bar D_0<\kappa.
\end{cases}
$$ {#eq:encouragement-estimator}

The threshold and clipping are part of the evaluated policy. A replay audit found that subtracting rounded proportions rejected the exact boundary on three historical stress seeds; rational count comparison restored those cases. In the corrected validation replay, the fallback frequency and mean squared error are reported together with the conditional error among admitted ratios, because a lower unconditional error can hide frequent fallback and weak identification. [@prop:first-stage-boundary] records the resulting count boundary and the condition under which the unclipped ratio improves on the zero fallback in squared error.

## Adaptive campaign design

The separate adaptive campaign asks when a bounded investigator should observe, attempt an intervention, purchase a noisy audit bit or stop. The candidate graph is the chain, fork or collider; the structural probability $q$ takes values 0.68 and 0.84, and campaign compliance follows [@def:campaign-compliance].

::: {#def:campaign-compliance .definition title="Campaign-level compliance"}
A campaign's compliance rate is the conditional probability that an attempted manipulation succeeds on a given trial. It is fixed through the campaign, and successes have independent draws conditional on that rate.
:::

The fitted law in [@def:campaign-compliance] places equal mass on compliance 0.30 and 0.84 and gives the three graphs prior probabilities 0.39, 0.38 and 0.23, with independent uniform draws over the two $q$ values and two compliance values inside each graph, for 12 latent states. On each attempted assignment, the target node is set to the assigned value only if the attempt succeeds; otherwise its original structural factor remains. Passive observation releases $X$ and $Y$; an attempt on $Y$ releases only $X$, and an attempt on $X$ or $Z$ releases only $Y$. An optional audit bit agrees with true success with probability 0.83 under the fitted model and preserves the projection readout. The public likelihood sums over omitted nodes and unobserved assignment success, giving the partial kernel in [@eq:causal-partial-kernel]:

$$
K_a(o\mid G,q,\eta) =
  \sum_{x,y,z,s} P(s\mid\eta,a)\,P(x,y,z\mid G,q,a,s)\,P(o\mid x,y,z,s,a).
$$ {#eq:causal-partial-kernel}

After each released readout the investigator normalizes the joint posterior over the 12 latent states. Shared compliance makes trial outcomes dependent after marginalizing over campaigns. Observation, unaudited intervention and audited intervention cost 1, 2 and 3 credits respectively. A five-credit cap permits an unaudited and an audited attempt in one campaign, and the loss adds 0.003 per credit spent to a binary graph mistake. With belief $b$ and remaining credits $r$, stopping incurs the loss $1-\max_g b(g)$ and the exact value recursion satisfies [@eq:causal-stop-or-acquire]:

$$
V(b,r)=\min\left(1-\max_g b(g),\,
  \min_{a:c_a\le r}\left[0.003\,c_a+
    \sum_o K_a(o\mid b)\,V(b^{a,o},r-c_a)\right]\right).
$$ {#eq:causal-stop-or-acquire}

The `random` policy chooses uniformly among feasible paid actions until the budget is exhausted. `Greedy` evaluates one more query before stopping and replans after each result. `Adaptive` solves [@eq:causal-stop-or-acquire] over every reachable result, while `adaptive_masked` solves the same problem with audited actions removed. All policies are matched on per-trial node, compliance and audit uniforms drawn inside the evaluator world. Recovery uses graph log loss even when a policy stops without exhausting the ceiling. Development evaluation uses 64 calibrated campaigns; held-out evaluation uses 128 new campaigns in which graph prevalence shifts to 0.36, 0.40 and 0.24, $q$ takes values 0.72 and 0.89, compliance takes values 0.18 and 0.71, and true audit accuracy drops to 0.70 while policies continue to use the fitted planning law. Exact assumed-law policy values are computed by solving the same recursion over the fitted kernel; held-out means are paired across policies within each campaign and reported with Monte Carlo standard errors across campaigns.

## Identification and decision boundaries

The formal statements below collect the exact conditions used in the text. Their Lean counterparts appear in `formal/Domain.lean`, `formal/Paired.lean` and `formal/Integrated.lean`; `formal/integrated-obligations.json` binds the decision-boundary theorems to the study sources. Public history equivalence under equal kernels is used to delimit what a policy can learn from the available experiment family.

::: {#prop:causal-adaptive-history .proposition title="Public history under equal kernels"}
If two worlds have equal public outcome kernels at every history and next action, then applying the same stochastic policy gives the same probability to every finite public history in both worlds. Including stop as a terminal action gives the same law of public stopping histories.
:::

Multiplying the policy probability and the public observation probability at each step yields the history law, and induction over the suffix proves [@prop:causal-adaptive-history] in `formal/Domain.lean` (`adaptive_history_indistinguishable`). For a known matched pair of mechanisms, passive $X,Y$ agrees across the chain and fork. The theorem requires conditional kernels to agree given the whole history when a campaign shares unknown parameters.

::: {#prop:causal-separating-witness .proposition title="A partial separating intervention"}
Let $\eta\in[0,1]$ be the completion probability (compliance) of an attempt to set $Y=1$, and let $q$ be the probability that $X$ agrees with its fork parent $Y$. After that attempt, $P(X=1)$ is one half in the chain and $(1-\eta)/2+\eta q$ in the fork. Thus the X-only readout permits separation whenever $\eta>0$ and $q>1/2$.
:::

The gap proved in [@prop:causal-separating-witness] is $\eta(q-1/2)$, vanishing at zero compliance or zero fork effect and proved in `formal/Domain.lean` (`compliant_intervention_separates`). At a fair audit accuracy of one half, the audit multiplies all graph likelihoods by the same factor and preserves the posterior.

::: {#prop:fair-audit-odds .proposition title="A chance-level audit preserves graph probabilities"}
When each of two audit bits independently agrees with its true success bit with probability one half, appending both readings leaves the graph posterior and minimum classification risk unchanged whenever the observed readout has positive predictive probability.
:::

The identity in [@prop:fair-audit-odds] is formalized in `formal/Domain.lean` (`fair_audit_leaves_graph_posterior`) and checked numerically in [@tbl:audit-noise]. A worked numerical instance makes the separation and its chance-level cancellation concrete.

::: {#ex:chain-fork-witness .example title="A worked chain–fork witness under partial compliance"}
Take the chain and fork with fair roots, fork strength $q=0.8$ and compliance $\eta=0.6$. Passive observation gives $P(X=1)=1/2$ in both mechanisms, so the passive gap is 0. Under an attempt to set $Y=1$, the chain gives $P(X=1)=1/2$ and the fork gives $(1-0.6)/2+0.6\cdot0.8=0.68$, an intervention gap of 0.18. At a chance-level audit accuracy of one half, rescaling both graph likelihoods by the same factor leaves the equal-prior fork posterior unchanged, so the audit gap is 0.
:::

The Brier loss used as the graph recovery endpoint has an exact decomposition that separates calibrated probability forecasting from threshold classification.

::: {#prop:brier-boundary .proposition title="Excess Brier loss and the classification threshold"}
Let $B(p,q)=p(1-q)^2+(1-p)q^2$ be the expected Brier loss of forecast $q$ for a binary event with probability $p$. Then $B(p,q)-B(p,p)=(q-p)^2$. If $p$ and $q$ lie on the same side of $1/2$ with $p\ne q$, the threshold decisions agree, yet $B(p,p)<B(p,q)$.
:::

The decomposition in [@prop:brier-boundary] is recorded as [@eq:brier-loss] and proved in `formal/Integrated.lean` (`Integrated.Causal.primary_regret` and `primary_same_class`; the latter covers the case where $p$ and $q$ both exceed one half). It explains why two policies can record identical graph choices with different Brier recovery, and why a small gain in posterior calibration need not change a discrete verdict.

$$
B(p,q)-B(p,p)=(q-p)^2,\qquad B(p,q)=p(1-q)^2+(1-p)q^2.
$$ {#eq:brier-loss}

The analogous boundary for the encouragement rule follows from exact count arithmetic.

::: {#prop:first-stage-boundary .proposition title="Receipt-count cutoff and zero-fallback dominance"}
With 450 observations per assignment arm, a receipt-count gap $d$ satisfies $d/450\ge 1/10$ exactly when $d\ge 45$. When the ratio estimate $\hat\tau$ is admitted and unclipped, it has strictly lower squared error than the zero fallback for an effect $\tau\ne0$ exactly when $\hat\tau$ has the same strict sign as $\tau$ and $|\hat\tau|<2|\tau|$.
:::

Both parts of [@prop:first-stage-boundary] are checked in `formal/Integrated.lean` (`Integrated.Causal.second_boundary`, `second_improvement` and `second_reversal`). The result applies to the complete guarded estimator when its ratio is admitted, not to all realizations of the rule.

## Paired estimand and uncertainty

For a study with baseline arm $B$, proposed arm $P$ and loss $L$ oriented so that lower values are preferred, the evidence is organized around paired within-world gains.

::: {#def:oriented-paired-gain .definition title="Oriented paired gain"}
For world $i$ in setting $c$, let $g_i(c)=L_i(B)-L_i(P)$ when lower loss is better and define the reverse orientation if higher loss is better. Positive $g_i(c)$ favors the proposal. The paired estimand in setting $c$ is $\Delta(c)=\mathbb{E}[g_i(c)]$, estimated by the sample mean over shared worlds. The single-factor restoration contrast from stressed setting $s$ to restored setting $r$ is $\Delta(r)-\Delta(s)$, and the exploratory two-factor interaction is defined in [@eq:two-factor-interaction].
:::

All reported paired contrasts follow [@def:oriented-paired-gain]. For $n$ paired worlds with gains $g_{i,c}$ in condition $c$, the mean change and its Monte Carlo variance are estimated in [@eq:paired-monte-carlo], where the labels are reused across the mechanism and stress conditions:

$$
d_i = g_{i,S}-g_{i,M}, \qquad
\widehat{\Delta}=\frac{1}{n}\sum_{i=1}^{n}d_i, \qquad
\widehat{\mathrm{Var}}(\widehat{\Delta}) =
\frac{\sum_{i=1}^{n}(d_i-\widehat{\Delta})^2}{n(n-1)}.
$$ {#eq:paired-monte-carlo}

The variance estimator retains within-label dependence, and uncertainty about a real population or a misspecified simulator is outside this calculation. For the prospective replication, the primary estimate is the stress mean paired gain. Writing $g_i(s)$ for the signed gain on label $i$ in setting $s$, and letting $r$ restore a single factor of the stressed setting to its mechanism value, the paired restoration contrast and its standard error are given by [@eq:paired-restoration]:

$$
d_i = g_i(r)-g_i(s), \qquad
\bar d=\frac{1}{n}\sum_i d_i, \qquad
\mathrm{SE}(\bar d)=\sqrt{\frac{\sum_i(d_i-\bar d)^2}{n(n-1)}}.
$$ {#eq:paired-restoration}

A positive restoration value can arise even when both policies deteriorate, because the estimand measures the change in the policy comparison. When two factors are changed together, the exploratory interaction in [@eq:two-factor-interaction] compares the effect of moving one factor at the two contexts of a second parameter, reusing the same 512 labels:

$$
I_i = [g_i(a_1,b_1)-g_i(a_0,b_1)]-[g_i(a_1,b_0)-g_i(a_0,b_0)].
$$ {#eq:two-factor-interaction}

The interaction in [@eq:two-factor-interaction] has the units of gain; a small average interaction can coexist with different gains throughout the grid. For the earlier paired studies, the shift of the advantage between mechanism and stress settings is measured on the same label by [@eq:paired-shift]:

$$
s_i = g_{i,\mathrm{stress}}-g_{i,\mathrm{mechanism}}.
$$ {#eq:paired-shift}

The predictive probability of a win in a fresh simulation uses independent symmetric beta priors with shape one half on the decisive-pair and conditional-win probabilities; changing the shape to one provides a sensitivity check. The same inference is computed with the reference implementation, JAX and RxInfer to check numerical agreement, while the data-generating assumptions remain separate.

## Earlier controls and fixed schedules

The original fixture compares the chain, fork and collider on binary variables $X,Y,Z$ with a uniform prior over the three candidate graphs and an evaluator-only latent-cause challenge outside the prior. Each episode provides two passive reads and two one-credit hard interventions. Ten seeds cross four worlds for 40 episodes, of which 30 are in-family. Exact risk and entropy are computed by enumerating policies under the fixture law; panel [@fig:panel1] records the conditional versus interventional probabilities, and panels [@fig:panel2] to [@fig:panel4] summarize the pilot scores. A follow-up prior-sensitivity control reweights the same three mechanisms and counts changes in greedy first actions across 64 passive histories ([@fig:panel5]). A fixed-schedule model with an unknown compliance rate shared within each pair compares one- and two-assay readouts, with and without a recorded success indicator ([@fig:panel6]). A separate imperfect-audit check over symmetric flip rates from zero to one half compares the calibrated Bayes risk with the risk of treating noisy audit bits as perfect, and records the probability of impossible histories under that misspecification ([@tbl:audit-noise]). None of these earlier controls shares labels with the paired studies or the prospective replication.

## Independent validation, prospective replication and exploratory protocol

The validation protocol separates aims, data-generating mechanisms, estimands, methods and performance measures following [@morris2019simulation]. An independent generator draws each world; a separate evaluator reconstructs charges and recovery from realized decisions, and both policies receive the same admissible observations. The independent validation uses 512 fresh labels per study in the mechanism and stress settings. The prospective replication fixes both protocols and scoring rules before drawing 512 new labels per study for mechanism, stress and the single-factor restoration diagnostic; a restoration reuses the stress label and contributes no independent observation. All generated labels are retained, including ties and zeros, and no stopping rule depends on outcomes. Exploratory sensitivity analyses were chosen after inspecting the registered outcomes and reuse the public labels; they are reported as exploratory descriptions, not as independent replication. Implementation checks cover the GNN bindings, replay of the reference policy, JAX action outputs and RxInfer probability factors, with tolerances recorded in `evidence/inference.json`. The experimental design paths are summarized in [@fig:design].

![Design at a glance for the two linked paired studies: observation channels, policy rules, information boundaries and evidence stages, together with the separate adaptive campaign specification.](figures/design-flow.png){#fig:design width=94% fig-alt="Two-column schematic of Study I and Study II: Study I uses 18 trials with hidden graph and completion and compares marginal readout with audit-conditioned graph prediction scored by misclassification loss and Brier recovery; Study II uses 450 observations per arm with hidden liability and compares as-treated association with a first-stage-guarded Wald ratio scored by squared effect error and absolute error; both stages use 64 development, 128 mechanism, 128 stress, 512 validation and 512 replication worlds, with a separate adaptive campaign using a 5-credit budget and costs 1, 2, 3 credits."}
