#!/usr/bin/env python3
r"""THE delta*-GV CONNECTION: packing side vs covering side, tested by
swapping the code while holding the parameters (n, k, q) fixed.

Thesis to test:
  delta* is the COVERING-side GV crossing -- where the radius-t balls
  fill the syndrome space to density q^{-1/2}.  That is a statement
  about (n, k, q) ALONE, not about the code.  Reed-Solomon is MDS, i.e.
  maximally ABOVE GV on the PACKING side; it nevertheless obeys GV on
  the covering side, because covering is a volume identity that no code
  can beat.  Hence:
    (a) the entropy floor E[B] should be the same for every code with
        the same (n,k,q) -- MDS or not, smooth domain or not;
    (b) the STRUCTURED excursions above the floor should appear only
        for the smooth domain (mu_n), since the coset/descent
        mechanisms need the multiplicative subgroup tower.
  If both hold: the threshold's location comes from the parameters, and
  the difficulty of proving it comes from the domain.

Generic engine (any linear code): for each agreement set S with
|S| = k+s, a basis of the dual-shortened-to-S gives (u,v); the slope is
caught iff u || v (rank-one), mutual iff u = v = 0.  This reduces to the
season's book/page engine when C is RS.
"""
import math
import sys
import time
from itertools import combinations

import numpy as np

Q = 97
T0 = time.time()


def mk_domain(q, n):
    for g in range(2, q):
        if pow(g, n, q) == 1 and pow(g, n // 2, q) != 1:
            return np.array([pow(g, i, q) for i in range(n)], dtype=np.int64)
    raise ValueError


def rref(M):
    M = [list(map(lambda x: int(x) % Q, r)) for r in M]
    rows, cols = len(M), (len(M[0]) if M else 0)
    piv, r0 = [], 0
    for c in range(cols):
        pr = next((r for r in range(r0, rows) if M[r][c]), None)
        if pr is None:
            continue
        M[r0], M[pr] = M[pr], M[r0]
        iv = pow(M[r0][c], Q - 2, Q)
        M[r0] = [x * iv % Q for x in M[r0]]
        for r in range(rows):
            if r != r0 and M[r][c]:
                f = M[r][c]
                M[r] = [(a - f * b) % Q for a, b in zip(M[r], M[r0])]
        piv.append(c)
        r0 += 1
    return M[:r0], piv


def nullspace(M, cols):
    R, piv = rref(M) if M else ([], [])
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * cols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-R[i][f]) % Q
        basis.append(v)
    return basis


def gen_rs(dom, k):
    return np.array([[pow(int(x), j, Q) for x in dom] for j in range(k)],
                    dtype=np.int64)


def gen_random(n, k, rng):
    while True:
        G = rng.integers(0, Q, (k, n))
        R, piv = rref(G.tolist())
        if len(R) == k:
            return G


def scan(G, f1, f2, k, s):
    """B (caught slopes), spine (mutual witnesses), for any linear code."""
    n = G.shape[1]
    m = k + s
    pages, spine = set(), 0
    for S in combinations(range(n), m):
        cols = list(S)
        GS = [[int(G[i][c]) for c in cols] for i in range(G.shape[0])]
        Hs = nullspace(GS, m)               # dual of C|_S inside F^S
        if not Hs:
            continue
        u = [sum(h[j] * int(f1[cols[j]]) for j in range(m)) % Q for h in Hs]
        v = [sum(h[j] * int(f2[cols[j]]) for j in range(m)) % Q for h in Hs]
        if not any(u) and not any(v):
            spine += 1
            continue
        if not any(v):
            continue
        j0 = next(j for j in range(len(v)) if v[j])
        g = (-u[j0]) * pow(v[j0], Q - 2, Q) % Q
        if all((u[j] + g * v[j]) % Q == 0 for j in range(len(u))):
            pages.add(g)
    return len(pages), spine


