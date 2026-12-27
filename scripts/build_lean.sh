#!/usr/bin/env bash
# Build the Lean library module by module and write lean_report.txt (send this file back for review).
set -uo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
REPORT="$ROOT/lean_report.txt"
{
  echo "collatz-paper2-lean build report  $(date -u +%FT%TZ)"
  echo "lean-toolchain: $(cat lean-toolchain)"
  command -v lake >/dev/null 2>&1 && lake --version || echo "lake NOT FOUND (install elan: https://github.com/leanprover/elan)"
} > "$REPORT"
command -v lake >/dev/null 2>&1 || { cat "$REPORT"; exit 1; }

echo "== fetching the Mathlib cache" | tee -a "$REPORT"
lake exe cache get >> "$REPORT" 2>&1 || echo "cache get failed (continuing; build will be slow)" | tee -a "$REPORT"

MODULES="Displacement GapIdentity Tilt Selection Divisor Survivors Reduction"
echo "" >> "$REPORT"; echo "== per-module results" >> "$REPORT"
for m in $MODULES; do
  if lake build "CollatzCritical.$m" > "build_lean_$m.log" 2>&1; then
    echo "PASS  CollatzCritical.$m" | tee -a "$REPORT"
  else
    echo "FAIL  CollatzCritical.$m" | tee -a "$REPORT"
    grep -E "error|warning: declaration uses 'sorry'" "build_lean_$m.log" | head -n 40 >> "$REPORT"
  fi
done

echo "" >> "$REPORT"; echo "== full library" >> "$REPORT"
if lake build CollatzCritical > build_lean_all.log 2>&1; then echo "PASS  lake build CollatzCritical" | tee -a "$REPORT"
else echo "FAIL  lake build CollatzCritical" | tee -a "$REPORT"; grep -E "error" build_lean_all.log | head -n 40 >> "$REPORT"; fi

echo "" >> "$REPORT"; echo "== executable checks (CollatzCriticalTests)" >> "$REPORT"
if lake build CollatzCriticalTests > build_lean_tests.log 2>&1; then echo "PASS  CollatzCriticalTests" | tee -a "$REPORT"
else echo "FAIL  CollatzCriticalTests" | tee -a "$REPORT"; grep -E "error|guard" build_lean_tests.log | head -n 40 >> "$REPORT"; fi

echo "" >> "$REPORT"; echo "== axiom audit" >> "$REPORT"
lake env lean Audit.lean >> "$REPORT" 2>&1 || echo "audit failed (see above)" >> "$REPORT"
echo "== sorry scan" >> "$REPORT"
grep -rn "sorry" CollatzCritical CollatzCriticalTests.lean >> "$REPORT" || echo "no sorry" >> "$REPORT"

python3 scripts/make_index.py >> "$REPORT" 2>&1 || true
rm -f build_lean_*.log.tmp
echo "report written to lean_report.txt; logs: build_lean_*.log"
