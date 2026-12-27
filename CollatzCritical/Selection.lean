import Mathlib

/-!
# Selection rule, modulus 7 (Proposition `prop:selection`, Example `ex:mod7`)

For odd `r` and every `K`, `7 ∤ 3^r - 2^K`: the powers of `3` with odd exponent are
`3, 6, 5 (mod 7)` while the powers of `2` are `1, 2, 4 (mod 7)`.
-/

namespace CollatzCritical.Selection

theorem three_pow_odd_mod_seven (t : ℕ) :
    3 ^ (2 * t + 1) % 7 = 3 ∨ 3 ^ (2 * t + 1) % 7 = 5 ∨ 3 ^ (2 * t + 1) % 7 = 6 := by
  induction t with
  | zero => norm_num
  | succ n ih =>
    have h : 3 ^ (2 * (n + 1) + 1) = 3 ^ (2 * n + 1) * 9 := by ring
    rw [h, Nat.mul_mod]
    rcases ih with h1 | h1 | h1 <;> rw [h1] <;> norm_num

theorem two_pow_mod_seven (K : ℕ) :
    2 ^ K % 7 = 1 ∨ 2 ^ K % 7 = 2 ∨ 2 ^ K % 7 = 4 := by
  induction K with
  | zero => norm_num
  | succ n ih =>
    have h : 2 ^ (n + 1) = 2 ^ n * 2 := by ring
    rw [h, Nat.mul_mod]
    rcases ih with h1 | h1 | h1 <;> rw [h1] <;> norm_num

theorem seven_not_modEq (t K : ℕ) : ¬ (3 ^ (2 * t + 1) ≡ 2 ^ K [MOD 7]) := by
  intro h
  have h3 := three_pow_odd_mod_seven t
  have h2 := two_pow_mod_seven K
  unfold Nat.ModEq at h
  generalize 3 ^ (2 * t + 1) = a at h h3
  generalize 2 ^ K = b at h h2
  omega

/-- `7` never divides `3^r - 2^K` for odd `r = 2 t + 1`. -/
theorem not_seven_dvd_gap (t K : ℕ) : ¬ ((7 : ℤ) ∣ (3 : ℤ) ^ (2 * t + 1) - (2 : ℤ) ^ K) := by
  intro h
  have h' : ((7 : ℕ) : ℤ) ∣ ((2 ^ K : ℕ) : ℤ) - ((3 ^ (2 * t + 1) : ℕ) : ℤ) := by
    push_cast
    exact (dvd_sub_comm).1 h
  exact seven_not_modEq t K ((Nat.modEq_iff_dvd).2 h')

end CollatzCritical.Selection
