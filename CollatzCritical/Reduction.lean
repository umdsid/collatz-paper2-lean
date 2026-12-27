import Mathlib

/-!
# Abstract descent reduction (Proposition `prop:reduction`)

If every `n > N` has some iterate strictly below `n`, and `Reach` is pulled back along iterates,
and `Reach` holds on `{0, ..., N}`, then `Reach` holds everywhere.
-/

namespace CollatzCritical.Reduction

theorem descent_reduction (T : ℕ → ℕ) (Reach : ℕ → Prop) (N : ℕ)
    (hdesc : ∀ n, N < n → ∃ i, T^[i] n < n)
    (hstep : ∀ n i, Reach (T^[i] n) → Reach n)
    (hbase : ∀ n, n ≤ N → Reach n) : ∀ n, Reach n := by
  intro n
  refine Nat.strong_induction_on n ?_
  intro n ih
  by_cases hn : n ≤ N
  · exact hbase n hn
  · have hn' : N < n := not_le.mp hn
    obtain ⟨i, hi⟩ := hdesc n hn'
    exact hstep n i (ih _ hi)

/-- "Reaches `1`" is pulled back along iterates. -/
theorem reach_one_pullback (T : ℕ → ℕ) (n i : ℕ)
    (h : ∃ k, T^[k] (T^[i] n) = 1) : ∃ k, T^[k] n = 1 := by
  obtain ⟨k, hk⟩ := h
  refine ⟨k + i, ?_⟩
  rw [Function.iterate_add_apply]
  exact hk

/-- Collatz-shaped corollary: descent beyond `N` plus verification up to `N` gives convergence. -/
theorem reaches_one_of_descent (T : ℕ → ℕ) (N : ℕ)
    (hdesc : ∀ n, N < n → ∃ i, T^[i] n < n)
    (hbase : ∀ n, n ≤ N → ∃ k, T^[k] n = 1) : ∀ n, ∃ k, T^[k] n = 1 :=
  descent_reduction T (fun n => ∃ k, T^[k] n = 1) N hdesc
    (fun n i h => reach_one_pullback T n i h) hbase

end CollatzCritical.Reduction
