#!/usr/bin/env python3
"""Generate reproducibility/prefactor-overview.svg (README figure): r^{3/2} rho^{-r} Z_r(1,0) against
theta_r = {r kappa} (points) and the explicit Sparre Andersen prefactor Phi (line).
Needs code/b_sa.npy (written by code/sparre_andersen.py)."""
import math, pathlib, numpy as np
from scipy.signal import lfilter
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
here = pathlib.Path(__file__).resolve().parent
g = math.log(3); h = math.log(2); kap = g / h
rho = math.exp(kap * math.log(kap) - (kap - 1) * math.log(kap - 1) - g)
sig = math.sqrt(g * (g - h)); ths = math.log2(kap / (kap - 1)) - 1
R = 6000
f = np.zeros(1); f[0] = 1.0; Z = [1.0]
for j in range(R):
    Kn = int(math.floor((j + 1) * kap + 1e-12)); x = np.zeros(Kn + 1); x[:len(f)] = f
    f = lfilter([0, 0.5], [1, -0.5], x); Z.append(f.sum())
Z = np.array(Z); r = np.arange(R + 1)
q = np.exp(np.log(Z) - r * math.log(rho) + 1.5 * np.log(np.maximum(r, 1))); th = (r * kap) % 1
A = lambda u: h / (sig * math.sqrt(2 * math.pi)) * np.exp(-ths * h * u) / (1 - math.exp(-ths * h))
b = np.load(here.parent / "code" / "b_sa.npy"); mm = np.arange(len(b))
tail = 10.644 * 2 / math.sqrt(len(b) - 1) / (ths * sig * math.sqrt(2 * math.pi))
us = np.linspace(0, 1, 1200, endpoint=False) + 1e-6
Phi = np.array([np.sum(b * A(np.mod(u - mm * kap, 1.0))) + tail for u in us])
fig, ax = plt.subplots(figsize=(6.4, 3.0))
sel = r >= 2000
ax.scatter(th[sel], q[sel], s=1.2, alpha=.6, label=r"exact $r^{3/2}\rho^{-r}Z_r(1,0)$, $2000\leq r\leq6000$")
ax.plot(us, Phi, "k", lw=1, label=r"explicit prefactor $\Phi(u)$ (Sparre Andersen)")
ax.set_xlabel(r"$\theta_r=\{r\kappa\}$"); ax.set_ylabel("prefactor"); ax.legend(fontsize=7, loc="upper right")
plt.tight_layout(); plt.savefig(here / "prefactor-overview.svg"); print("wrote prefactor-overview.svg")
