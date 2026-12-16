import FepSketches.finite_probability
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace PairedCausalDiscovery

/-- A fair binary audit leaves the intervention probability unchanged after conditioning. -/
theorem fair_audit_compliance (c : ℝ) :
    (c * (1 / 2)) / (c * (1 / 2) + (1 - c) * (1 / 2)) = c := by
  have h : c * (1 / 2) + (1 - c) * (1 / 2) = (1 / 2 : ℝ) := by ring
  rw [h]
  ring

/-- With equal assignment-group background means, the Wald ratio recovers a constant effect. -/
theorem randomized_encouragement (effect back d₀ d₁ : ℝ) (h : d₁ - d₀ ≠ 0) :
    ((back + effect * d₁) - (back + effect * d₀)) / (d₁ - d₀) = effect := by
  apply (div_eq_iff h).2
  ring

#print axioms fair_audit_compliance
#print axioms randomized_encouragement

end PairedCausalDiscovery
