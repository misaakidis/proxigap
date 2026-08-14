#!/usr/bin/env python3
r"""BC BAND CENSUS: reveal the Band Conjecture's shape and try to refute it.

BC claims: #MCA-bad slopes per line <= P(n) in the band, uniformly in the
field.  Experiments cannot prove it; they can (i) measure the law it would
have (max-B vs n; extremal lines' identity), (ii) verify field-uniformity,
(iii) ADVERSARIALLY attack it (hill-climb for lines that blow up -- a
refutation would be just as decisive as support).

REGISTERED PREDICTIONS (before running):
  P1 (n-scaling):  max-B in the band grows like O(n) -- NOT with q.
  P2 (q-flatness): the skeleton pencils' counts (17, 16 at n=16, a=5) are
      IDENTICAL at every admissible field, arbitrarily large.
  P3 (extremality / crystallographic maximum principle): adversarial
      hill-climbing from random starts does not beat the best structured
      (torsion-aligned) lines by more than O(1); best-found lines have
      elevated m2 (near-torsion structure).
FORKS: any hill-climb result growing with q, or beating structured lines
by a large factor, endangers BC and its witnesses become the primary
objects.  All three predictions landing = BC's shape established
empirically: max-B = Theta(n), extremizers torsion-aligned, q-uniform --
converting BC into the sharp finite claim "torsion pencils are extremal",
the cleaner target for the Mann/rigidity route.

Engine: hash-based bad-slope evaluation, O(n q log(nq)) per line --
~1000x faster than the CW-matrix engine, cross-checked against it.
"""
import sys
import time

import numpy as np


def mr_prime(nv):
    if nv < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if nv % p == 0:
            return nv == p
    d, r = nv - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, nv)
        if x in (1, nv - 1):
            continue
        for _ in range(r - 1):
            x = x * x % nv
            if x == nv - 1:
                break
        else:
            return False
    return True


