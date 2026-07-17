"""Link A experiment v2: subset/interpolation algorithm (the excess-
collinearity bijection as code).

Lambda_a(r) for a = m+g via enumeration of (m+g)-subsets of mu_n:
interpolate r on m points, accept iff the remaining g points match.
Cost C(n, m+g) * poly(m) per word, independent of p -- unlocks m >= 5
where the P-B split test is sharp (differences of degree <= m-1 need
m-1 roots in mu_n to split).

Validates against verify_linkA.py at m=3 (codeword enumeration).
"""
from __future__ import annotations

import sys
import time
from itertools import combinations

import numpy as np
import sympy as sp

N = 16
NW = 300


def build_domain(p):
    g = pow(sp.primitive_root(p), (p - 1) // N, p)
    return [pow(g, i, p) for i in range(N)]


def interp_coeffs(xs, ys, p):
    """Newton interpolation -> coefficient tuple mod p (deg < len(xs))."""
    k = len(xs)
    dd = list(ys)
    for j in range(1, k):
        for i in range(k - 1, j - 1, -1):
            dd[i] = (dd[i] - dd[i - 1]) * pow(xs[i] - xs[i - j], p - 2, p) % p
    # expand Newton form to monomial coefficients
    coeffs = [0] * k
    coeffs[0] = dd[k - 1]
    for j in range(k - 2, -1, -1):
        # multiply by (x - xs[j]) and add dd[j]
        new = [0] * k
        for i in range(k - 1):
            new[i + 1] = (new[i + 1] + coeffs[i]) % p
            new[i] = (new[i] - coeffs[i] * xs[j]) % p
        new[0] = (new[0] + dd[j]) % p
        coeffs = new
    return tuple(coeffs)


def lam_set(r, D, p, m, g):
    """set of codewords (coeff tuples, deg<m) agreeing on >= m+g points."""
    a = m + g
    out = set()
    idxs = range(N)
    for S in combinations(idxs, a):
        xs = [D[i] for i in S[:m]]
        ys = [int(r[i]) for i in S[:m]]
        c = interp_coeffs(xs, ys, p)
        ok = True
        for i in S[m:]:
            v = 0
            for cf in reversed(c):
                v = (v * D[i] + cf) % p
            if v != int(r[i]):
                ok = False
                break
        if ok:
            out.add(c)
    return out


def word_classes(p, D, rng):
    idx = {x: i for i, x in enumerate(D)}
    neg = [idx[(p - x) % p] for x in D]
    out = {"random": [rng.integers(0, p, N) for _ in range(NW)]}
    for t, name in ((4, "fiber_x4"),):
        ws = []
        for _ in range(NW):
            f, r = {}, np.zeros(N, dtype=np.int64)
            for i, x in enumerate(D):
                key = pow(x, t, p)
                f.setdefault(key, rng.integers(0, p))
                r[i] = f[key]
            ws.append(r)
        out[name] = ws
    for parity, name in ((1, "even"), (-1, "odd")):
        ws = []
        for _ in range(NW):
            r = np.full(N, -1, dtype=np.int64)
            for i in range(N):
                if r[i] == -1:
                    v = int(rng.integers(0, p))
                    r[i] = v
                    r[neg[i]] = v if parity == 1 else (p - v) % p
            ws.append(r)
        out[name] = ws
    return out


def split_fraction(lst, D, p, m, cap=3000):
    lst = sorted(lst)[:100]
    pairs = list(combinations(lst, 2))[:cap]
    if not pairs:
        return None
    nsplit = 0
    for c1, c2 in pairs:
        d = [(u - v) % p for u, v in zip(c1, c2)]
        deg = max((i for i, cf in enumerate(d) if cf), default=-1)
        if deg <= 0:
            continue
        roots = 0
        for x in D:
            v = 0
            for cf in reversed(d[:deg + 1]):
                v = (v * x + cf) % p
            roots += (v == 0)
        nsplit += (roots >= deg)
    return nsplit / len(pairs)


def main(p, m, g):
    t0 = time.time()
    rng = np.random.default_rng(7)
    D = build_domain(p)
    print(f"p={p} m={m} g={g} (a={m+g}):")
    for name, ws in word_classes(p, D, rng).items():
        vals, best = [], None
        for r in ws:
            L = lam_set(r, D, p, m, g)
            vals.append(len(L))
            if best is None or len(L) > len(best):
                best = L
        frac = split_fraction(best, D, p, m)
        print(f"  {name:9s} maxL={max(vals):5d} meanL={np.mean(vals):8.1f} "
              f"| top split-frac={frac}")
    print(f"  [{time.time()-t0:.0f}s]")
    sys.stdout.flush()


if __name__ == "__main__":
    args = [int(a) for a in sys.argv[1:]]
    p, m, g = (args + [97, 3, 1])[:3]
    main(p, m, g)
