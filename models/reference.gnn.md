# Separating causal hypotheses

## GNNSection
ActInfPOMDP

## GNNVersionAndFlags
GNN v1

## ModelName
Separating causal hypotheses / two-step observation control

## ModelAnnotation
Binary state in order [Chain X to Y to Z, Fork X from Y to Z]. Readings in order [X equals one, X equals zero].
Both reads come from independent trials under do(Y=1). The chain leaves X fair and the fork has P(X=1|do(Y=1))=0.8.
Synthetic passive control with a single no-op action. No policy optimization.
Condition on observation zero, predict one step and condition on observation one.

## StateSpaceBlock
s[2,type=float]
o[2,type=int]
u[1,type=int]
A[2,2,type=float]
B[2,2,1,type=float]
C[2,type=float]
D[2,type=float]
t[1,type=int]

## Connections
D>s
s-A
A-o
s-B
u>B

## InitialParameterization
prior_yes=0.5
emission_yes=0.5
emission_no=0.8
stay_yes=1
enter_yes=0

## Equations
D = [prior_yes,1-prior_yes]
A[0,:] = [emission_yes,emission_no]
A[1,:] = 1 - A[0,:]
B[0,:,0] = [stay_yes,enter_yes]
B[1,:,0] = 1 - B[0,:,0]
C = log([0.5,0.5])
q0 = normalize(A[0,:] * D)
predicted = B[:,:,0] @ q0
q1 = normalize(A[1,:] * predicted)

## Time
Dynamic
DiscreteTime
ModelTimeHorizon=2

## ActInfOntologyAnnotation
s=HiddenState
o=Observation
u=Action
A=LikelihoodMatrix
B=TransitionMatrix
C=LogPreferenceVector
D=PriorOverHiddenStates
t=Time

## Footer
Scalar inputs are parsed from this file. reference.py implements the equations.
All coefficients are illustrative. No empirical data or fitted observations.
