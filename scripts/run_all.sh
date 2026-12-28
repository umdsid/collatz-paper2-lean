#!/usr/bin/env bash
# One command to rebuild the figures and the paper under this directory.
#   scripts/run_all.sh            figures from shipped data + paper           (minutes)
#   scripts/run_all.sh --full     also rerun sieve, records, Monte Carlo, modular DP, Bessel numerics
#   scripts/run_all.sh --bessel   also the conditioned Bessel numerics (R=60000: heavy, minutes, ~2 GB RAM)
#   scripts/run_all.sh --skip-base  skip the quick Sparre Andersen / survival / figure steps (use with --full to rerun only the heavy part)
#   scripts/run_all.sh --lean     also build the Lean library (needs elan/lake) and write lean_report.txt
# Logs go to build/.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
FULL=0; LEAN=0; BESSEL=0; SKIPBASE=0
for a in "$@"; do case "$a" in --full) FULL=1;; --lean) LEAN=1;; --bessel) BESSEL=1;; --skip-base) SKIPBASE=1;; *) echo "unknown option $a"; exit 2;; esac; done
mkdir -p "$ROOT/build"
FAILED=""
# step NAME CMD... : run a command, record a failure and carry on instead of stopping the whole run
step() { local name="$1"; shift; if "$@"; then :; else echo "!! step failed: $name"; FAILED="$FAILED $name"; fi; }
python3 "$ROOT/scripts/check_env.py" | tee "$ROOT/build/environment.txt"

cd "$ROOT/code"
if [ "$SKIPBASE" = 0 ]; then
echo "== Sparre Andersen identity, prefactor, constants"
python3 sparre_andersen.py | tee "$ROOT/build/sparre_andersen.log"
echo "== N1 survival asymptotics"
python3 n1_survival.py | tee "$ROOT/build/n1_survival.log"
echo "== figures"
python3 figs.py | tee "$ROOT/build/figs.log"
python3 "$ROOT/reproducibility/make_readme_figure.py"
fi

# compile a C++ program with threads (std::thread; no OpenMP needed); try tuned flags first, then plain -O3
cxx_build() { local src="$1" out="$2"
  g++ -O3 -march=native -std=c++17 -pthread -o "$out" "$src" 2>/dev/null \
  || g++ -O3 -mcpu=native -std=c++17 -pthread -o "$out" "$src" 2>/dev/null \
  || g++ -O3 -std=c++17 -pthread -o "$out" "$src"; }

if [ "$FULL" = 1 ]; then
  echo "== sieve to 2^34 (writes build/sieve_34_new.csv; the shipped data/sieve_34.csv is not touched)"
  step gen_bj python3 gen_bj.py
  step build_sieve cxx_build sieve.cpp "$ROOT/build/sieve"
  step build_records cxx_build records.cpp "$ROOT/build/records"
  if [ -x "$ROOT/build/sieve" ]; then
    step sieve bash -c '"$0" 34 > "$1"' "$ROOT/build/sieve" "$ROOT/build/sieve_34_new.csv"
    step analyze bash -c 'python3 analyze.py "$0" "$1" | tee "$2"' "$ROOT/data/sieve_small.csv" "$ROOT/build/sieve_34_new.csv" "$ROOT/build/sieve_analysis.log"
  fi
  if [ -x "$ROOT/build/records" ]; then
    step records bash -c '"$0" 31 | tee "$1"' "$ROOT/build/records" "$ROOT/build/records.log"
  fi
  echo "== guard thresholds"; step guard bash -c 'python3 guard_check.py | tee "$0"' "$ROOT/build/guard_check.log"
  echo "== log d_w Monte Carlo and exact modular DP"
  step dtail bash -c 'python3 n6_dtail.py 3000 | tee "$0"' "$ROOT/build/n6_dtail.log"
  step modular bash -c 'python3 n6_modular.py | tee "$0"' "$ROOT/build/n6_modular.log"
fi
if [ "$BESSEL" = 1 ]; then
  echo "== conditioned Bessel numerics (heavy)"
  step bessel_check bash -c 'python3 n2_bessel_check.py 20000 1e250 80 | tee "$0"' "$ROOT/build/n2_bessel_check_R20000.log"
  step bessel bash -c 'python3 n2_bessel.py | tee "$0"' "$ROOT/build/n2_bessel.log"
fi

cd "$ROOT"
if [ "$SKIPBASE" = 0 ]; then bash scripts/build_paper.sh; fi
if [ "$LEAN" = 1 ]; then bash scripts/build_lean.sh; fi
if [ -n "$FAILED" ]; then echo "finished with failed steps:$FAILED"; else echo "done. Output: build/"; fi
