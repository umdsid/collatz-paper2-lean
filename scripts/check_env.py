#!/usr/bin/env python3
"""Report which tools are available for building the paper, the figures and the Lean library."""
import importlib, shutil, sys
ok = True
print("python", sys.version.split()[0])
for mod in ("numpy", "scipy", "matplotlib", "mpmath"):
    try:
        m = importlib.import_module(mod); print(f"  {mod:11s} {getattr(m, '__version__', '?')}")
    except Exception as e:
        print(f"  {mod:11s} MISSING ({e})"); ok = ok and mod == "mpmath"
for exe, need in (("pdflatex", "paper"), ("g++", "sieve (--full)"), ("lake", "Lean"), ("lean", "Lean")):
    p = shutil.which(exe); print(f"  {exe:11s} {p or 'not found'}   [{need}]")
sys.exit(0 if ok else 1)
