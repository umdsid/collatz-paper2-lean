# An exact renormalization flow for Collatz survivor histories

**Siddharth Sharma** · Arithmetic dynamics, probability and statistical mechanics

*The critical state of the Collatz survivor ensemble and its arithmetic perturbations.* Companion to [*A denominator-weighted thermodynamic formalism for the Collatz map*](https://arxiv.org/abs/2612.19161) ([Lean 4 appendix of paper 1](https://github.com/umdsid/collatz-paper1-lean)).

![The exact survival prefactor against the Sparre Andersen prediction](reproducibility/prefactor-overview.svg)

## Central result: from a pressure to a state

For a valuation word $`w=(a_1,\ldots,a_r)`$ put $`K_j=a_1+\dots+a_j`$ and $`H_j=j\log3-K_j\log2`$. At unit inverse temperature and no denominator tilt, the survivor ensemble of paper 1 is

```math
Z_r(1,0)=\sum_{w:\,H_j\ge0\ (j\le r)}2^{-K(w)}=\mathbb P\big(S_1\ge0,\dots,S_r\ge0\big),
```

where $`S_n=\sum_{i\le n}(\log3-a_i\log2)`$ and the $`a_i`$ are i.i.d. with $`\mathbb P(a=k)=2^{-k}`$: **a random walk with geometric steps, killed on entering the negative half-line.** Paper 1 computes the exponential rate of $`Z_r`$. This paper describes the *state* and the *sharp asymptotics*:

1. **Exact flow and Markov structure.** $`U_{n+1}(y)=\sum_{a\ge1}2^{-a}\mathbf 1\{y+\log3-a\log2\ge0\}\,U_n(y+\log3-a\log2)`$. In Hopf–Cole variables $`V=-\log U`$ this is a lattice, zero-dimensional analogue of Polchinski's equation, and the conditioned history law is an exact Markov chain with kernel $`U_{r-j-1}(y')/U_{r-j}(y)`$ (Theorem 3.5).
2. **The zero-drift tilt is paper 1's fluid phase.** With $`\kappa=\log3/\log2`$ and $`\theta_*=\log_2\frac{\kappa}{\kappa-1}-1\approx0.43803`$, the tilted valuations are geometric with mean $`\kappa`$, the tilted step is centered with variance $`\sigma^2=\log3\log\tfrac32`$, and

   ```math
   \rho=(\kappa-1)e^{\theta_*\log 3}=e^{F(1)}=e^{s(\kappa)-\log3}\approx0.946505,\qquad Z_r(1,0)\le\rho^{\,r}\ \text{ for every } r
   ```

(Proposition 4.1).
3. **Sharp survival asymptotics (unconditional).** By the Sparre Andersen identity,

   ```math
   r^{3/2}\rho^{-r}Z_r(1,0)-\Phi(\{r\kappa\})\longrightarrow0,\qquad \Phi(u)=\sum_{m\ge0}b_m\,A(\{u-m\kappa\}),
   ```

with explicit $`A(u)=\frac{\log2}{\sigma\sqrt{2\pi}}\frac{e^{-\theta_*\log2\cdot u}}{1-e^{-\theta_*\log2}}`$ and $`b_m=\rho^{-m}Z_m`$. The prefactor is **not a constant**: it is a superposition of rotated sawtooth functions with a dense set of discontinuities, because $`\kappa`$ is irrational (Theorem 5.4, Corollary 5.5). The exact recursion $`r\,Z_r=\sum_{j=1}^r\mathbb P(H_j>0)Z_{r-j}`$ is checked to relative error $`4\times10^{-13}`$ up to $`r=12\,000`$.
4. **Critical state.** The harmonic function of the killed walk is explicit, $`V(y)=y+\mathbb E_yO`$ with $`\log2\,(\kappa-1)<\mathbb E_yO\le\kappa\log2`$ (memorylessness of the geometric law). Under a ratio-limit hypothesis (RL), the conditioned law converges along all $`r`$ to the Doob transform of the centered walk by $`V`$, with Bessel-3 scaling (Theorem 6.3). *RL is the only conditional input and is stated explicitly.*
5. **Arithmetic perturbation.** $`E_w=h K_r-\log D_w=-H_r-\log(1-e^{-H_r})+\log d_w`$ exactly; the translation term is irrelevant at the critical state (unconditional), the escape condition of paper 1 is marginal, and the only arithmetic input is the common divisor $`d_w=\gcd(G_w,C_w)`$, which obeys an exact **modular selection rule** (for odd $`r`$, $`7\nmid 3^r-2^K`$ for every $`K`$; the rule is verified by exact modular dynamic programmes).

## What this does *not* do

The paper **does not prove the Collatz conjecture** and should not be read as a step towards a proof unless a missing *derandomization* is supplied. The statement $`\sigma_c(n)\le A\ln n`$ for integers would, together with finite verification, imply Collatz (Proposition 10.3, with explicit thresholds); its model analogue for independent Haar-random starts is a two-line Borel–Cantelli argument (valid for $`A>1/|F(1)|\approx18.19`$); the passage from the model to the integers is the open gap. The tightness of $`\log d_w`$ is a conjecture supported by exact numerics. The Lean library formalizes only the elementary algebraic components (below).

## Read and verify

* The manuscript source is in [`paper/`](paper/); [`THEOREM_CORRESPONDENCE.md`](THEOREM_CORRESPONDENCE.md) maps every numbered statement to code and Lean declarations, with its status (proved / conditional / numerical / open); [`PAPER2_SCOPE.md`](PAPER2_SCOPE.md) states the non-claims in detail.
* Figures, tables and the paper rebuild with one command (needs Python with numpy, scipy, matplotlib, and a LaTeX installation): `scripts/run_all.sh`. Options: `--full` (also the integer sieve to $`2^{34}`$ and the Monte Carlo/modular programmes), `--bessel` (heavy), `--lean`. See [`reproducibility/README.md`](reproducibility/README.md).
* Lean 4 (same toolchain and Mathlib revision as paper 1):

```sh
git clone https://github.com/umdsid/collatz-paper2-lean.git
cd collatz-paper2-lean
lake exe cache get
bash scripts/build_lean.sh        # builds module by module, writes lean_report.txt
```

Policy as in paper 1: external classical inputs enter as explicit hypotheses, never as axioms; no `sorry`. **Verified locally** with Lean v4.34.0 and the Mathlib revision of paper 1: all seven modules and the executable checks build, there is no `sorry`, and the declarations depend only on `propext`, `Classical.choice` and `Quot.sound` (see [`LEAN_BUILD_REPORT.txt`](LEAN_BUILD_REPORT.txt)). Not formalized: the Sparre Andersen identity, local limit theorems, the invariance principle, RL.

Software is distributed under the [MIT license](LICENSE). Please cite the accompanying manuscript when using this work.
