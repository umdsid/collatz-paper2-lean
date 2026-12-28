# Computational reproducibility

All scripts live in `code/` and are run from that directory (`scripts/run_all.sh` does this for you). Requirements: Python 3 with `numpy`, `scipy`, `matplotlib`; a C++17 compiler (`g++` or Apple `clang++`; threads via the standard library, no OpenMP) for the sieve; `pdflatex` for the paper. Table and figure numbers refer to the compiled manuscript and may shift after edits.

| Output in the paper | Script | Time (rough) |
|---|---|---|
| Sparre Andersen identity vs dynamic programme, `Phi`, constants (Sec. 5) | `sparre_andersen.py` (writes `b_sa.npy`) | 1–2 min |
| Table 2 (survival prefactor fits) | `n1_survival.py` | 1–2 min |
| Figures 4–5 (prefactor, sieve ratio) | `figs.py` (after `sparre_andersen.py`) | 1 min |
| README figure | `reproducibility/make_readme_figure.py` | 1 min |
| Table 3 (conditioned Bessel moments) | `n2_bessel_check.py R CLIP A`, `n2_bessel.py` | heavy: R = 60000, ~2 GB RAM |
| Sieve to `2^34`, Table 4 | `gen_bj.py`, `sieve.cpp`, `analyze.py` | 3–10 min, 2 cores |
| Records of `sigma_c`, Table 5 | `records.cpp` | minutes |
| Guard thresholds `U*_r` (Remark 10.4) | `guard_check.py` | minutes |
| Exact modular DP, Table 6 | `n6_modular.py` | minutes |
| `log d_w` Monte Carlo, Table 7 | `n6_dtail.py [samples]` (paper: 60000) | minutes–hours |

One command for everything and a side-by-side report:

```sh
bash scripts/reproduce_tables.sh          # writes build/reproduction_report.txt
bash scripts/reproduce_tables.sh --mc     # also the 60000-sample Monte Carlo of Table 7 (long)
```

`data/sieve_34.csv`, `data/sieve_small.csv`: sieve output (`L,r,count`) used for the sieve figure and table; `data/n6_out.txt`: output of the Monte Carlo run used in the paper. Everything is deterministic except `n6_dtail.py` (fixed seed `12345`).

Bibliography check (needs internet): `python3 scripts/check_bibliography.py` compares every entry of `paper/references.tex` with Crossref and writes `build/bibliography_check.md`.
