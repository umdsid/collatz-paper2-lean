#!/usr/bin/env bash
# One command to rebuild the figures and the paper under this directory.
#   scripts/run_all.sh            figures from shipped data + paper           (minutes)
#   scripts/run_all.sh --full     also rerun sieve, records, Monte Carlo, modular DP, Bessel numerics
#   scripts/run_all.sh --bessel   also the conditioned Bessel numerics (R=60000: heavy, minutes, ~2 GB RAM)
#   scripts/run_all.sh --lean     also build the Lean library (needs elan/lake) and write lean_report.txt
# Logs go to build/.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FULL=0; LEAN=0; BESSEL=0
for a in "$@"; do case "$a" in --full) FULL=1;; --lean) LEAN=1;; --bessel) BESSEL=1;; *) echo "unknown option $a"; exit 2;; esac; done
mkdir -p "$ROOT/build"
python3 "$ROOT/scripts/check_env.py" | tee "$ROOT/build/environment.txt"

cd "$ROOT/code"
echo "== Sparre Andersen identity, prefactor, constants"
python3 sparre_andersen.py | tee "$ROOT/build/sparre_andersen.log"
echo "== N1 survival asymptotics"
python3 n1_survival.py | tee "$ROOT/build/n1_survival.log"
echo "== figures"
python3 figs.py | tee "$ROOT/build/figs.log"
python3 "$ROOT/reproducibility/make_readme_figure.py"

if [ "$FULL" = 1 ]; then
  echo "== sieve to 2^34 (writes build/sieve_34_new.csv; the shipped data/sieve_34.csv is not touched)"
  python3 gen_bj.py
  g++ -O3 -march=native -fopenmp -o "$ROOT/build/sieve" sieve.cpp
  g++ -O3 -march=native -fopenmp -o "$ROOT/build/records" records.cpp
  "$ROOT/build/sieve" 34 > "$ROOT/build/sieve_34_new.csv"
  python3 analyze.py "$ROOT/data/sieve_small.csv" "$ROOT/build/sieve_34_new.csv" | tee "$ROOT/build/sieve_analysis.log"
  "$ROOT/build/records" 31 | tee "$ROOT/build/records.log"
  echo "== guard thresholds"; python3 guard_check.py | tee "$ROOT/build/guard_check.log"
  echo "== log d_w Monte Carlo and exact modular DP"
  python3 n6_dtail.py 3000 | tee "$ROOT/build/n6_dtail.log"
  python3 n6_modular.py | tee "$ROOT/build/n6_modular.log"
fi
if [ "$BESSEL" = 1 ]; then
  echo "== conditioned Bessel numerics (heavy)"
  python3 n2_bessel_check.py 20000 1e250 80 | tee "$ROOT/build/n2_bessel_check_R20000.log"
  python3 n2_bessel.py | tee "$ROOT/build/n2_bessel.log"
fi

cd "$ROOT"
bash scripts/build_paper.sh
if [ "$LEAN" = 1 ]; then bash scripts/build_lean.sh; fi
echo "done. Output: build/"
