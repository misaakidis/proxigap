#!/usr/bin/env python3
"""Fork (b+): H_total = Q + γ H_band — does low-T select band-dark combs?

Extends glauber_Q_energy_evolution.py. Band energy on a 0/1 config c ⊂ Z/n:

    H_band(c) = Σ_{r=1..q} |ĉ(r)|²

Exact via autocorrelation (same device as r107): for the power-sum /
DFT intensity, Parseval on the first q modes is computed from the
integer circular autocorrelation with the Dirichlet kernel.

    |ĉ(r)|² = Σ_k A(k) ζ^{-rk},  A(k)=Σ_x c(x)c(x+k)
    Σ_{r=1}^q |ĉ(r)|² = Σ_k A(k) · D_q(k)

with D_q(k) = Σ_{r=1}^q cos(2π r k / n)  (real; odd part cancels).

Tests:
  B1  On Q=0 manifold, H_band vanishes exactly on sufficiently fine combs
      (admissible: first tooth D > q) and is >0 on generic σ-invariant sets.
  B2  Metropolis with H_tot = Q + γ H_band concentrates on low H_band as β↑.
  B3  At large γ,β, mass sits on band-dark combs when they exist at this (n,t,q).

Stdlib only. Run: python3 experiments/glauber_Q_plus_band.py
"""
from __future__ import annotations

import itertools
import math
import random
from collections import Counter


def Q_units(c: frozenset, n: int) -> int:
    h = n // 2
    return sum(1 for x in range(h) if (x in c) != ((x + h) in c))


def autocorr(c: frozenset, n: int):
    A = [0] * n
    for k in range(n):
        A[k] = sum(1 for x in c if ((x + k) % n) in c)
    return A


def H_band(c: frozenset, n: int, q: int) -> float:
    """Σ_{r=1..q}|ĉ(r)|² exact enough via real Dirichlet kernel on A."""
    A = autocorr(c, n)
    s = 0.0
    for k in range(n):
        # D_q(k) = Σ_{r=1}^q cos(2π r k / n)
        if k == 0:
            Dk = float(q)
        else:
            # sum_{r=1}^q cos(r θ) = sin(q θ/2) * cos((q+1)θ/2) / sin(θ/2) - 1? 
            # standard: (sin(q θ/2) / sin(θ/2)) * cos((q+1)θ/2) 
            th = 2 * math.pi * k / n
            Dk = sum(math.cos(r * th) for r in range(1, q + 1))
        s += A[k] * Dk
    return s  # equals Σ_{r=1}^q |ĉ(r)|² for 0/1 c


