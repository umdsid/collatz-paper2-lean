# Theorem correspondence (paper 2)

Status: P proved · C conditional on RL · N numerical · O open · L Lean declaration (uncompiled until `lean_report.txt` says PASS).

| Manuscript | Statement | Status | Code | Lean |
|---|---|---|---|---|
| Prop. 3.1, Lem. 3.2 | walk dictionary, lattice structure | P | `code/n1_survival.py` | — |
| Prop. 3.3 | exact flow, composition | P | `code/n1_survival.py` | `Survivors.U`, `Survivors.Z`, `U_nonneg` |
| Thm. 3.5 | Markov structure of `mu_r` | P | `code/n2_bessel.py` | — |
| Ex. 3.6 | `Z_0..Z_8` | P/N | — | `CollatzCriticalTests` (`#guard`) |
| Prop. 4.1 | tilt identity, `rho = e^{F(1)}`, `Z_r <= rho^r` | P | `code/sparre_andersen.py` | `Tilt.two_rpow_one_add_thetaStar`, `Tilt.rho_identity_concrete`, `Tilt.geometric_pmf_sum` |
| Lem. 4.2 | terminal-lattice decomposition | P | — | — |
| Thm. 5.1 | Sparre Andersen identity | classical (quoted) | `code/sparre_andersen.py` (numerical check) | — (recursion checked in `CollatzCriticalTests`, r ≤ 8) |
| Lem. 5.3 | asymptotics of `c_r` | P | `code/sparre_andersen.py` | — |
| Thm. 5.4, Cor. 5.5 | prefactor `Phi`, shape | P | `code/sparre_andersen.py`, `code/figs.py` | — |
| Prop. 6.1 | overshoot, harmonic function `V` | P | — | — |
| Hyp. 6.2 | ratio limit RL | O | `code/n2_bessel.py` (evidence) | — |
| Thm. 6.3 | critical state | C | `code/n2_bessel.py` | — |
| Sec. 7 | numerics N1–N4 | N | `code/` (see `reproducibility/README.md`) | — |
| Prop. 8.1 | logarithmic denominator | P | — | `GapIdentity.log_gap`, `GapIdentity.escape_identity` |
| Thm. 8.2 | sharpened escape inequality | P | — | `Displacement.displacement_dvd`, `Displacement.two_mul_le_of_dvd`, `Displacement.escape_divisor_bound`, `GapIdentity.escape_upper_bound` |
| Cor. 8.3 | escape condition on surviving orbits | P | — | — |
| Prop. 9.1 | translation term irrelevant | P | — | — |
| Prop. 9.2 | divisor identity | P | `code/n6_modular.py` | `Divisor.expectation_log_divisor`, `Divisor.log_eq_sum_vonMangoldt` |
| Prop. 9.3, Ex. 9.4 | selection rule, `m = 7` | P | `code/n6_modular.py` | `Selection.not_seven_dvd_gap` |
| Conj. 9.5 | tightness of `log d_w` | O (N support) | `code/n6_dtail.py`, `code/n6_modular.py` | — |
| Lem. 10.1, Prop. 10.3 | first failure forces descent; reduction | P | `code/guard_check.py` | `Reduction.reaches_one_of_descent` (abstract part only) |
| Prop. 10.5 | model Borel–Cantelli | P | — | — |
| Sec. 10 | derandomization gap | O | `code/sieve.cpp`, `code/analyze.py` | — |

Theorem numbers follow the compiled manuscript (`paper/main.pdf`); if the numbering drifts after edits, regenerate this table from `paper/main.aux`.
