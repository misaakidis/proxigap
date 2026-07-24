#!/usr/bin/env python3
r"""Wick ladder W_{n,p}(k)=E₄(π₁^k/k! on M): arithmetic correlates + expansion.

π₁(ξ)=Σ_{a∈μ_n} ψ(ξ·(a,a²)).
π₁^k = Σ_{a∈μ_n^k} ψ(ξ·Φ(a)), Φ(a)=Σ_i (a_i, a_i²).

S₄(π₁^k) counts 4-tuples of k-tuples with Φ-sum cancelling in frequency.

Probes:
  (1) census: W(m) vs index=(p-1)/n, dens, m/n, n
  (2) Soft rung context: index=3 cells
  (3) decay: min k with W(k)≤2.2 for each (n,p)
  (4) verify expansion identity on tiny cell
"""
from __future__ import annotations

import math
import sys
from collections import defaultdict
from math import factorial
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_dp_quotient_census import candidate_cells, fibre_dp, mu_n
from c1_gauss_e4_pi1 import E4_pi1_power, pi1_field


def cell_meta(p: int, n: int, m: int) -> dict:
    p1 = pi1_field(p, n)
    e = E4_pi1_power(p1, m)
    C = math.comb(n, m)
    dens = (C / (p * p)) / (2 * math.log(p))
    index = (p - 1) // n
    # decay: smallest k≥3 with W(k)≤2.2
    cool_k = None
    Wcurve = {}
    for k in range(3, min(n, 14) + 1):
        Wk = E4_pi1_power(p1, k)["E4"]
        Wcurve[k] = Wk
        if cool_k is None and Wk <= 2.2:
            cool_k = k
    # ensure m on curve
    if m not in Wcurve:
        Wcurve[m] = e["E4"]
    G = fibre_dp(p, n, m)
    x = np.delete(G.ravel(), 0)
    lam = float(x.mean())
    F = float(x.var()) / lam
    return dict(
        n=n, m=m, p=p, dens=dens, index=index, F=F,
        W=e["E4"], cool_k=cool_k if cool_k else -1,
        W6=Wcurve.get(6, float("nan")),
        W7=Wcurve.get(7, float("nan")),
        W8=Wcurve.get(8, float("nan")),
        peak3=max(Wcurve[k] for k in range(3, min(n, 12) + 1)),
    )


def expansion_check(p: int, n: int, k: int) -> float:
    """S₄(π₁^k) = Σ_{a,b,c,d ∈ μ_n^k} p² · 1_{Φ(a)+Φ(b)+Φ(c)+Φ(d)=0} · (#M factor)?

    More carefully: F_ξ = π₁(ξ)^k on all F_p² (incl axes), then
    Σ_{all ξ1+…+ξ4=0} F1…F4 = p² Σ_{tuples} 1_{Σ Φ = 0}.
    We use M-restriction — check full-grid identity first.
    """
    H = [int(x) for x in mu_n(p, n)]
    H2 = [(a * a) % p for a in H]
    p1 = pi1_field(p, n)
    F = p1 ** k  # full grid
    # LHS via S4_of on full (including axes/DC)
    from c1_hc2_dual import S4_of
    # S4_of zeros nothing — uses full array
    S4 = S4_of(F)
    # RHS: enumerate for tiny n,k
    # Φ(a)_1 = sum a_i, Φ(a)_2 = sum a_i²
    from itertools import product
    if n**k > 4000:
        return float("nan")
    phis = []
    for tup in product(range(n), repeat=k):
        s1 = sum(H[i] for i in tup) % p
        s2 = sum(H2[i] for i in tup) % p
        phis.append((s1, s2))
    # count 4-fold collisions of Φ
    from collections import Counter
    cnt = Counter(phis)
    coll = sum(v**4 for v in cnt.values())  # Σ_s G(s)^4 for G=# with Φ=s
    # Σ_{ξ sum 0} F^4 = p² Σ_s (# Φ^{-1}(s))^4 ? 
    # F_ξ = Σ_{tup} ψ(ξ·Φ(tup)), so same as fibre collision identity
    # Σ_{sum ξ=0} F_ξ1…F_ξ4 = p^4 Σ_s G(s)^4 ? For 2D torus unnormalized fft:
    # Actually A=fft2(G) gives Σ_{sum ξ=0} A…A = p^6 Σ G^4 for fibre G.
    # Here F_ξ = Σ_tup ψ(ξ·Φ) = Σ_s G(s) ψ(ξ·s) with G=# preimages.
    # Convention ψ = e^{+2πi} matches our product; numpy fft uses e^{-}.
    # Use: Σ_ξ |F_ξ|^2 = p² Σ G², etc.
    # Direct: collide count Σ G^4
    # Identity with + character: Σ_{ξ1+…+ξ4=0} F(ξ1)…F(ξ4) = p^4 Σ_s G(s)^4
    rhs = (p**4) * coll
    # Compute LHS with + characters via explicit if p small else S4 with conj trick
    # Our S4_of uses fft (minus sign): S4_fft(F) = Σ F_ξ1… with ξ sum 0 in fft convention
    # For real-positive? F complex. Numerically compare abs.
    return abs(S4 - rhs) / max(abs(S4), 1.0)