def descended(rng, dom, n, k, h):
    """per-coset codeword family -- only meaningful on a smooth domain"""
    if h <= k or n % h:
        return None
    wv = [int(pow(int(x), h, Q)) for x in dom]
    ws = sorted(set(wv))
    out = []
    for _ in range(2):
        P = {(r, w): int(rng.integers(0, Q)) for r in range(k) for w in ws}
        out.append(np.array([sum(P[(r, wv[i])] * pow(int(dom[i]), r, Q)
                                 for r in range(k)) % Q
                             for i in range(n)], dtype=np.int64))
    return out[0], out[1]


def main():
    n, k = 16, 8
    dom_smooth = mk_domain(Q, n)
    rng = np.random.default_rng(2026)
    # a non-smooth MDS: RS on a random 16-subset of F_97^*
    pts = rng.choice(np.arange(1, Q), size=n, replace=False)
    dom_generic = np.array(sorted(int(x) for x in pts), dtype=np.int64)

    codes = {
        "RS / smooth mu_16": gen_rs(dom_smooth, k),
        "RS / random pts  ": gen_rs(dom_generic, k),
        "random linear    ": gen_random(n, k, rng),
    }
    print(f"n={n} k={k} q={Q}: three codes, identical parameters\n")
    for s in (2, 3):
        t = n - k - s
        mu = math.comb(n, t) / Q ** s
        floor = Q * (1 - math.exp(-mu))
        print(f"=== s={s}, t={t}: mu = C(n,t)q^-s = {mu:.4f},"
              f" entropy floor q(1-e^-mu) = {floor:.2f} ===")
        for name, G in codes.items():
            rs = np.random.default_rng(hash(name) % 2**31 + s)
            Bs = []
            for _ in range(120):
                f1, f2 = rs.integers(0, Q, n), rs.integers(0, Q, n)
                b, _ = scan(G, f1, f2, k, s)
                Bs.append(b)
            # adversarial: hill-climb from the best random start
            best_f = None
            bb = -1
            for _ in range(25):
                f1, f2 = rs.integers(0, Q, n), rs.integers(0, Q, n)
                b, _ = scan(G, f1, f2, k, s)
                if b > bb:
                    bb, best_f = b, (f1.copy(), f2.copy())
            f1, f2 = best_f
            for _ in range(120):
                g1, g2 = f1.copy(), f2.copy()
                (g1 if rs.integers(0, 2) else g2)[int(rs.integers(0, n))] \
                    = int(rs.integers(0, Q))
                b, _ = scan(G, g1, g2, k, s)
                if b >= bb:
                    f1, f2, bb = g1, g2, b
            print(f"  {name}: E[B] = {np.mean(Bs):6.3f}"
                  f"  (floor {floor:5.2f})   max_random = {max(Bs):3d}"
                  f"   hill-climb max = {bb:3d}")
        # the structured family, only definable on the smooth domain
        for hh in (16,):
            pass
        for label, dom, G in (("smooth", dom_smooth, codes["RS / smooth mu_16"]),
                              ("random-pts", dom_generic,
                               codes["RS / random pts  "])):
            rs = np.random.default_rng(7)
            r = descended(rs, dom, n, k, 8) if label == "smooth" else None
            if r is None:
                # apply the SAME algebraic recipe to the non-smooth points:
                # per-"coset" codewords using an artificial 4-class split
                rs2 = np.random.default_rng(7)
                cls = [i % 4 for i in range(n)]
                out = []
                for _ in range(2):
                    P = {(rr, w): int(rs2.integers(0, Q))
                         for rr in range(k) for w in range(4)}
                    out.append(np.array(
                        [sum(P[(rr, cls[i])] * pow(int(dom[i]), rr, Q)
                             for rr in range(k)) % Q for i in range(n)],
                        dtype=np.int64))
                r = (out[0], out[1])
            b, sp = scan(G, r[0], r[1], k, s)
            print(f"    structured family on {label:<11s}: B = {b:3d}"
                  f"  spine = {sp}")
        print()

    print(f"  runtime {time.time() - T0:.0f}s")


if __name__ == "__main__":
    main()
