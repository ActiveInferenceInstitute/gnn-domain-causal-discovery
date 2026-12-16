# Results

## Exact design and paired outcomes

The one-step policy begins by attempting to set X, with expected one-query-and-stop risk 0.56320. Exact adaptive design begins by attempting to set Y and has full-campaign risk 0.55092 under the fitted law. The masked adaptive value is 0.55183, so audit access improves the assumed-law optimum by 0.00091. When greedy reevaluates after each observed result, its full-campaign risk is 0.55176.

Held-out mean score is 0.56969 for greedy, 0.61511 for adaptive, 0.58963 for masked adaptive, and 0.63219 for random. The paired adaptive-minus-greedy difference is +0.04542 (standard error 0.05959), and the development estimate is +0.02947 (standard error 0.07374). These differences are imprecise. The development exact design improves its planned decision tree, while the sampled campaign comparisons do not establish an improvement in realized cost or a general benefit from auditing.

Greedy uses five credits and adaptive averages 4.52 in the held-out campaigns. Greedy audits in all 128 held-out campaigns, compared with 87 adaptive audit uses. Held-out mean graph log loss is 1.06172 for greedy and 1.08665 for adaptive. Changing audit error, compliance and the mechanism prior together prevents attributing the realized contrast to any single shift.

In the independent witness, compliance 0.6 and fork strength 0.8 yield an X-marginal gap of 0.18 under the Y attempt. The passive gap is zero. At a chance-level audit, renormalizing after its common factor leaves the graph posterior unchanged.

## Earlier fixed-schedule controls

A prior sensitivity analysis measured which passive histories changed the first action under fixed mechanisms. The two-trial readout comparison measured what additional nodes and an exact success bit could provide under a fixed schedule. Both use the earlier evidence and distinct cost assumptions.


![A changed first action is weighted by the probability of its passive history under that prior.](figures/panel-5.png){#fig:panel5 width=94% fig-alt="percent of passive mass. Uniform 0, Chain-heavy 0, Fork-heavy 0, Chain 80 percent 48.316, Chain and collider 20.453."}

![Lowest exact two-trial error across fixed schedules. The intervention success probability is hidden and shared within each pair. +a denotes a recorded success indicator.](figures/panel-6.png){#fig:panel6 width=94% fig-alt="Bayes error (%). X 38.428, XY 35.352, XYZ 35.352, XY+a 34.912, XYZ+a 34.912."}
