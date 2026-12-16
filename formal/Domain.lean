import FepSketches.finite_probability

namespace Edition5.CausalDiscovery

open FEP

/-- Two fair independently flipped audit bits contribute a factor of one
    quarter to every observed graph likelihood. Positive evidence remains required. -/
theorem fair_audit_leaves_graph_posterior
    {Graph Readout : Type*} [Fintype Graph] [Fintype Readout]
    (prior : FiniteLaw Graph) (masked : FiniteKernel Graph Readout)
    (audited : FiniteKernel Graph (Readout × Bool × Bool)) (readout : Readout)
    (first second : Bool)
    (fair : ∀ graph, audited graph (readout, first, second) = masked graph readout / 4)
    (hm : 0 < masked.predictive prior readout)
    (ha : 0 < audited.predictive prior (readout, first, second)) :
    audited.posterior prior (readout, first, second) ha = masked.posterior prior readout hm := by
  have predictive : audited.predictive prior (readout, first, second) =
      masked.predictive prior readout / 4 := by
    simp only [FiniteKernel.predictive_mass, fair, mul_div_assoc, Finset.sum_div]
  apply FiniteLaw.ext_mass
  funext graph
  change prior graph * audited graph (readout, first, second) /
      audited.predictive prior (readout, first, second) =
    prior graph * masked graph readout / masked.predictive prior readout
  rw [fair graph, predictive, ← mul_div_assoc]
  exact div_div_div_cancel_right₀ (by norm_num : (4 : ℝ) ≠ 0) _ _

#print axioms Edition5.CausalDiscovery.fair_audit_leaves_graph_posterior

/-- Reversed historyes carry every public action and outcome available to a
stochastic design. Terminal stopping can be represented by a final action. -/
noncomputable def publicPathMass {Action Outcome : Type*}
    (policy : List (Action × Outcome) → Action → ℝ)
    (kernel : List (Action × Outcome) → Action → Outcome → ℝ) :
    List (Action × Outcome) → List (Action × Outcome) → ℝ
  | _, [] => 1
  | history, event :: suffix =>
    policy history event.1 * kernel history event.1 event.2 *
      publicPathMass policy kernel (event :: history) suffix

/-- Equality of all public conditional kernels implies equality of every
history mass even under outcome-dependent randomized designs. -/
theorem adaptive_history_indistinguishable {Action Outcome : Type*}
    (policy : List (Action × Outcome) → Action → ℝ)
    (first second : List (Action × Outcome) → Action → Outcome → ℝ)
    (same : ∀ history action outcome, first history action outcome = second history action outcome)
    (history suffix : List (Action × Outcome)) :
    publicPathMass policy first history suffix = publicPathMass policy second history suffix := by
  induction suffix generalizing history with
  | nil => rfl
  | cons event rest ih =>
      simp only [publicPathMass, same, ih]

/-- An attempted intervention on Y separates the two observationally
matched mechanisms through the X-only readout whenever compliance has
positive mass and Y's influence on X in the fork is positive. -/
theorem compliant_intervention_separates (rate q : ℝ)
    (h : 0 < rate) (hq : (1 : ℝ) / 2 < q) :
    ((1 - rate) * (1 / 2) + rate * (1 / 2)) <
      ((1 - rate) * (1 / 2) + rate * q) := by
  exact add_lt_add_right (mul_lt_mul_of_pos_left hq h) _

#print axioms Edition5.CausalDiscovery.adaptive_history_indistinguishable
#print axioms Edition5.CausalDiscovery.compliant_intervention_separates

end Edition5.CausalDiscovery
