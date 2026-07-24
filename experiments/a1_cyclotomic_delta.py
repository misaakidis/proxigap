#!/usr/bin/env python3
r"""(A1★) cyclotomic δ-vanishing — which primes kill low-complexity relations?

For Γ=μ_N ⊂ F_p, N=n/2, occupancy collision ν≠μ with L(ν)=L(μ) means
  Σ_{j=0}^{N-1} δ_j ζ^j = 0 in F_p,  δ=ν−μ ∈{−2..2}^N, Σδ=0, δ≠0,
where ζ∈F_p is primitive N-th root (fixed once μ_N is chosen).

Abstractly: for a fixed digit vector δ, the cyclotomic integer
  α_δ = Σ δ_j ζ^j ∈ Z[ζ_N]
vanishes in F_p at our root iff p ramifies/splits in a way that p | N_{Q(ζ)/Q}(α_δ)
(up to the choice of prime above p). Practical check in F_p: evaluate directly.

This script:
  1. Enumerates all nonzero δ with coords in {−2..2}, Σδ=0, up to supp≤S_max
     (and optional L1 bound), representatives mod rotation (ζ↦ζ·ζ).
  2. For each cell prime, counts how many such δ vanish on μ_N.
  3. Correlates vanish-counts / weighted vanish-mass with Q and κp−1.
  4. For tiny supp (4-quadruples), factors the integer |Norm(α_δ)| when feasible
     via evaluating resultants over cyclotomic polynomials.

Goal: see if FALSE/⋆ primes are exactly those dividing low-supp δ-norms
(finite bad-prime list for fixed n) — a proof-shaped exceptional set.
"""
from __future__ import annotations

import itertools
import math
import sys
import time
from collections import defaultdict

import numpy as np


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def primitive_root(p: int) -> int:
    fac, nn, q = [], p - 1, 2
    while q * q <= nn:
        if nn % q == 0:
            fac.append(q)
            while nn % q == 0:
                nn //= q
        q += 1
    if nn > 1:
        fac.append(nn)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError(p)


def mu_n(p: int, n: int) -> list[int]:
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    out, x = [], 1
    for _ in range(n):
        out.append(x)
        x = x * h % p
    return out


def delta_shape(delta: tuple) -> tuple:
    nz = sorted(abs(d) for d in delta if d)
    return (len(nz), sum(nz), tuple(nz))


def iter_deltas(N: int, supp_max: int, l1_max: int | None = None):
    """All δ∈{-2..2}^N, Σδ=0, δ≠0, supp≤supp_max, optional L1 bound.
    Yield canonical representative under cyclic rotation (min lex among rotates).
    """
    seen = set()
    # choose support positions
    for supp in range(2, supp_max + 1):  # supp 1 impossible with Σδ=0, δ≠0 in ±
        for pos in itertools.combinations(range(N), supp):
            for vals in itertools.product((-2, -1, 1, 2), repeat=supp):
                if sum(vals) != 0:
                    continue
                if l1_max is not None and sum(abs(v) for v in vals) > l1_max:
                    continue
                delta = [0] * N
                for i, v in zip(pos, vals):
                    delta[i] = v
                # skip zero (already) and rotate-canonicalize
                rots = []
                for r in range(N):
                    rots.append(tuple(delta[(i + r) % N] for i in range(N)))
                canon = min(rots)
                if canon in seen:
                    continue
                # also identify with global sign flip −δ (same vanishing)
                flips = [tuple(-x for x in t) for t in rots]
                canon2 = min(flips)
                rep = min(canon, canon2)
                if rep in seen:
                    continue
                seen.add(rep)
                yield rep


def vanishes(delta: tuple, half: list[int], p: int) -> bool:
    acc = 0
    for j, d in enumerate(delta):
        if d:
            acc = (acc + d * half[j]) % p
    return acc == 0


def analyze_cell(p: int, n: int, m: int, deltas: list[tuple]):
    N = n // 2
    half = mu_n(p, N)
    # Q via occupancy pushforward (same as before, lighter than 2D)
    # reuse combinations on original μ_n for Q (fast enough for our cells)
    H = mu_n(p, n)
    H2 = [(h * h) % p for h in H]
    import itertools as it
    r = np.zeros(p, dtype=np.float64)
    for S in it.combinations(range(n), m):
        r[sum(H2[i] for i in S) % p] += 1.0
    C = float(r.sum())
    Q = float(r.var()) / C
    Off = float((r ** 2).sum()) - C
    kappa_p = p * Off / (C * C)
    dens = (C / (p * p)) / (2 * math.log(p))

    by_shape = defaultdict(lambda: dict(total=0, vanish=0))
    n_vanish = 0
    for d in deltas:
        sh = delta_shape(d)
        by_shape[sh]["total"] += 1
        if vanishes(d, half, p):
            by_shape[sh]["vanish"] += 1
            n_vanish += 1

    # random null: each δ vanishes w.p. ~1/p
    n_del = len(deltas)
    expected = n_del / p
    return dict(
        p=p, n=n, m=m, dens=dens, Q=Q, kappa_p=kappa_p,
        n_delta=n_del, n_vanish=n_vanish, expected=expected,
        boost=n_vanish / expected if expected else float("nan"),
        by_shape=dict(by_shape),
    )


