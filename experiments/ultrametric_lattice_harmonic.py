#!/usr/bin/env python3
"""Three structural lenses, tested: ultrametric, abelian-group lattice, harmonic factor.

(H) HARMONIC.  energy_shell_ellipse.md measured R_3([1,N]) = (2.13+o(1)) N^3 log N.
    Claim under test: the log is EXACTLY the tail of the fibre-size distribution
    (the divisor tail), so truncating h at 2 -- which is what Theorem H does on
    the crystal -- removes it.  If so, Conj:SA is precisely the statement "the
    harmonic factor is absent", and Theorem H is the mechanism that removes it.

(L) ABELIAN GROUP / LATTICE.  For a 6-subset S = {a_1..a_6} of Z/n and a prime p,
    the collision lattice is
        L_S = { d in Z^6 : sum d_i w^{a_i} = sum d_i w^{2a_i} = 0 mod p },
    a rank-6 sublattice of Z^6 of covolume p^2.  A collision is a vector of
    L_S with all |d_i| <= 3 (in fact a +-1/+-2/+-3 pattern), i.e. lambda_1 <= 3*sqrt6.
    Generic Minkowski size is lambda_1 ~ (p^2)^{1/6} = p^{1/3} ~ n^{2/3}.
    Measured here: the distribution of lambda_1, and that colliding S are the
    exceptional short-vector lattices.

(U) ULTRAMETRIC.  mu_n = Z/2^v carries d(a,b) = 2^{-v_2(a-b)}, an ultrametric,
    and the fold a -> 2a is the shift on the dyadic tree.  The archimedean metric
    |zeta^a - zeta^b| ~ 2 pi |a-b|/n is INCOMPATIBLE with it: adjacent points
    (|a-b| = 1) are 2-adically maximally far (v_2 = 0).  Measured: the v_2-profile
    of real collisions vs random 6-subsets.

Usage:
  python3 experiments/ultrametric_lattice_harmonic.py harmonic
  python3 experiments/ultrametric_lattice_harmonic.py lattice
  python3 experiments/ultrametric_lattice_harmonic.py ultrametric
"""
from __future__ import annotations

import math
import random
import sys
from collections import defaultdict
from itertools import combinations

import numpy as np

from excess_measure_fit import primes_in, subgroup


# ------------------------------------------------------------------ (H)

def interval_fibres(N: int) -> dict[int, int]:
    """h -> #fibres with that many distinct realizing 3-subsets, over [1,N]."""
    buckets: dict[tuple[int, int], int] = defaultdict(int)
    for x, y, z in combinations(range(1, N + 1), 3):
        e1 = x + y + z
        e2 = x * y + x * z + y * z
        buckets[(e1, e2)] += 1
    hist: dict[int, int] = defaultdict(int)
    for c in buckets.values():
        hist[c] += 1
    return dict(hist)


def run_harmonic() -> None:
    print("(H) is the log the fibre-size tail?")
    print(
        f"{'N':>5} {'h_max':>6} {'Q/N^3':>9} {'/(lnN)':>8} "
        f"{'Q<=2/N^3':>10} {'Q>=3/N^3':>10} {'Q>=3 share':>11}"
    )
    rows = []
    for N in (40, 60, 80, 120, 160, 200, 240):
        hist = interval_fibres(N)
        hmax = max(hist)
        Q = sum(h * h * c for h, c in hist.items())
        Q2 = sum(h * h * c for h, c in hist.items() if h <= 2)
        Q3 = Q - Q2
        rows.append((N, hmax, Q / N**3, Q2 / N**3, Q3 / N**3))
        print(
            f"{N:5d} {hmax:6d} {Q/N**3:9.4f} {Q/N**3/math.log(N):8.4f} "
            f"{Q2/N**3:10.4f} {Q3/N**3:10.4f} {100*Q3/Q:10.1f}%"
        )
    # is the h<=2 part constant and the h>=3 part logarithmic?
    print()
    print("  fits (least squares on the last four N):")
    sub = rows[-4:]
    lnN = np.array([math.log(r[0]) for r in sub])
    q_all = np.array([r[2] for r in sub])
    q_le2 = np.array([r[3] for r in sub])
    q_ge3 = np.array([r[4] for r in sub])
    for name, y in (("Q/N^3", q_all), ("Q(h<=2)/N^3", q_le2), ("Q(h>=3)/N^3", q_ge3)):
        a, b = np.polyfit(lnN, y, 1)
        print(f"    {name:>14} = {a:8.5f}*lnN + {b:8.5f}   (slope {a:+.5f})")
    print(
        "  -> a slope ~0 for h<=2 and a positive slope for h>=3 means the log\n"
        "     is carried entirely by the fibre tail, i.e. by h >= 3.\n"
    )


