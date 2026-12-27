import Mathlib

/-!
# The logarithmic denominator (Proposition `prop:B1`) and the algebra of Theorem `thm:B2`, Step 5
-/

namespace CollatzCritical.GapIdentity

/-- `G = 3^r - 2^K = 3^r (1 - e^{-H})` when `2^K = 3^r e^{-H}` and `H > 0`, so
`log G = r log 3 + log (1 - e^{-H})`. -/
theorem log_gap (r K : ℕ) (H : ℝ) (hH : 0 < H)
    (h2 : (2 : ℝ) ^ K = 3 ^ r * Real.exp (-H)) :
    Real.log ((3 : ℝ) ^ r - 2 ^ K) = r * Real.log 3 + Real.log (1 - Real.exp (-H)) := by
  have hpos : 0 < 1 - Real.exp (-H) := by
    have h0 : Real.exp (-H) < Real.exp 0 := Real.exp_lt_exp.mpr (by linarith)
    rw [Real.exp_zero] at h0
    linarith
  have h1 : (3 : ℝ) ^ r - 2 ^ K = 3 ^ r * (1 - Real.exp (-H)) := by
    rw [h2]; ring
  rw [h1, Real.log_mul (pow_ne_zero r (by norm_num : (3 : ℝ) ≠ 0)) hpos.ne', Real.log_pow]

/-- The escape observable `E = hK - log D = -H - L + log d`, where `hK = rg - H`,
`log G = rg + L`, `log D = log G - log d`. -/
theorem escape_identity (hK rg H L logd logG logD : ℝ) (hK' : hK = rg - H)
    (hG : logG = rg + L) (hD : logD = logG - logd) :
    hK - logD = -H - L + logd := by
  linarith

/-- Step 5 of Theorem `thm:B2`: from `log d < log(n/2) + H + S` the terms `±H` cancel. -/
theorem escape_upper_bound (H S L logd lnHalf : ℝ) (h : logd < lnHalf + H + S) :
    -H - L + logd < lnHalf + S - L := by
  linarith

end CollatzCritical.GapIdentity
