#!/usr/bin/env python3
"""Draw the determinantal syndrome gas from REAL fibre-count data."""
import math, itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import colors


def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0: nn //= q
        q += 1
    if nn > 1: fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def mu_n(p, n):
    g = primitive_root(p); h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x); x = x * h % p
    return np.array(out, dtype=np.int64)


def field(p, n, m):
    H = mu_n(p, n); H2 = (H * H) % p
    C = np.array(list(itertools.combinations(range(n), m)), dtype=np.int64)
    s1 = H[C].sum(axis=1) % p
    s2 = H2[C].sum(axis=1) % p
    G = np.zeros((p, p), dtype=np.int64)
    np.add.at(G, (s1, s2), 1)
    return G


def order_param(series):
    out = []
    for (p, n, m) in series:
        if (p - 1) % n or not is_prime(p): continue
        G = field(p, n, m)
        Gz = G.copy(); Gz[0, 0] = 0
        total = int(Gz.sum()); nsynd = int((Gz > 0).sum())
        typ = total / max(1, nsynd)
        Nbar = int(Gz.max())
        out.append((p, typ, Nbar, math.log(p)))
    return out


# ---- real data ----
P, N, M = 73, 24, 12                        # DENSE liquid case (typical>>log p, F<1)
G = field(P, N, M)
Gz = G.astype(float).copy(); Gz[0, 0] = np.nan   # mask the z=0 condensate (Lambda_0)
occ = G.copy(); occ[0, 0] = 0
vals = occ[occ >= 0].ravel()
nz = occ.ravel()[(np.arange(P * P) != 0)]        # exclude (0,0)
mean = nz.mean(); var = nz.var(); fano = var / mean
Nbar = int(nz.max()); typ = nz[nz > 0].mean()

SERIES = [(41, 20, 10), (61, 20, 10), (101, 20, 10), (181, 20, 10), (241, 20, 10),
          (73, 24, 12), (97, 24, 12), (193, 24, 12), (241, 24, 12), (337, 24, 12)]
OP = order_param(SERIES)

# Fano factor vs density, for panel (c)
FANO = []
for (p, n, m) in SERIES:
    if (p - 1) % n or not is_prime(p): continue
    Gf = field(p, n, m).astype(float); Gf[0, 0] = 0
    nzf = Gf.ravel()[1:]
    mn = nzf.mean(); vr = nzf.var()
    tp = nzf[nzf > 0].mean()
    FANO.append((tp / (2 * math.log(p)), vr / mn, n))   # x = density/(2 log p)

# ---- figure ----
plt.rcParams.update({"font.size": 10, "font.family": "DejaVu Sans",
                     "axes.titlesize": 11, "figure.dpi": 130})
fig, ax = plt.subplots(2, 2, figsize=(11, 8.6))
fig.suptitle("The determinantal syndrome gas  —  C1 as no condensation",
             fontsize=14, fontweight="bold", y=0.985)

# (a) the gas heatmap
a = ax[0, 0]
im = a.imshow(Gz.T, origin="lower", cmap="magma", aspect="equal",
              norm=colors.Normalize(vmin=0, vmax=np.nanpercentile(Gz, 99.7)))
a.set_title(f"(a) the gas: occupation G(z) over syndromes\n"
            f"n={N}, m={M}, p={P}  ({math.comb(N,M):,} subsets on {P*P:,} sites)")
a.set_xlabel(r"syndrome coord $\Sigma a ; ({\rm mod}; p)$")
a.set_ylabel(r"syndrome coord $\Sigma a^2 ; ({\rm mod}; p)$")
cb = fig.colorbar(im, ax=a, fraction=0.046, pad=0.04)
cb.set_label("particles per site  G(z)")
a.text(0.02, 0.97, "uniform 'liquid' — no site dominates",
       transform=a.transAxes, va="top", ha="left", color="w", fontsize=9,
       bbox=dict(boxstyle="round", fc="black", alpha=0.45, ec="none"))

# (b) anti-bunching histogram vs Poisson
b = ax[0, 1]
kmax = int(nz.max()) + 1
bins = np.arange(-0.5, kmax + 0.5)
b.hist(nz, bins=bins, density=True, color="#3b7dd8", alpha=0.85,
       label="measured  G(z)")
ks = np.arange(0, kmax)
from math import lgamma
pois = np.exp(-mean + ks * math.log(mean) - np.array([lgamma(k + 1) for k in ks]))
b.plot(ks, pois, "o-", color="#e4572e", ms=3, lw=1.4,
       label=f"Poisson(λ={mean:.1f})  [free gas]")
