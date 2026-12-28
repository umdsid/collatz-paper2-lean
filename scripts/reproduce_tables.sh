#!/usr/bin/env bash
# Rerun the programs behind the numerical tables and collect everything for comparison.
#   bash scripts/reproduce_tables.sh            full sieve + records + modular DP + Bessel + fast Monte Carlo
#   bash scripts/reproduce_tables.sh --skip-base  rerun only the heavy part (the quick steps are already in build/)
#   bash scripts/reproduce_tables.sh --mc       additionally the 60000-sample Monte Carlo of Table 7 (long)
# Result: build/reproduction_report.txt  (send this file back, or read it next to the paper)
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MC=0; SB=""; for a in "$@"; do case "$a" in --mc) MC=1;; --skip-base) SB="--skip-base";; *) echo "unknown option $a"; exit 2;; esac; done
cd "$ROOT"
start=$(date +%s)
bash scripts/run_all.sh --full --bessel $SB
echo "run_all finished with status $?"
if [ "$MC" = 1 ]; then
  echo "== Monte Carlo for log d_w with 60000 samples per length (long)"
  (cd code && python3 n6_dtail.py 60000 | tee "$ROOT/build/n6_dtail_60000.log") || echo "!! the 60000-sample Monte Carlo failed"
fi
python3 code/collect_report.py
echo "total time: $(( $(date +%s) - start )) s"
