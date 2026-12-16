# Encouragement under latent confounding

## GNNSection
ActInfPOMDP

## GNNVersionAndFlags
GNN v1

## ModelName
Encouragement under latent confounding

## ModelAnnotation
When does randomized encouragement recover a causal effect more accurately than treatment association? Use the randomized assignment contrast and measured first stage to estimate the effect of receipt. Each node carries one structured episode. The score node is restricted to evaluation.

## StateSpaceBlock
unmeasured_confounder[1,type=float]
assignment_treatment_outcome[1,type=float]
effect_estimate[1,type=float]
outcome[1,type=float]

## Connections
unmeasured_confounder>assignment_treatment_outcome
assignment_treatment_outcome>effect_estimate
effect_estimate>outcome
unmeasured_confounder>outcome

## InitialParameterization
per_arm=450
first_stage=0.36
treatment_confounding=0.63
outcome_confounding=0.67
magnitude=0.2
min_first_stage=0.1

## Equations
assignment_treatment_outcome=observe(unmeasured_confounder)
effect_estimate=decide(assignment_treatment_outcome)
outcome=score(unmeasured_confounder,effect_estimate)

## Time
Dynamic
DiscreteTime
ModelTimeHorizon=1

## ActInfOntologyAnnotation
unmeasured_confounder=HiddenState
assignment_treatment_outcome=Observation
effect_estimate=Action
outcome=Outcome

## Footer
The episode unfolds inside the declared operators. This graph describes the information available at their boundaries.
