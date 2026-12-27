import Mathlib

/-!
# The zero-drift tilt (Proposition `prop:tilt`)

We define `κ = log 3 / log 2` and the tilt `θ* = (log κ - log (κ - 1)) / log 2 - 1`
(which equals `logb 2 (κ / (κ - 1)) - 1`), and prove

* `2 ^ (1 + θ*) = κ / (κ - 1)`,
* `(κ - 1) exp (θ* log 3) = exp (κ log κ - (κ - 1) log (κ - 1) - log 3)`, i.e. `ρ = e^{F(1)}`,
* the normalization of a geometric law with ratio `(κ - 1) / κ`.
-/

namespace CollatzCritical.Tilt

noncomputable def kappa : ℝ := Real.log 3 / Real.log 2

lemma log_two_pos : 0 < Real.log 2 := Real.log_pos (by norm_num)

lemma kappa_gt_one : 1 < kappa := by
  unfold kappa
  rw [one_lt_div log_two_pos]
  exact Real.log_lt_log (by norm_num) (by norm_num)

noncomputable def thetaStar : ℝ := (Real.log kappa - Real.log (kappa - 1)) / Real.log 2 - 1

lemma thetaStar_mul_log_two :
    thetaStar * Real.log 2 = Real.log kappa - Real.log (kappa - 1) - Real.log 2 := by
  have hL : Real.log 2 ≠ 0 := log_two_pos.ne'
  have h : (Real.log kappa - Real.log (kappa - 1)) / Real.log 2 * Real.log 2
      = Real.log kappa - Real.log (kappa - 1) := by
    field_simp
  unfold thetaStar
  calc ((Real.log kappa - Real.log (kappa - 1)) / Real.log 2 - 1) * Real.log 2
      = (Real.log kappa - Real.log (kappa - 1)) / Real.log 2 * Real.log 2 - Real.log 2 := by ring
    _ = Real.log kappa - Real.log (kappa - 1) - Real.log 2 := by rw [h]

lemma thetaStar_eq_logb : thetaStar = Real.logb 2 (kappa / (kappa - 1)) - 1 := by
  have h0 : kappa ≠ 0 := (lt_trans zero_lt_one kappa_gt_one).ne'
  have h1 : kappa - 1 ≠ 0 := (sub_pos.2 kappa_gt_one).ne'
  unfold thetaStar
  rw [Real.logb, Real.log_div h0 h1]

/-- Part (1) of the tilt proposition: `2^{1+θ*} = κ/(κ-1)`. -/
theorem two_rpow_one_add_thetaStar : (2 : ℝ) ^ (1 + thetaStar) = kappa / (kappa - 1) := by
  have hk := kappa_gt_one
  have hpos : 0 < kappa / (kappa - 1) := div_pos (lt_trans zero_lt_one hk) (by linarith)
  have h : 1 + thetaStar = Real.logb 2 (kappa / (kappa - 1)) := by
    rw [thetaStar_eq_logb]; ring
  rw [h]
  exact Real.rpow_logb (by norm_num) (by norm_num) hpos

/-- Abstract form of `ρ = (κ-1) e^{θ* g} = e^{s(κ) - g}` with `g = κ L`. -/
theorem rho_identity (κ L θ : ℝ) (hκ : 1 < κ)
    (hθ : θ * L = Real.log κ - Real.log (κ - 1) - L) :
    (κ - 1) * Real.exp (θ * (κ * L)) =
      Real.exp (κ * Real.log κ - (κ - 1) * Real.log (κ - 1) - κ * L) := by
  have hk1 : 0 < κ - 1 := by linarith
  have h : θ * (κ * L) = κ * (Real.log κ - Real.log (κ - 1) - L) := by
    rw [← hθ]; ring
  calc (κ - 1) * Real.exp (θ * (κ * L))
      = Real.exp (Real.log (κ - 1)) * Real.exp (θ * (κ * L)) := by rw [Real.exp_log hk1]
    _ = Real.exp (Real.log (κ - 1) + θ * (κ * L)) := (Real.exp_add _ _).symm
    _ = Real.exp (κ * Real.log κ - (κ - 1) * Real.log (κ - 1) - κ * L) := by
      congr 1
      rw [h]
      ring

/-- Part (2) of the tilt proposition with `g = log 3`. -/
theorem rho_identity_concrete :
    (kappa - 1) * Real.exp (thetaStar * Real.log 3) =
      Real.exp (kappa * Real.log kappa - (kappa - 1) * Real.log (kappa - 1) - Real.log 3) := by
  have hL : Real.log 2 ≠ 0 := log_two_pos.ne'
  have hg : Real.log 3 = kappa * Real.log 2 := by
    unfold kappa
    field_simp
  have h := rho_identity kappa (Real.log 2) thetaStar kappa_gt_one thetaStar_mul_log_two
  rw [← hg] at h
  exact h

/-- The ratio `q = (κ - 1)/κ` of the tilted geometric law lies in `[0, 1)`. -/
theorem tilted_ratio_mem : 0 ≤ (kappa - 1) / kappa ∧ (kappa - 1) / kappa < 1 := by
  have hk := kappa_gt_one
  have hpos : 0 < kappa := lt_trans zero_lt_one hk
  constructor
  · exact div_nonneg (by linarith) hpos.le
  · rw [div_lt_one hpos]
    linarith

/-- Normalization of a geometric law on `{0,1,2,...}`; the Collatz valuations are `1 +` such a variable. -/
theorem geometric_pmf_sum (q : ℝ) (h0 : 0 ≤ q) (h1 : q < 1) :
    ∑' k : ℕ, (1 - q) * q ^ k = 1 := by
  rw [tsum_mul_left, tsum_geometric_of_lt_one h0 h1]
  exact mul_inv_cancel₀ (sub_pos.2 h1).ne'

end CollatzCritical.Tilt
