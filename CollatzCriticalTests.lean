import CollatzCritical

/-!
Executable checks (not imported by the library, so a failure here cannot break `lake build`).
Run with `lake build CollatzCriticalTests`.
-/

open CollatzCritical.Survivors

-- Example `ex:small`: the exact values Z_0, ..., Z_8.
#guard Z 0 == 1
#guard Z 1 == 1 / 2
#guard Z 2 == 3 / 8
#guard Z 3 == 1 / 4
#guard Z 4 == 13 / 64
#guard Z 5 == 19 / 128
#guard Z 6 == 1 / 8
#guard Z 7 == 113 / 1024
#guard Z 8 == 367 / 4096

/-- `P(H_j > 0) = P(K_j ≤ ⌊jκ⌋)` via the negative-binomial law, with the integer test `2^K ≤ 3^j`. -/
def PH (j : ℕ) : ℚ :=
  ∑ K ∈ Finset.Icc j (2 * j),
    (Nat.choose (K - 1) (j - 1) : ℚ) * (1 / 2) ^ K * (if 2 ^ K ≤ 3 ^ j then 1 else 0)

#guard PH 1 == 1 / 2
#guard PH 2 == 1 / 2
#guard PH 3 == 5 / 16

-- The Sparre Andersen recursion r Z_r = ∑_{j=1}^r P(H_j > 0) Z_{r-j}, checked independently for r ≤ 8.
#guard (List.range 9).all (fun r => (r : ℚ) * Z r == ∑ j ∈ Finset.Icc 1 r, PH j * Z (r - j))
