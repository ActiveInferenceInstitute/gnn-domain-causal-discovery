## Randomized encouragement with incomplete receipt

The graph comparison leaves open a distinct question about estimating an effect. When treatment receipt depends on a liability that also affects the outcome, the observed treatment contrast combines causal response and differences in liability. Randomized encouragement changes treatment propensity while preserving the assignment groups' expected liability. The model compares an as-treated contrast with an instrumental estimate from the same balanced experiment.

Each participant has a binary latent liability $U$, a randomized assignment $Z$, a recorded receipt $D$, and a recorded binary outcome $Y$. The assignment shifts the probability of receipt. Liability shifts both receipt and the outcome risk. A homogeneous effect $\tau$ enters the outcome mean on the risk-difference scale, and assignment influences the outcome only through receipt. Under those assumptions the population contrasts obey

$$
\mathbb E[Y\mid Z=1]-\mathbb E[Y\mid Z=0]
=
\tau\bigl(\mathbb E[D\mid Z=1]-\mathbb E[D\mid Z=0]\bigr).

$$
The two policies observe the same assignment, receipt, and outcome records. The as-treated estimator compares observed outcome means by receipt. The instrumental estimator divides the observed assignment contrast in outcomes by the corresponding contrast in receipt. It returns zero below a predeclared first-stage cutoff and clips estimates to the possible risk-difference range. The evaluator uses the simulated effect to compute squared and absolute errors.

Matched worlds expose the bias and variance tradeoff. Eliminating liability from the outcome removes the shared cause of receipt and response, which should favor the more precise as-treated contrast. The weak-encouragement stress condition preserves confounding while raising instrumental sampling error and triggering the first-stage rule more often. The sign and magnitude of the effect are generated before assignment outcomes and remain hidden from both policies.

The exclusion restriction and homogeneous additive effect hold by construction. For empirical validation, randomized encouragement data with measured adherence could support a preregistered comparison of first-stage strength and assignment effects. Negative-control outcomes could assess direct assignment pathways, and a benchmark intervention with independent randomized receipt could provide a reference effect. Weak-instrument uncertainty and plausible exclusion failures should be reported separately in that evaluation.
