# Generative study and claim notes

A campaign draws one graph, mechanism and compliance rate. Its trials use address-keyed exogenous uniforms and expose only the action, partial readout, any purchased noisy audit bit and cost. States, actual success and unobserved node values stay in evaluator records. Both exact policies solve their budget problem against the development law. The held-out generator shifts graph prevalence, mechanism strengths, compliance rates and audit quality.

## Independent microcase

Use a chain with fair marginal X, a fork with X agreeing with Y with probability 4/5, and compliance 3/5. Under observation both X marginals are 1/2. Their difference is `passive_gap` = 0. After attempting to set Y to one, chain X remains fair. Fork X has marginal (2/5)(1/2) + (3/5)(4/5). Subtract the chain probability to obtain `intervention_gap` = 9/50. A fair audit multiplies both graph likelihoods for X = 1 by 1/2. Compute the fork posterior at equal prior before and after this common scaling to obtain `fair_audit_gap` = 0.

The history theorem covers stochastic designs conditional on equality of the complete history-indexed public kernels, including the implications of prior hidden-state updates. A single public readout witnesses separation under strictly positive compliance and an operative fork effect. These conditions do not establish identification for general soft interventions or unrestricted causal models.

The full expected policy risk under the fitted law can be recomputed with `compiled_policy_risk(PRIOR, BUDGET, mode)` for each deterministic campaign. This integrates the later greedy replan decisions as well as those of exact adaptive design.