def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def domain(q, n):
    w = pow(primitive_root(q), (q - 1) // n, q)
    return np.array([pow(w, i, q) for i in range(n)], dtype=np.int64)


def fits_line(f, A, dom, q):
    """Does a deg<2 poly match f on all of A?  (k = 2 throughout.)"""
    if len(A) <= 2:
        return True
    x0, x1 = int(A[0]), int(A[1])
    d0, d1 = int(dom[x0]), int(dom[x1])
    v = ((int(f[x1]) - int(f[x0])) * pow((d1 - d0) % q, q - 2, q)) % q
    u = (int(f[x0]) - v * d0) % q
    for x in A[2:]:
        if (u + v * int(dom[x])) % q != int(f[x]) % q:
            return False
    return True


def bad_count(f1, f2, dom, q, a):
    """#MCA-bad slopes at threshold a, k=2, via incidence hashing."""
    n = len(dom)
    inv = np.array([pow(int(x), q - 2, q) for x in dom], dtype=np.int64)
    u = np.arange(q, dtype=np.int64)
    B = 0
    for g in range(q):
        val = (f1 + g * f2) % q
        keys = np.concatenate(
            [u * q + ((val[x] - u) * inv[x]) % q for x in range(n)])
        uniq, cnt = np.unique(keys, return_counts=True)
        cand = uniq[cnt >= a]
        isbad = False
        for key in cand:
            uu, vv = int(key) // q, int(key) % q
            cw = (uu + vv * dom) % q
            A = np.nonzero(cw == val)[0]
            if len(A) < a:
                continue
            if not (fits_line(f1, A, dom, q) and fits_line(f2, A, dom, q)):
                isbad = True
                break
        if isbad:
            B += 1
    return B


def m2_of(f, dom, q):
    """Max codeword agreement of f (k=2), via the same hashing."""
    n = len(dom)
    inv = np.array([pow(int(x), q - 2, q) for x in dom], dtype=np.int64)
    u = np.arange(q, dtype=np.int64)
    keys = np.concatenate(
        [u * q + ((f[x] - u) * inv[x]) % q for x in range(n)])
    _, cnt = np.unique(keys, return_counts=True)
    return int(cnt.max())


def mono(a_, dom, q):
    return np.array([pow(int(x), a_, q) for x in dom], dtype=np.int64)


def main():
    rng = np.random.default_rng(31)
    t0 = time.time()

    # cross-check the fast engine against known exp6 numbers
    q, n = 97, 16
    dom = domain(q, n)
    chk = bad_count(mono(9, dom, q), mono(4, dom, q), dom, q, 5)
    print(f"engine cross-check: skel(9,4) at (q=97, n=16, a=5): B = {chk}"
          f"  (exp6 measured 17; must match)")
    assert chk == 17

    print()
    print("=" * 100)
    print("(A) n-SCALING of max-B in the band (q = 97, k = 2; band"
          " thresholds around exact Johnson sqrt(2n))")
    print("=" * 100)
    print(f"    {'n':>4} {'a':>3} {'best structured':>16} {'which':>14}"
          f" {'best of 40 random':>18} {'n+1':>5}")
    for n_ in (8, 16, 32):
        dom_ = domain(q, n_)
        exps = [(n_ // 2 + 1, n_ // 4), (n_ // 2 + 3, n_ // 4),
                (n_ - 3, n_ // 4), (n_ // 2 + 2, n_ // 2 - 2)]
        aj = int(np.ceil(np.sqrt(2 * n_)))
        for a_ in (aj - 1, aj):
            bestS, whichS = -1, ""
            for (ea, eb) in exps:
                if ea >= n_ or eb >= n_ or ea == eb:
                    continue
                b = bad_count(mono(ea, dom_, q), mono(eb, dom_, q),
                              dom_, q, a_)
                if b > bestS:
                    bestS, whichS = b, f"({ea},{eb})"
            bestR = max(bad_count(rng.integers(0, q, n_),
                                  rng.integers(0, q, n_), dom_, q, a_)
                        for _ in range(40))
            print(f"    {n_:>4} {a_:>3} {bestS:>16} {whichS:>14}"
                  f" {bestR:>18} {n_ + 1:>5}")

    print()
    print("=" * 100)
    print("(B) q-FLATNESS: skeleton counts at (n=16, a=5) across every"
          " admissible field up to 1500")
    print("=" * 100)
    rows = []
    for p in range(97, 1500, 16):
        if p % 16 != 1 or not mr_prime(p):
            continue
        dom_ = domain(p, 16)
        b1 = bad_count(mono(9, dom_, p), mono(4, dom_, p), dom_, p, 5)
        b2 = bad_count(mono(13, dom_, p), mono(4, dom_, p), dom_, p, 5)
        rows.append((p, b1, b2))
    print("    p : B(skel(9,4)), B(skel(13,4)) --",
          " ".join(f"{p}:{b1},{b2}" for p, b1, b2 in rows))
    flat = len({(b1, b2) for _, b1, b2 in rows}) == 1
    print(f"    field-independent across {len(rows)} fields: {flat}")

    print()
    print("=" * 100)
    print("(C) ADVERSARIAL HILL-CLIMB for max-B (n=16, a=5; 1500 mutations"
          " per start; trying to refute BC)")
    print("=" * 100)
    print(f"    {'q':>5} {'start':>12} {'B start':>8} {'B best':>7}"
          f" {'m2(f2) best':>12} {'m2 typical':>11}")
    for q_ in (97, 257):
        dom_ = domain(q_, 16)
        m2typ = int(np.median([m2_of(rng.integers(0, q_, 16), dom_, q_)
                               for _ in range(20)]))
        starts = [("random", rng.integers(0, q_, 16),
                   rng.integers(0, q_, 16)),
                  ("skeleton", mono(9, dom_, q_), mono(4, dom_, q_)),
                  ("skel+noise", (mono(9, dom_, q_)
                                  + rng.integers(0, q_, 16)) % q_,
                   mono(4, dom_, q_))]
        for nm, f1s, f2s in starts:
            f1, f2 = f1s.copy() % q_, f2s.copy() % q_
            b = bad_count(f1, f2, dom_, q_, 5)
            b0 = b
            for it in range(1500):
                which = rng.integers(0, 2)
                pos = int(rng.integers(0, 16))
                new = int(rng.integers(0, q_))
                tgt = f1 if which == 0 else f2
                old = int(tgt[pos])
                tgt[pos] = new
                nb = bad_count(f1, f2, dom_, q_, 5)
                if nb >= b:
                    b = nb
                else:
                    tgt[pos] = old
            print(f"    {q_:>5} {nm:>12} {b0:>8} {b:>7}"
                  f" {m2_of(f2, dom_, q_):>12} {m2typ:>11}")
    print(f"\n  total runtime {time.time() - t0:.0f}s")
    print("  FORKS: P1 = column comparison in (A); P2 = flat flag in (B);"
          " P3 = hill-climb best vs structured best in (C).")


if __name__ == "__main__":
    main()
