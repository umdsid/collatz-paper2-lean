# Computational reproducibility

All scripts live in `code/` and are run from that directory (`scripts/run_all.sh` does this for you). Requirements: Python 3 with `numpy`, `scipy`, `matplotlib`; `g++` with OpenMP for the sieve; `pdflatex` for the paper.

| Output in the paper | Script | Time (rough) |
|---|---|---|
| Sparre Andersen identity vs dynamic programme, `Phi`, constants (Sec. 5) | `sparre_andersen.py` (writes `b_sa.npy`) | 1–2 min |
| Table 4 (N1 survival prefactor fits) | `n1_survival.py` | 1–2 min |
| Figures 1–2 (prefactor, sieve ratio) | `figs.py` (after `sparre_andersen.py`) | 1 min |
| README figure | `reproducibility/make_readme_figure.py` | 1 min |
| Sieve to `2^34`, Table 5 | `gen_bj.py`, `sieve.cpp`, `analyze.py` | 3–10 min, 2 cores |
| Records of `sigma_c`, Table 6 | `records.cpp` | minutes |
| Guard thresholds `U*_r` (Remark 10.4) | `guard_check.py` | minutes |
| `log d_w` Monte Carlo, Table 8 | `n6_dtail.py [samples]` (paper: 60000) | minutes–hours |
| Exact modular DP, Table 7 | `n6_modular.py` | minutes |
| Conditioned Bessel moments, Table 3 | `n2_bessel_check.py R CLIP A`, `n2_bessel.py` | heavy: R = 60000, ~2 GB RAM |

`data/sieve_34.csv`, `data/sieve_small.csv`: sieve output (`L,r,count`) used for the sieve figure and table; `data/n6_out.txt`: output of the Monte Carlo run used in the paper. Table numbers above refer to the compiled manuscript and may shift after edits.

Everything is deterministic except `n6_dtail.py` (fixed seed `12345`).
