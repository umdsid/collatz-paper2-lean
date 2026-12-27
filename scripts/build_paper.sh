#!/usr/bin/env bash
# Build paper/main.pdf (three pdflatex passes; the bibliography is an in-file thebibliography).
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$ROOT/build"
cd "$ROOT/paper"
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex > "$ROOT/build/pdflatex_pass$pass.log" || {
    echo "pdflatex failed on pass $pass; last lines of the log:"; tail -n 30 "$ROOT/build/pdflatex_pass$pass.log"; exit 1; }
done
cp main.pdf "$ROOT/build/Collatz_Paper2_critical_state.pdf"
echo "undefined references / citations (should be empty):"
grep -E "undefined|Citation .* undefined|Reference .* undefined" "$ROOT/build/pdflatex_pass3.log" || echo "  none"
echo "paper written to build/Collatz_Paper2_critical_state.pdf"