def main() -> None:
    print("=== expansion identity (tiny) ===")
    for n, p, k in [(8, 17, 2), (8, 17, 3), (6, 13, 2)]:
        if (p - 1) % n:
            continue
        err = expansion_check(p, n, k)
        print(f"  (n,p,k)=({n},{p},{k}) rel|S4-p^4 ΣG^4|={err:.2e}")

    print("\n=== mid dens≥6: W(m) vs index / dens ===")
    rows = []
    for n, m, p in candidate_cells(None, 2e8, 6.0):
        G = fibre_dp(p, n, m)
        lam = float(np.delete(G.ravel(), 0).mean())
        if lam / (2 * math.log(p)) < 6:
            continue
        F = float(np.delete(G.ravel(), 0).var()) / lam
        if not (0.15 <= F < 0.9):
            continue
        rows.append(cell_meta(p, n, m))

    print(f"mid cells: {len(rows)}")
    hot = [r for r in rows if r["W"] > 2.2]
    print(f"W>2.2: {[(r['n'],r['m'],r['p'], round(r['W'],2), r['index']) for r in hot]}")

    # by index
    by_idx = defaultdict(list)
    for r in rows:
        by_idx[r["index"]].append(r["W"])
    print("\nW(m) by index=(p-1)/n:")
    for idx in sorted(by_idx):
        ws = by_idx[idx]
        print(
            f"  idx={idx:3}: n={len(ws):3} maxW={max(ws):5.2f} "
            f"med={np.median(ws):5.2f} mean={np.mean(ws):5.2f}"
        )

    # correlations
    a = np.array([r["W"] for r in rows])
    for key in ("index", "dens", "m", "n", "F", "peak3", "cool_k"):
        b = np.array([r[key] for r in rows], dtype=np.float64)
        c = float(np.corrcoef(a, b)[0, 1]) if b.std() > 1e-12 else float("nan")
        print(f"  corr(W, {key}) = {c:.3f}")

    print("\nAll index=3 mid cells:")
    for r in sorted(rows, key=lambda z: -z["W"]):
        if r["index"] != 3:
            continue
        print(
            f"  ({r['n']},{r['m']},{r['p']}) W={r['W']:.2f} dens={r['dens']:.1f} "
            f"cool_k={r['cool_k']} W6={r['W6']:.2f} W7={r['W7']:.2f} W8={r['W8']:.2f}"
        )

    print("\nTop-10 W mid:")
    for r in sorted(rows, key=lambda z: -z["W"])[:10]:
        print(
            f"  ({r['n']},{r['m']},{r['p']}) W={r['W']:.2f} idx={r['index']} "
            f"dens={r['dens']:.1f} cool_k={r['cool_k']} peak3={r['peak3']:.2f}"
        )

    # soft context: cool_k for Soft's (n,p)
    soft = next(r for r in rows if (r["n"], r["m"], r["p"]) == (24, 7, 73))
    print(
        f"\nSOFT: W={soft['W']:.2f} idx={soft['index']} cool_k={soft['cool_k']} "
        f"(first k≥3 with W(k)≤2.2)"
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
