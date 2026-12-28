#!/usr/bin/env python3
"""Collect the logs of a full run next to the table sources of the paper.

Writes build/reproduction_report.txt: for every program the log of the run, followed by the
tables of the manuscript (as typeset sources) so that the new and the published numbers can
be compared side by side.  Run from anywhere:  python3 code/collect_report.py
"""
import glob, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
B = os.path.join(ROOT, "build")
logs = [("Sparre Andersen identity, prefactor (Sec. 5; Fig. 4)", "sparre_andersen.log"),
        ("Survival asymptotics (Table 2)", "n1_survival.log"),
        ("Conditioned walk, horizon/clipping check (Table 3)", "n2_bessel_check_R20000.log"),
        ("Conditioned walk, moments (Table 3)", "n2_bessel.log"),
        ("Sieve to 2^34 against the ensemble (Table 4, Fig. 5)", "sieve_analysis.log"),
        ("Records of the stopping time (Table 5)", "records.log"),
        ("Guard thresholds (Remark 10.4)", "guard_check.log"),
        ("Exact modular programmes (Table 6)", "n6_modular.log"),
        ("Monte Carlo for log d_w (Table 7), fast run", "n6_dtail.log"),
        ("Monte Carlo for log d_w (Table 7), 60000 samples", "n6_dtail_60000.log")]
out = ["REPRODUCTION REPORT  (compare each log with the table printed after it)\n" + "=" * 78]
for title, name in logs:
    path = os.path.join(B, name)
    out.append("\n### %s   [%s]" % (title, name))
    out.append(open(path, errors="replace").read().rstrip() if os.path.exists(path) else "(not run)")
out.append("\n" + "=" * 78 + "\nTABLES AS PUBLISHED IN THE MANUSCRIPT (LaTeX source)\n" + "=" * 78)
for f in ("s07_numerics.tex", "s09_stability.tex"):
    src = open(os.path.join(ROOT, "paper", "sections", f), encoding="utf-8").read()
    for m in re.finditer(r"\\begin\{table\}.*?\\end\{table\}", src, flags=re.S):
        out.append("\n--- %s ---\n%s" % (f, m.group(0)))
os.makedirs(B, exist_ok=True)
path = os.path.join(B, "reproduction_report.txt")
open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("wrote", path, "(%d bytes)" % os.path.getsize(path))
