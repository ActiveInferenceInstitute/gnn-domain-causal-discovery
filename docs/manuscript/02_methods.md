# Methods

## Joint structural model

The chain is $X\to Y\to Z$, the fork is $X\leftarrow Y\to Z$, and the collider is $X\to Y\leftarrow Z$. Root nodes are fair. In chain and fork, each child agrees with its parent with probability $q$. In the collider, $P(Y=1)$ conditional on zero, one or two positive parents is $1-q$, $1/2$ or $q$. The factor $q$ takes two values, 0.68 and 0.84, in the fitted model. Both parameters are drawn once for the campaign.

::: {#def:campaign-compliance .definition title="Campaign-level compliance"}
A campaign's compliance rate is the conditional probability that an attempted manipulation succeeds on a given trial. It is fixed through the campaign, and successes have independent draws conditional on that rate.
:::

The fitted law in [@def:campaign-compliance] gives $\eta$ equal mass at 0.30 and 0.84.

For each attempted assignment set the target to one if success $S$ occurs. Otherwise the original structural factors remain. Passive observation releases $X,Y$. An attempt on $Y$ releases only $X$, and an attempt on $X$ or $Z$ releases only $Y$. The optional audit bit $B$ agrees with true success with probability 0.83 under the fitted model. Audits preserve the base observation projection. The public likelihood sums over omitted nodes and effective assignment.

$$
K_a(o\mid G,q,\eta) =
  \sum_{x,y,z,s}P(s\mid\eta,a)P(x,y,z\mid G,q,a,s)P(o\mid x,y,z,s,a).
$$ {#eq:causal-partial-kernel}

The investigator normalizes the joint posterior over 12 combinations after each released readout. Shared compliance makes outcomes dependent when marginalized over campaigns. The held-out generator changes graph weights, latent strength and compliance values, and audit accuracy drops to 0.70. Inference continues to use the calibrated scenario likelihood.

## Budget and policies

Observation, unaudited intervention, and audited intervention cost one, two and three credits. A five-credit cap permits an unaudited and audited attempt in the same campaign. The loss adds 0.003 per credit spent to a binary graph mistake. With belief $b$ and remaining credits $r$, the stopping loss is one minus the largest graph marginal.

$$
V(b,r)=\min\left(1-\max_g b(g),\,
  \min_{a:c_a\le r}\left[0.003c_a+
    \sum_o K_a(o\mid b)V(b^{a,o},r-c_a)\right]\right).
$$ {#eq:causal-stop-or-acquire}

Random chooses uniformly over feasible paid actions until it runs out of credits. Greedy evaluates only one more query before stop and reevaluates after receipt. Adaptive solves [@eq:causal-stop-or-acquire] over every reachable result. Masked adaptive solves the same problem with audited actions removed. Policies are matched on per-trial node, compliance and audit uniforms, kept in the evaluator world. Recovery uses graph log loss even when a rule stops without using its full ceiling. We evaluate 64 development and 128 held-out campaigns, with paired standard errors across campaigns.

## Indistinguishability and a separating readout

::: {#prop:causal-adaptive-history .proposition title="Public history under equal kernels"}
If two worlds have equal public outcome kernels at every history and next action, then applying the same stochastic policy gives the same probability to every finite public history in both worlds. Including stop as a terminal action gives the same law of public stopping histories.
:::

Multiplying the policy probability and the public observation probability at each step yields the history law. Induction over the suffix proves [@prop:causal-adaptive-history] in the domain Lean file. For a known matched pair of mechanisms, passive $X,Y$ agrees across the chain and fork. The theorem requires conditional kernels to agree given the whole history when a campaign shares unknown parameters.

::: {#prop:causal-separating-witness .proposition title="A partial separating intervention"}
After a $Y=1$ attempt, $P(X=1)$ is one half in the chain and $(1-\eta)/2+\eta q$ in the fork. Thus the X-only readout permits separation whenever $\eta>0$ and $q>1/2$.
:::

The gap proved in [@prop:causal-separating-witness] is $\eta(q-1/2)$. It vanishes at zero compliance or zero fork effect. At a fair audit accuracy the audit multiplies all graph likelihoods by the same factor and preserves the posterior.

## Earlier audit control


::: {#prop:fair-audit-odds .proposition title="A chance-level audit preserves graph probabilities"}
When the audit independently flips each true success bit with probability one half, appending their readings leaves the graph posterior and minimum classification risk unchanged at positive evidence.
:::

## Independent simulation protocol

The validation protocol separates the aims, data-generating mechanisms, estimands, methods and performance measures [@morris2019simulation]. A second implementation draws each world. Both policies receive the same admissible observations. A second evaluator reconstructs charges and recovery from the realized decisions. The experiment shares model assumptions and policy definitions with the earlier study.

Let $g_{ic}$ be the score gain for world $i$ in condition $c$, oriented so a benefit is positive. Each label is reused across the mechanism and stress conditions. The unit of uncertainty is the paired world. For $n=512$ we estimate the change in effect and its Monte Carlo variance by

$$
d_i = g_{i,S}-g_{i,M}, \qquad
\widehat{\Delta}=\frac{1}{n}\sum_{i=1}^{n}d_i, \qquad
\widehat{\mathrm{Var}}(\widehat{\Delta}) =
\frac{\sum_{i=1}^{n}(d_i-\widehat{\Delta})^2}{n(n-1)}.
$$ {#eq:m5e24285ad9e2}

This estimator retains within-label dependence. Differences between settings can combine several changes to the world law. Sensitivity checks using development labels isolate particular changes. Uncertainty about a real population or a misspecified simulator is outside this calculation.