b.set_title("(b) anti-bunching: sub-Poisson occupation\n"
            "= repulsion inherited from USp(2) determinantal statistics")
b.set_xlabel("occupation k"); b.set_ylabel("P(G(z)=k)")
b.legend(frameon=False, fontsize=9)
b.text(0.97, 0.72, f"Fano factor F = Var/Mean = {fano:.3f}\n"
       f"{'F<1  ⇒ SUB-POISSON (repulsive/fermionic)' if fano<0.98 else 'F≈1 (Poisson)'}",
       transform=b.transAxes, ha="right", va="top", fontsize=9,
       bbox=dict(boxstyle="round", fc="#fff3e6", ec="#e4572e"))

# (c) Fano factor vs density -- the anti-bunching is REAL in the dense regime
c = ax[1, 0]
for (marker, nn, col) in [("o", 20, "#3b7dd8"), ("s", 24, "#7d3bd8")]:
    pts = sorted([(x, F) for (x, F, n) in FANO if n == nn])
    if pts:
        c.plot([x for x, _ in pts], [F for _, F in pts], marker + "-",
               color=col, label=f"n={nn}", lw=1.4, ms=6)
c.axhline(1.0, color="k", ls="--", lw=1, alpha=0.7)
c.axvspan(1.5, 12, color="#2a7d2a", alpha=0.07)
c.set_xscale("log"); c.set_yscale("log")
c.set_title("(c) Fano factor  F = Var/Mean  vs density\n"
            "F<1 = SUB-Poisson (repulsion) in the dense regime — measured")
c.set_xlabel(r"density ratio  $\lambda / (2\log p)$   (log)")
c.set_ylabel("Fano factor  F")
c.text(0.55, 0.12, "DENSE (λ≫log p):\nF≈0.3–0.4\nrepulsive / anti-bunched",
       transform=c.transAxes, va="bottom", fontsize=8.5, color="#2a7d2a")
c.text(0.03, 0.80, "crossover (λ~log p):\nF>1 finite-size", transform=c.transAxes,
       va="top", fontsize=8.5, color="#b06a00")
c.legend(frameon=False, fontsize=9, loc="lower left")

# (d) the two phases schematic
d = ax[1, 1]
d.axis("off")
d.text(0.5, 1.12, "(d) the two phases", transform=d.transAxes, ha="center",
       va="bottom", fontsize=11)
# liquid
xg, yg = np.meshgrid(np.linspace(0, 1, 12), np.linspace(0.52, 0.9, 5))
rng = np.random.default_rng(3)
d.scatter(xg + rng.normal(0, 0.012, xg.shape), yg + rng.normal(0, 0.012, yg.shape),
          s=np.clip(rng.normal(26, 6, xg.size), 8, 60).reshape(xg.shape)*0+22,
          c="#3b7dd8", alpha=0.8, transform=d.transAxes)
d.text(0.5, 0.955, "LIQUID (C1 holds) — anti-bunched, uniform,  N̄≈typical  ⇒ CAPACITY",
       transform=d.transAxes, ha="center", va="bottom", fontsize=9.5, color="#2a7d2a")
# condensed
xg2, yg2 = np.meshgrid(np.linspace(0, 1, 12), np.linspace(0.08, 0.42, 5))
sizes = np.full(xg2.shape, 10.0); sizes[2, 6] = 620
d.scatter(xg2, yg2, s=sizes, c="#e4572e", alpha=0.85, transform=d.transAxes)
d.text(0.5, 0.02, "CONDENSED (exceptional prime) — one syndrome swallows a\n"
       "macroscopic share,  N̄≫typical  ⇒ self-averaging FAILS",
       transform=d.transAxes, ha="center", va="top", fontsize=9.5, color="#b02a2a")
d.plot([0.0, 1.0], [0.5, 0.5], color="k", lw=0.7, alpha=0.4, transform=d.transAxes)

fig.tight_layout(rect=[0, 0, 1, 0.965])
out = "/home/user/proxigap/experiments/syndrome_gas.png"
fig.savefig(out, bbox_inches="tight")
print(f"saved {out}")
print(f"REAL: n={N} m={M} p={P}: mean occ={mean:.2f} var={var:.2f} "
      f"Fano={fano:.3f}  N_bar={Nbar}  typ={typ:.2f}  Nbar/typ={Nbar/typ:.2f}")
print("order param (p, typical, Nbar, Nbar/typ):")
for (p, t, Nb, lp) in OP:
    print(f"  p={p:4d} typ={t:7.2f} Nbar={Nb:4d} ratio={Nb/t:.2f} "
          f"(typ vs logp: {t:.1f} vs {lp:.1f})")
