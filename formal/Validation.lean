import FepSketches.finite_probability
import Mathlib.Tactic.Ring

namespace ValidationCausalDiscovery

theorem uninformative_readout (q sensitivity : ℝ) (h : sensitivity = 0) :
    1 + 2 * sensitivity * q = 1 := by
  rw [h]
  ring

#print axioms uninformative_readout

theorem inclusive_tenth (high low : ℕ) :
    450 ≤ 10 * (high - low) ↔ low + 45 ≤ high := by
  omega

#print axioms inclusive_tenth

theorem fallback_error (effect : ℝ) :
    (0 - effect)^2 = effect^2 := by
  ring

#print axioms fallback_error

end ValidationCausalDiscovery
