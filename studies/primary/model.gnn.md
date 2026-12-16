# Audit-conditioned causal discovery

## GNNSection
ActInfPOMDP

## GNNVersionAndFlags
GNN v1

## ModelName
Audit-conditioned causal discovery

## ModelAnnotation
When does conditioning on an imperfect compliance audit improve graph recovery? Condition graph likelihoods on noisy per-trial evidence of intervention completion. Each node carries one structured episode. The score node is restricted to evaluation.

## StateSpaceBlock
graph_direction[1,type=float]
intervention_readouts[1,type=float]
graph_prediction[1,type=float]
outcome[1,type=float]

## Connections
graph_direction>intervention_readouts
intervention_readouts>graph_prediction
graph_prediction>outcome
graph_direction>outcome

## InitialParameterization
trials=18
compliance=0.62
accuracy=0.85
strength=0.34
model_compliance=0.62
model_accuracy=0.85

## Equations
intervention_readouts=observe(graph_direction)
graph_prediction=decide(intervention_readouts)
outcome=score(graph_direction,graph_prediction)

## Time
Dynamic
DiscreteTime
ModelTimeHorizon=1

## ActInfOntologyAnnotation
graph_direction=HiddenState
intervention_readouts=Observation
graph_prediction=Action
outcome=Outcome

## Footer
The episode unfolds inside the declared operators. This graph describes the information available at their boundaries.