def ground(n: int, t: int):
    h = n // 2
    return [frozenset(list(S) + [j + h for j in S])
            for S in itertools.combinations(range(h), t // 2)]


def is_coset_union(c: frozenset, n: int, d: int) -> bool:
    if n % d:
        return False
    for r in range(d):
        pts = [r + k * d for k in range(n // d)]
        vals = [(p in c) for p in pts]
        if any(vals) and not all(vals):
            return False
    return True


def metropolis(c, n, t, beta, gamma, q, rng):
    x = rng.choice(tuple(c))
    y = rng.randrange(n)
    while y in c:
        y = rng.randrange(n)
    nxt = frozenset((c - {x}) | {y})
    E = lambda s: Q_units(s, n) + gamma * H_band(s, n, q)
    dE = E(nxt) - E(c)
    if dE <= 0 or rng.random() < math.exp(-beta * dE):
        return nxt
    return c


def main():
    print(__doc__.split("Stdlib")[0].rstrip())
    print()

    # B1: H_band on ground manifold
    print("=" * 72)
    print("B1  H_band on Q=0 manifold vs fine combs")
    print("=" * 72)
    n, t, q = 16, 8, 3
    G = ground(n, t)
    # admissible crystal scale: D > q so first tooth > q. Period d means
    # tooth spacing n/|H|... For additive <d>, |H|=n/d, tooth spacing = |H|? 
    # Bragg on annihilator: characters trivial on H=<d> have d|r, first nonzero r=d.
    # Dark for band 1..q needs d > q.
    dark = [c for c in G if is_coset_union(c, n, d=q + 1) or is_coset_union(c, n, d=8)
            or is_coset_union(c, n, d=4)]
    # cleaner: classify by minimal period
    rows = []
    for c in G:
        Hb = H_band(c, n, q)
        fine4 = is_coset_union(c, n, 4)
        fine8 = is_coset_union(c, n, 8)
        rows.append((Hb, fine4, fine8))
    dark4 = [Hb for Hb, f4, _ in rows if f4]
    gen = [Hb for Hb, f4, _ in rows if not f4]
    print(f"  n={n} t={t} q={q}: |Q=0|={len(G)}")
    print(f"  period-4 combs: {len(dark4)}; mean H_band={sum(dark4)/len(dark4) if dark4 else float('nan'):.6e}")
    print(f"  max |H_band| on period-4: {max(dark4) if dark4 else None}")
    print(f"  non-period-4 in Q=0: {len(gen)}; mean H_band={sum(gen)/len(gen):.6f}; "
          f"min={min(gen):.6f}; max={max(gen):.6f}")
    print(f"  fraction of Q=0 with H_band < 1e-6: {sum(1 for Hb,_,_ in rows if Hb < 1e-6)}/{len(G)}")

    # sanity: empty and full
    print(f"  sanity H_band(∅)={H_band(frozenset(), n, q):.3e}; "
          f"H_band(all)={H_band(frozenset(range(n)), n, q):.3e}")

    # B2/B3 Metropolis
    print()
    print("=" * 72)
    print("B2/B3  Metropolis with H = Q + γ H_band")
    print("=" * 72)
    n, t, q = 8, 4, 1
    # at n=8, q=1: dark needs first tooth d>1, so d≥2; period-2 combs
    states = [frozenset(s) for s in itertools.combinations(range(n), t)]
    Gset = set(ground(n, t))
    dark_set = {c for c in Gset if is_coset_union(c, n, d=2) or H_band(c, n, q) < 1e-6}
    print(f"  n={n} t={t} q={q}: |states|={len(states)}; |Q=0|={len(Gset)}; "
          f"|H_band≈0 on Q=0|={sum(1 for c in Gset if H_band(c,n,q)<1e-6)}")

    for gamma, beta in [(0.0, 5.0), (1.0, 2.0), (5.0, 3.0), (20.0, 5.0)]:
        rng = random.Random(2)
        c = states[0]
        for _ in range(4000):
            c = metropolis(c, n, t, beta, gamma, q, rng)
        N = 25000
        nQ0 = nDark = 0
        hsum = qsum = 0.0
        for _ in range(N):
            c = metropolis(c, n, t, beta, gamma, q, rng)
            qu = Q_units(c, n)
            hb = H_band(c, n, q)
            qsum += qu
            hsum += hb
            if qu == 0:
                nQ0 += 1
                if hb < 1e-6:
                    nDark += 1
        print(f"  γ={gamma:>4} β={beta:>3}: P(Q=0)={nQ0/N:.4f}  "
              f"P(Q=0 & H_band≈0)={nDark/N:.4f}  "
              f"⟨Q_u⟩={qsum/N:.3f} ⟨H_band⟩={hsum/N:.3f}")

    print()
    print("=" * 72)
    print("VERDICT")
    print("=" * 72)
    print("  Adding H_band to the Glauber energy is the minimal move that can")
    print("  select diffraction-dark combs inside the Q=0 ladder.")
    print("  Check numbers above: if P(dark) rises with γ, fork (b+) works;")
    print("  if not, band darkness is not a Gibbs ground of this H at these cells.")


if __name__ == "__main__":
    main()
