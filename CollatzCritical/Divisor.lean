import Mathlib

/-!
# Divisor identity (Proposition `prop:C2id`, Step 1)

For a finite family of words with weights `p` and positive integers `d w`,
`∑ p w * log (d w) = ∑_m Λ(m) * (total weight of the words with m ∣ d w)`,
by `log n = ∑_{m ∣ n} Λ(m)`.  The modulus set `M` only needs to contain all divisors of all `d w`.
-/

namespace CollatzCritical.Divisor

theorem log_eq_sum_vonMangoldt (n : ℕ) :
    Real.log n = ∑ m ∈ n.divisors, ArithmeticFunction.vonMangoldt m :=
  (ArithmeticFunction.vonMangoldt_sum).symm

theorem expectation_log_divisor {ι : Type*} (W : Finset ι) (M : Finset ℕ) (p : ι → ℝ)
    (d : ι → ℕ) (hd : ∀ w ∈ W, d w ≠ 0 ∧ ∀ m, m ∣ d w → m ∈ M) :
    ∑ w ∈ W, p w * Real.log (d w) =
      ∑ m ∈ M, ArithmeticFunction.vonMangoldt m * ∑ w ∈ W.filter (fun w => m ∣ d w), p w := by
  have key : ∀ w ∈ W, p w * Real.log (d w) =
      ∑ m ∈ M, (if m ∣ d w then p w * ArithmeticFunction.vonMangoldt m else 0) := by
    intro w hw
    obtain ⟨h0, hM⟩ := hd w hw
    rw [← ArithmeticFunction.vonMangoldt_sum, Finset.mul_sum, ← Finset.sum_filter]
    refine Finset.sum_congr ?_ (fun _ _ => rfl)
    ext m
    simp only [Nat.mem_divisors, Finset.mem_filter]
    constructor
    · rintro ⟨hm, _⟩
      exact ⟨hM m hm, hm⟩
    · rintro ⟨_, hm⟩
      exact ⟨hm, h0⟩
  rw [Finset.sum_congr rfl key, Finset.sum_comm]
  refine Finset.sum_congr rfl (fun m _ => ?_)
  rw [← Finset.sum_filter, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun w _ => ?_)
  ring

/-- `m ∣ gcd G C ↔ m ∣ G ∧ m ∣ C`: the equivalence used in Step 2 of Proposition `prop:C2id`. -/
theorem dvd_gcd_iff' (m G C : ℕ) : m ∣ Nat.gcd G C ↔ m ∣ G ∧ m ∣ C := Nat.dvd_gcd_iff

end CollatzCritical.Divisor
