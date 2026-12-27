import Mathlib

/-!
# The exact flow (Proposition `prop:flow`) over `ℚ`, with an integer-only survival test

`U n j K` is the survival probability for `n` more steps of the walk at height
`H = j * log 3 - K * log 2 ≥ 0`.  A step `a` is admissible iff `2^(K+a) ≤ 3^(j+1)`
(equivalently `H + log 3 - a * log 2 ≥ 0`); since `K + a ≤ (j+1) * κ < 2 (j+1)`, the sum over
`a` can be cut off at `a ≤ 2 (j+1)` without changing its value.
`Z r = U r 0 0` is `Z_r(1,0)`.
-/

namespace CollatzCritical.Survivors

open Finset

def U : ℕ → ℕ → ℕ → ℚ
  | 0, _, _ => 1
  | n + 1, j, K =>
    ∑ a ∈ Icc 1 (2 * (j + 1)),
      (1 / 2 : ℚ) ^ a * (if 2 ^ (K + a) ≤ 3 ^ (j + 1) then U n (j + 1) (K + a) else 0)

def Z (r : ℕ) : ℚ := U r 0 0

theorem Z_zero : Z 0 = 1 := by simp [Z, U]

theorem U_nonneg : ∀ (n j K : ℕ), 0 ≤ U n j K
  | 0, j, K => by simp [U]
  | n + 1, j, K => by
    simp only [U]
    refine Finset.sum_nonneg (fun a _ => ?_)
    refine mul_nonneg (by positivity) ?_
    split_ifs
    · exact U_nonneg n (j + 1) (K + a)
    · exact le_refl 0

theorem Z_nonneg (r : ℕ) : 0 ≤ Z r := U_nonneg r 0 0

end CollatzCritical.Survivors
