# Scope of paper 2

Status tags used in the manuscript: **[P]** proved from stated definitions and classical theorems; **[C]** proved conditionally on Hypothesis RL; **[N]** numerical; **[O]** open.

## Proved ([P])
* Walk dictionary, exact flow, composition, Markov structure of the conditioned law (Sec. 3).
* Zero-drift tilt, the identity `rho = e^{F(1)}`, and `Z_r(1,0) <= rho^r` for all `r` (Sec. 4).
* Sparre Andersen recursion `r Z_r = sum_j P(H_j>0) Z_{r-j}` (classical identity quoted from Feller/Spitzer) and the sharp asymptotics with oscillating prefactor `Phi` (Sec. 5). Inputs quoted, not reproved: the Sparre Andersen identity and Gnedenko's lattice local limit theorem.
* Explicit harmonic function `V(y) = y + E_y O` of the tilted killed walk; uniform exponential moment of the overshoot (Prop. 6.1).
* Exact logarithmic-denominator identity, sharpened escape inequality, escape condition for surviving orbits (Sec. 8; uses Matveev's bound through paper 1).
* Irrelevance of the translation term at the critical state (Prop. 9.1); divisor identity (Prop. 9.2); modular selection rule (Prop. 9.3).
* Reduction of Collatz to `sigma_c(n) <= A ln n` plus finite verification, with explicit first-failure thresholds; model Borel-Cantelli (Sec. 10).

## Conditional ([C])
* Convergence of the conditioned law to the Doob transform of the tilted walk by `V` along all `r`, and its Bessel-3 scaling: conditional on the ratio-limit hypothesis RL (Hyp. 6.2).

## Numerical ([N])
* Exact dynamic programmes to `r = 12000`; conditioned Bessel moments (`R = 20000, 40000, 60000`, extrapolation uncertified); integer sieve to `2^34`; records of `sigma_c`; Monte Carlo and exact modular DP for `log d_w`.

## Open ([O])
* RL itself; tightness of `log d_w` (Conj. 9.4); the derandomization gap from independent Haar starts to the integers `1, 3, 5, ...`.

## Non-claims
* The Collatz conjecture is **not** proved. No claim is made that a divergent orbit follows the critical law.
* No claim is made about the field-theoretic Polchinski equation; Sec. 3 concerns a lattice recursion with a zero-dimensional analogue.
* The walk representation of Collatz is classical (Terras, Everett, Lagarias-Weiss) and is not claimed as new.