# ------------------------------------------------------------------ (L)

def lll(basis: list[list[int]], delta: float = 0.75) -> list[list[int]]:
    """Plain LLL on a small integer basis (float Gram-Schmidt is fine here)."""
    B = [list(map(float, b)) for b in basis]
    Bi = [list(map(int, b)) for b in basis]
    n = len(B)

    def gso():
        Bs, mu = [], [[0.0] * n for _ in range(n)]
        for i in range(n):
            v = list(B[i])
            for j in range(len(Bs)):
                nb = sum(x * x for x in Bs[j])
                mu[i][j] = (sum(B[i][k] * Bs[j][k] for k in range(len(v))) / nb) if nb else 0.0
                for k in range(len(v)):
                    v[k] -= mu[i][j] * Bs[j][k]
            Bs.append(v)
        return Bs, mu

    k = 1
    guard = 0
    while k < n and guard < 20000:
        guard += 1
        Bs, mu = gso()
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                for t in range(len(B[k])):
                    B[k][t] -= q * B[j][t]
                    Bi[k][t] -= q * Bi[j][t]
                Bs, mu = gso()
        nk = sum(x * x for x in Bs[k])
        nk1 = sum(x * x for x in Bs[k - 1])
        if nk >= (delta - mu[k][k - 1] ** 2) * nk1:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            Bi[k], Bi[k - 1] = Bi[k - 1], Bi[k]
            k = max(k - 1, 1)
    return Bi


def kernel_basis(S, n: int, p: int, w: int) -> list[list[int]] | None:
    """Basis of {d in Z^6 : sum d_i w^{a_i} = sum d_i w^{2 a_i} = 0 mod p}."""
    r1 = [pow(w, a % n, p) for a in S]
    r2 = [pow(w, (2 * a) % n, p) for a in S]
    M = [r1[:], r2[:]]
    m = len(S)
    piv = []
    row = 0
    for col in range(m):
        sel = None
        for r in range(row, 2):
            if M[r][col] % p:
                sel = r
                break
        if sel is None:
            continue
        M[row], M[sel] = M[sel], M[row]
        inv = pow(M[row][col], p - 2, p)
        M[row] = [(x * inv) % p for x in M[row]]
        for r in range(2):
            if r != row and M[r][col] % p:
                f = M[r][col]
                M[r] = [(M[r][c] - f * M[row][c]) % p for c in range(m)]
        piv.append(col)
        row += 1
        if row == 2:
            break
    if len(piv) < 2:
        return None
    free = [c for c in range(m) if c not in piv]
    basis = []
    for f in free:
        v = [0] * m
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-M[i][f]) % p
        basis.append(v)
    for c in piv:
        v = [0] * m
        v[c] = p
        basis.append(v)
    return basis


def lambda1(S, n: int, p: int, w: int) -> float | None:
    b = kernel_basis(S, n, p, w)
    if b is None:
        return None
    red = lll(b)
    return math.sqrt(min(sum(x * x for x in v) for v in red if any(v)))


