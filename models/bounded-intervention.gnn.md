# Finite-budget causal discovery

## GNNSection
Procedural Bayesian experiment design

## GNNVersionAndFlags
GNN v1
Project-specific procedural bindings

## ModelName
Finite-budget causal discovery

## ModelAnnotation
Three observed binary nodes have three candidate structural causal mechanisms. The passive law of the chain and fork coincides. A hard intervention replaces exactly one conditional distribution with a point mass. The hidden-confounder world is evaluator-only and expands the latent state by one node outside these dimensions.

## StateSpaceBlock
graphProbability[3,type=float]
mechanism[3,3,type=float]
regimeLaw[3,7,8,type=float]
noise[4,3,type=float]
observed[3,4,3,type=int]
posterior[3,4,3,type=float]
intervention[3,4,type=int]
cost[3,4,type=int]
terminalLoss[3,type=float]

## AxisBindings
graph=3:Config.graphs
node=3:NODES
trial=4:trial_clock
regime=7:REGIMES
outcome=8:OUTCOMES
policy=3:Policy

## FactorBindings
graphProbability=Config.prior
mechanism=Factor.probability
regimeLaw=law
noise=draw
observed=Observation.values
posterior=infer
intervention=choose
cost=Observation.cost
terminalLoss=score

## PriorBindings
graphProbability=Config.prior

## Connections
mechanism>regimeLaw
intervention>regimeLaw
regimeLaw>observed
noise>observed
observed>posterior
graphProbability>posterior
posterior>intervention
intervention>cost
posterior>terminalLoss

## InitialParameterization
nodes=["X","Y","Z"]
passive_reads=2
intervention_budget=2
intervention_cost=1
prior=["1/3","1/3","1/3"]

## ConditionalTables
{
  "graphs": [
    {"name": "chain", "factors": [
      {"node": "X", "parents": [], "p_one": ["1/2"]},
      {"node": "Y", "parents": ["X"], "p_one": ["1/8", "7/8"]},
      {"node": "Z", "parents": ["Y"], "p_one": ["1/5", "4/5"]}
    ]},
    {"name": "fork", "factors": [
      {"node": "Y", "parents": [], "p_one": ["1/2"]},
      {"node": "X", "parents": ["Y"], "p_one": ["1/8", "7/8"]},
      {"node": "Z", "parents": ["Y"], "p_one": ["1/5", "4/5"]}
    ]},
    {"name": "collider", "factors": [
      {"node": "X", "parents": [], "p_one": ["1/2"]},
      {"node": "Z", "parents": [], "p_one": ["1/2"]},
      {"node": "Y", "parents": ["X", "Z"], "p_one": ["1/8", "5/8", "3/8", "7/8"]}
    ]}
  ],
  "challenge": {"name": "confounded", "factors": [
    {"node": "H", "parents": [], "p_one": ["1/2"]},
    {"node": "X", "parents": ["H"], "p_one": ["1/10", "9/10"]},
    {"node": "Y", "parents": ["H"], "p_one": ["1/10", "9/10"]},
    {"node": "Z", "parents": ["H"], "p_one": ["1/10", "9/10"]}
  ]}
}

## ActionSpace
observe
target=Action.target
value=Action.value
stop
random
greedy
lookahead

## Time
DiscreteTrial
ModelTimeHorizon=4
TimeUnit=trial

## Equations
interventionalLaw[g,a,o] = pointMass(target,value) * productOfNonTargetFactors
posterior[g] = prior[g] * likelihood[g] / predictiveProbability
value[remaining] = min_a expectedOutcome(value[remaining-1])
value[0] = posteriorEntropy

## Footer
Passive acquisition uses the same mechanism product with no replaced factor. Observational and interventional assays use independent trial draws within a run. Policy order does not alter the addressed draws.
