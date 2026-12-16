## Audit quality and partial compliance in graph discovery

A soft intervention can leave two causal structures difficult to distinguish when investigators cannot tell which assignments were completed. The earlier campaign model purchases noisy audit bits along with partial readouts. Here the intervention target and trial count are fixed so that conditioning on audit information can be evaluated without simultaneous changes to a query schedule. The comparison uses a chain and a fork with equal prior probability and a binary response recorded after each attempt to set the shared node.

Let $G=1$ denote the fork, $C=1$ denote completion, and $\gamma$ denote the increase in the response probability for a completed assignment under the fork. The public response $X$ and binary audit $A$ satisfy

$$
\Pr(X=1\mid G,C)=\frac{1}{2}+\gamma GC,
\qquad
\Pr(A=C\mid C)=q.

$$
The audits are independent of the response given graph and completion. The graph and completion indicators are reserved for evaluation. Both policies see the intervention readouts and use the same nominal completion probability. The response-only policy marginalizes completion without the audit. The audit-conditioned policy substitutes the posterior completion probability given the audit in each graph likelihood. Both select the graph with larger posterior probability under an equal prior.

The matched development and evaluation campaigns draw a single graph per campaign. One evaluation condition combines lower completion with better audit quality. The stress condition reduces both completion and true audit accuracy relative to the planning model. Conditional likelihoods should concentrate useful response evidence among trials that likely completed, although a misspecified audit can overstate separation. Direction errors and Brier loss distinguish graph choice from calibrated belief.

This finite model assumes graph-invariant compliance and a symmetric audit channel. A pilot with recorded adherence would estimate false positive and false negative rates separately using blinded adjudication. A preregistered evaluation would then freeze the fitted channel and compare graph recovery and calibration in benchmark systems with known intervention targets and mechanism directions. The two-graph comparison makes no identification claim beyond that setting.
