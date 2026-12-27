import Mathlib

/-!
# Displacement lemmas (Theorem `thm:B2`, Steps 3-4 of the paper)

Let `x_r = (A n + C) / B` be the image of `n` under an odd-to-odd Collatz block, so that
`B * x_r = A * n + C`.  Any common divisor `d` of `C` and `A - B` that is coprime to `B`
divides the displacement `x_r - n`; if `d` is odd and `x_r - n` is even and positive, then
`2 d ≤ x_r - n`.
-/

namespace CollatzCritical.Displacement

/-- An odd number dividing `2 k` divides `k` (Bezout: `k = d k - t (2 k)` for `d = 2 t + 1`). -/
theorem dvd_of_dvd_two_mul (d k : ℤ) (hd : Odd d) (h : d ∣ 2 * k) : d ∣ k := by
  obtain ⟨t, ht⟩ := hd
  have h1 : d ∣ d * k - t * (2 * k) :=
    dvd_sub (dvd_mul_right d k) (dvd_mul_of_dvd_right h t)
  have h2 : d * k - t * (2 * k) = k := by rw [ht]; ring
  rwa [h2] at h1

/-- Step 3: `d ∣ C`, `d ∣ A - B`, `gcd(d, B) = 1` and `B y = A n + C` give `d ∣ y - n`. -/
theorem displacement_dvd (A B C n y d : ℤ) (hy : B * y = A * n + C)
    (hd1 : d ∣ A - B) (hd2 : d ∣ C) (hcop : IsCoprime d B) : d ∣ y - n := by
  have h1 : B * (y - n) = C + (A - B) * n := by linear_combination hy
  have h2 : d ∣ B * (y - n) := by
    rw [h1]
    exact dvd_add hd2 (dvd_mul_of_dvd_left hd1 n)
  obtain ⟨u, v, huv⟩ := hcop
  have h3 : y - n = d * (u * (y - n)) + v * (B * (y - n)) := by
    linear_combination (-(y - n)) * huv
  rw [h3]
  exact dvd_add (dvd_mul_right d _) (dvd_mul_of_dvd_right h2 v)

/-- An odd integer is coprime to every power of `2`. -/
theorem isCoprime_two_pow (d : ℤ) (hd : Odd d) (K : ℕ) : IsCoprime d ((2 : ℤ) ^ K) := by
  obtain ⟨t, ht⟩ := hd
  have h2 : IsCoprime d (2 : ℤ) := ⟨1, -t, by rw [ht]; ring⟩
  exact h2.pow_right

/-- Step 4: an odd divisor of a positive even difference of odd numbers is at most half of it. -/
theorem two_mul_le_of_dvd (d x n : ℤ) (hd : Odd d) (hx : Odd x) (hn : Odd n)
    (hlt : n < x) (hdv : d ∣ x - n) : 2 * d ≤ x - n := by
  obtain ⟨a, ha⟩ := hx
  obtain ⟨b, hb⟩ := hn
  have hk : x - n = 2 * (a - b) := by omega
  rw [hk] at hdv ⊢
  have h1 : d ∣ a - b := dvd_of_dvd_two_mul d (a - b) hd hdv
  have hpos : 0 < a - b := by omega
  have h2 : d ≤ a - b := Int.le_of_dvd hpos h1
  omega

/-- Combination of Steps 3 and 4 for a block with `B = 2^K`. -/
theorem escape_divisor_bound (K : ℕ) (A C n x d : ℤ) (hx : Odd x) (hn : Odd n) (hd : Odd d)
    (hlt : n < x) (hblock : (2 : ℤ) ^ K * x = A * n + C)
    (hd1 : d ∣ A - 2 ^ K) (hd2 : d ∣ C) : 2 * d ≤ x - n :=
  two_mul_le_of_dvd d x n hd hx hn hlt
    (displacement_dvd A (2 ^ K) C n x d hblock hd1 hd2 (isCoprime_two_pow d hd K))

end CollatzCritical.Displacement