def run_lattice(trials: int = 400, seed: int = 0) -> None:
    print("(L) collision lattices: lambda_1 vs the Minkowski scale p^{1/3}")
    random.seed(seed)
    for n in (32, 64):
        p = primes_in(n, 3)[1]
        mu = [int(x) for x in subgroup(n, p)]
        w = mu[1]
        # generic 6-subsets
        vals = []
        for _ in range(trials):
            S = random.sample(range(n), 6)
            L = lambda1(S, n, p, w)
            if L:
                vals.append(L)
        vals.sort()
        pred = p ** (1 / 3)
        print(
            f"  n={n} p={p}: lambda_1 over {len(vals)} random 6-subsets: "
            f"min={vals[0]:.2f} med={vals[len(vals)//2]:.2f} max={vals[-1]:.2f}"
        )
        print(f"     Minkowski scale p^(1/3) = {pred:.2f};  a collision needs lambda_1 <= 3*sqrt6 = {3*math.sqrt(6):.2f}")
        short = [v for v in vals if v <= 3 * math.sqrt(6)]
        print(f"     random 6-subsets with lambda_1 <= 3*sqrt6: {len(short)}/{len(vals)}")

        # now the ACTUAL colliding 6-subsets at this prime
        coll = collisions_at(n, p)
        cv = []
        for A, B in coll[:40]:
            S = list(A) + list(B)
            if len(set(S)) != 6:
                continue
            L = lambda1(S, n, p, w)
            if L:
                cv.append(L)
        if cv:
            print(
                f"     colliding 6-subsets ({len(cv)} of them): "
                f"min={min(cv):.2f} med={sorted(cv)[len(cv)//2]:.2f} max={max(cv):.2f}"
            )
        else:
            print("     no collisions at this prime")
    print()


def collisions_at(n: int, p: int) -> list[tuple[tuple, tuple]]:
    mu = [int(x) for x in subgroup(n, p)]
    buckets: dict[tuple[int, int], list[tuple]] = defaultdict(list)
    for i, j, k in combinations(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        buckets[(e1, e2)].append((i, j, k))
    out = []
    for trips in buckets.values():
        if len(trips) >= 2:
            for A, B in combinations(trips, 2):
                out.append((A, B))
    return out


# ------------------------------------------------------------------ (U)

def v2(m: int) -> int:
    if m == 0:
        return 99
    k = 0
    while m % 2 == 0:
        m //= 2
        k += 1
    return k


def v2_profile(S, n: int) -> dict[int, int]:
    h: dict[int, int] = defaultdict(int)
    for a, b in combinations(S, 2):
        h[v2((a - b) % n)] += 1
    return dict(h)


def run_ultrametric(seed: int = 0) -> None:
    print("(U) v_2-profile of the 15 pairwise exponent differences")
    random.seed(seed)
    for n in (32, 64):
        for p in primes_in(n, 3):
            coll = collisions_at(n, p)
            if not coll:
                continue
            agg: dict[int, int] = defaultdict(int)
            cnt = 0
            for A, B in coll:
                S = list(A) + list(B)
                if len(set(S)) != 6:
                    continue
                for k, c in v2_profile(S, n).items():
                    agg[k] += c
                cnt += 1
            ragg: dict[int, int] = defaultdict(int)
            for _ in range(max(cnt, 200)):
                S = random.sample(range(n), 6)
                for k, c in v2_profile(S, n).items():
                    ragg[k] += c
            tot = sum(agg.values()) or 1
            rtot = sum(ragg.values()) or 1
            ks = sorted(set(agg) | set(ragg))
            print(f"  n={n} p={p}: {cnt} collisions")
            print(
                "    v2:        "
                + "  ".join(f"{k:>5d}" for k in ks)
            )
            print(
                "    collision%: "
                + "  ".join(f"{100*agg.get(k,0)/tot:5.1f}" for k in ks)
            )
            print(
                "    random%:    "
                + "  ".join(f"{100*ragg.get(k,0)/rtot:5.1f}" for k in ks)
            )
            break
    # the T2 minimising stencil, 2-adically
    print()
    print("  the char-0 extremal stencil {0,3,3} vs {1,1,4} (archimedean-tight):")
    S = [0, 3, 3, 1, 1, 4]
    print(f"    pairwise |a-b| = 1,2,3,4 -> v2 = {sorted(v2(d) for d in (1,2,3,4))}")
    print("    archimedean span 4 (minimal) but v2 profile spread -> the two")
    print("    metrics on the crystal are genuinely incompatible.\n")


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "harmonic"):
        run_harmonic()
    if which in ("all", "lattice"):
        run_lattice()
    if which in ("all", "ultrametric"):
        run_ultrametric()


if __name__ == "__main__":
    main()
