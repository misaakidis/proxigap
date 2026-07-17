"""Link A smallest experiment (notes/linkA_quenched_transfer.md S3).

n=16, m=3 (deg<=2), excess g=1 (a=4): Lambda_a(r) = #codewords agreeing
with r on >= 4 of the 16 points of mu_16 in F_p, for p in {97, 193}
(both == 1 mod 16). Word classes: random / fiber r=f(x^4) / fiber
r=f(x^8) / even r(-x)=r(x) / odd r(-x)=-r(x). Reports:
  P-A: max and mean Lambda per class vs annealed baseline C(16,4)/p * p^0;
  P-B: split fraction of list-pair differences over mu_16 for top words;
  P-C: weight-4 accidental status of each prime (does p divide a
       non-forced weight-4 norm of Z[zeta_16]?).
"""
from __future__ import annotations

import sys
import time
from itertools import combinations_with_replacement, combinations

import numpy as np
import sympy as sp

N = 16
M = 3
A = 4  # agreement threshold = m + g, g = 1
NW = 300  # words per class


def primitive_root(p):
    return sp.primitive_root(p)


def build_domain(p):
    g = pow(primitive_root(p), (p - 1) // N, p)
    D = [pow(g, i, p) for i in range(N)]
    assert len(set(D)) == N
    return D


def eval_table(p, D):
    """E[x_idx, code_idx] for all p^3 codewords c0+c1 x+c2 x^2."""
    c = np.arange(p, dtype=np.int64)
    E = np.empty((N, p**3), dtype=np.uint8 if p < 256 else np.uint16)
    for i, x in enumerate(D):
        v = (c[:, None, None] + c[None, :, None] * x
             + c[None, None, :] * (x * x % p)) % p
        E[i] = v.reshape(-1)
    return E


def lam(E, r):
    acc = np.zeros(E.shape[1], dtype=np.uint8)
    for i in range(N):
        acc += (E[i] == r[i])
    return acc


def word_classes(p, D, rng):
    idx = {x: i for i, x in enumerate(D)}
    neg = [idx[(p - x) % p] for x in D]
    out = {}
    out["random"] = [rng.integers(0, p, N) for _ in range(NW)]
    for t, name in ((4, "fiber_x4"), (8, "fiber_x8")):
        ws = []
        for _ in range(NW):
            f = {}
            r = np.zeros(N, dtype=np.int64)
            for i, x in enumerate(D):
                key = pow(x, t, p)
                if key not in f:
                    f[key] = rng.integers(0, p)
                r[i] = f[key]
            ws.append(r)
        out[name] = ws
    for parity, name in ((1, "even"), (-1, "odd")):
        ws = []
        for _ in range(NW):
            r = np.full(N, -1, dtype=np.int64)
            for i in range(N):
                if r[i] == -1:
                    v = rng.integers(0, p)
                    r[i] = v
                    r[neg[i]] = v % p if parity == 1 else (p - v) % p
            ws.append(r)
        out[name] = ws
    return out


def split_fraction(p, D, E, r, cap=2000):
    """fraction of list pairs whose difference (deg<=2) splits over mu_16."""
    lams = lam(E, np.asarray(r))
    lst = np.nonzero(lams >= A)[0]
    if len(lst) < 2:
        return None, len(lst)
    Dset = set(D)
    pairs = list(combinations(lst[:80], 2))[:cap]
    nsplit = 0
    for ci, cj in pairs:
        d = [(ci // p**k - cj // p**k) % p for k in range(3)]
        c0, c1, c2 = d[0] % p, (d[1]) % p, (d[2]) % p
        roots = [x for x in D if (c0 + c1 * x + c2 * x * x) % p == 0]
        deg = 2 if c2 else (1 if c1 else 0)
        if deg > 0 and len(roots) >= deg:
            nsplit += 1
    return nsplit / len(pairs), len(lst)


def weight4_status(p):
    x = sp.symbols("x")
    phi = sp.cyclotomic_poly(N, x)
    hits = 0
    for e in combinations_with_replacement(range(N), 4):
        forced = any((e[a] - e[b]) % N == N // 2 and (e[c] - e[d]) % N == N // 2
                     for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)))
        if forced:
            continue
        Nv = abs(int(sp.resultant(phi, sum(x**k for k in e))))
        if Nv and Nv % p == 0:
            hits += 1
    return hits


def main(p):
    t0 = time.time()
    rng = np.random.default_rng(7)
    D = build_domain(p)
    E = eval_table(p, D)
    w4 = weight4_status(p)
    base = sp.binomial(N, A) / p  # annealed E[Lambda] leading term
    print(f"p={p}: weight-4 non-forced tuples hit by p: {w4}   "
          f"annealed E[Lambda]~{float(base):.1f}")
    for name, ws in word_classes(p, D, rng).items():
        vals = []
        best = None
        for r in ws:
            L = int((lam(E, np.asarray(r)) >= A).sum())
            vals.append(L)
            if best is None or L > best[0]:
                best = (L, r)
        frac, lsz = split_fraction(p, D, E, best[1])
        print(f"  {name:9s} maxL={max(vals):6d} meanL={np.mean(vals):9.1f} "
              f"| top word: |list|={lsz} split-frac={frac}")
    print(f"  [{time.time()-t0:.0f}s]")
    sys.stdout.flush()


if __name__ == "__main__":
    for p in [int(a) for a in sys.argv[1:]] or [97, 193]:
        main(p)