def quadruple_integer_norms(N: int) -> list[tuple]:
    """For shape (1,1,1,1): α = ζ^a + ζ^b − ζ^c − ζ^d.
    After rotation/scaling in the unit group, model forms:
      1 + ζ^k − ζ^i − ζ^j, with constraints.
    Return list of (k,i,j, |resultant-ish integer|) via evaluating
    P(X)=X^a+X^b-X^c-X^d in Z[X]/(Φ_N) by computing integer
    gcd of values... Practical: compute N_{Q(ζ)/Q}(α) as product over
    Gal(Q(ζ)/Q) using complex embeddings, round to int.
    """
    # complex primitive N-th root
    zs = [np.exp(2j * math.pi * k / N) for k in range(N)]
    # all quadruples of distinct indices, two plus two minus, up to rot/sign
    out = []
    seen = set()
    for pos in itertools.combinations(range(N), 4):
        for plus in itertools.combinations(pos, 2):
            minus = tuple(x for x in pos if x not in plus)
            delta = [0] * N
            for i in plus:
                delta[i] = 1
            for i in minus:
                delta[i] = -1
            rots = [tuple(delta[(i + r) % N] for i in range(N)) for r in range(N)]
            flips = [tuple(-x for x in t) for t in rots]
            rep = min(min(rots), min(flips))
            if rep in seen:
                continue
            seen.add(rep)
            # norm via complex embeddings σ_k: ζ↦ζ^k, gcd(k,N)=1
            prod = 1.0 + 0j
            for k in range(N):
                if math.gcd(k, N) != 1:
                    continue
                val = sum(rep[j] * (zs[j] ** k) for j in range(N))
                prod *= val
            # Norm is rational integer; take abs round
            nrm = abs(prod)
            nrm_int = int(round(nrm.real)) if abs(nrm.imag) < 1e-5 else None
            out.append((rep, nrm_int, float(nrm.real), float(nrm.imag)))
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    print("=" * 92)
    print("(A1★) cyclotomic δ-vanishing census")
    print("=" * 92)

    # Focus N≤12 for enumeration; supp≤6 L1≤8 covers dominant measured types
    CELLS = [
        ("EDGE", 16, 8, 17),
        ("LIQUID", 20, 10, 41),
        ("EDGE", 20, 10, 61),
        ("LIQUID", 24, 12, 73),
        ("FALSE", 24, 12, 193),
        ("LIQUID", 32, 8, 193),
        ("LIQ⋆", 32, 8, 97),
        ("FALSE", 32, 8, 353),
        ("LIQUID", 32, 8, 257),
    ]

    # cache deltas by N
    delta_cache: dict[int, list] = {}

    def get_deltas(N: int):
        if N not in delta_cache:
            # supp≤6, L1≤8: matches top measured shapes
            t1 = time.time()
            ds = list(iter_deltas(N, supp_max=6, l1_max=8))
            print(f"# N={N}: {len(ds)} canonical δ (supp≤6,L1≤8) [{time.time()-t1:.1f}s]",
                  flush=True)
            delta_cache[N] = ds
        return delta_cache[N]

    print(f"{'tag':7s} {'cell':14s} {'dens':5s} {'Q':6s} {'κp':7s} "
          f"{'vanish':6s} {'E[v]':6s} {'boost':6s}")

    rows = []
    for tag, n, m, p in CELLS:
        if not is_prime(p) or (p - 1) % n:
            continue
        N = n // 2
        # for N=16, δ enum is heavier — still OK with supp≤6
        deltas = get_deltas(N)
        t1 = time.time()
        r = analyze_cell(p, n, m, deltas)
        rows.append((tag, r))
        print(f"{tag:7s} ({n:2d},{m:2d},{p:4d}) {r['dens']:5.1f} {r['Q']:6.3f} "
              f"{r['kappa_p']:7.4f} {r['n_vanish']:6d} {r['expected']:6.1f} "
              f"{r['boost']:6.2f}  [{time.time()-t1:.1f}s]")

    # quadruple norms for N=8,10,12
    print("\n--- quadruple Norm(α_δ) factorization (shape 1,1,1,1) ---")
    for N in (8, 10, 12):
        quads = quadruple_integer_norms(N)
        norms = sorted({n for _, n, _, _ in quads if n is not None and n > 0})
        print(f"N={N}: {len(quads)} classes, distinct |Norm| count={len(norms)}")
        # factor small norms
        def factor(m):
            fac = []
            x = m
            d = 2
            while d * d <= x:
                while x % d == 0:
                    fac.append(d)
                    x //= d
                d += 1 if d == 2 else 2
            if x > 1:
                fac.append(x)
            return fac
        # show norms that are divisible by our cell primes
        cell_ps = {17, 41, 61, 73, 97, 193, 257, 353}
        hit = []
        for nrm in norms:
            facs = factor(nrm)
            hits = sorted(set(facs) & cell_ps)
            if hits:
                hit.append((nrm, hits, facs))
        print(f"  norms hit by cell primes: {len(hit)}")
        for nrm, hits, facs in hit[:20]:
            print(f"    Norm={nrm} hits={hits} fac={facs[:12]}{'...' if len(facs)>12 else ''}")

    print("\nVERDICT")
    print("  boost = (#δ vanishing)/(#δ/p). boost≫1 ⇒ structured cyclotomic collisions.")
    for tag, r in rows:
        print(f"  {tag:7s} ({r['n']},{r['m']},{r['p']}): boost={r['boost']:.2f} "
              f"Q={r['Q']:.3f} κp−1={r['kappa_p']-1:.4f}")

    print(f"\nDone in {time.time()-t0:.1f}s")
