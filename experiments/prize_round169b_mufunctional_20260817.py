"""ROUND 169b -- the EXACT first-collision weight: the mu functional.

R166/168 used  ||d||^2 <= 4m  as the condition for a relation d to create a weight-m collision.
That is loose.  Exact analysis: if u,u' are ternary of equal weight m and d = u-u', then on each
coordinate

    d_i = +-2  ->  (u_i,u'_i) = (+-1,-+1) : contributes 1 to BOTH weights
    d_i = +-1  ->  contributes 1 to exactly ONE of the two weights
    d_i =  0   ->  contributes equally

so with  c(d) = #{|d_i|=2},  o(d) = #{|d_i|=1}:

  (P)  a same-weight collision exists ONLY IF o(d) is EVEN      [parity lemma]
  (M)  the smallest weight at which d realises a collision is   mu(d) = c(d) + o(d)/2

and since ||d||^2 = 4c + o,   mu(d) >= ||d||^2/4  with equality IFF d is all-(+-2),
i.e. iff d = 2d' with d' a TERNARY relation (2 is invertible mod p).

CONSEQUENCE:  first collision weight  m* = min_{d != 0} mu(d),  and the minimiser is driven by
the shortest ternary relation.  Verify by direct MITM enumeration.
"""
import sys
from itertools import product
import numpy as np

H = 16
HALF = H // 2


def is_prime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def root32(p):
    for g in range(2, 500):
        a = pow(g, (p - 1) // 32, p)
        if pow(a, 32, p) == 1 and pow(a, 16, p) != 1:
            return a
    raise RuntimeError


def analyse(p):
    al = root32(p)
    pw = [pow(al, i, p) for i in range(H)]
    cert = p ** (2.0 / H)

    # ---- half tables: syn -> [min mu with o even, min mu with o odd], mu in half-integers*2
    def build(idxs, alphabet):
        tab = {}
        for vals in product(alphabet, repeat=len(idxs)):
            c = sum(1 for v in vals if abs(v) == 2)
            o = sum(1 for v in vals if abs(v) == 1)
            mu2 = 2 * c + o                      # 2*mu, integer
            syn = sum(pw[i] * v for i, v in zip(idxs, vals)) % p
            slot = tab.get(syn)
            if slot is None:
                slot = [None, None]
                tab[syn] = slot
            par = o & 1
            if slot[par] is None or mu2 < slot[par]:
                slot[par] = mu2
        return tab

    A = build(range(0, HALF), (-2, -1, 0, 1, 2))
    B = build(range(HALF, H), (-2, -1, 0, 1, 2))
    best = None
    for syn, sa in A.items():
        sb = B.get((-syn) % p)
        if sb is None:
            continue
        for par in (0, 1):
            if sa[par] is None or sb[par] is None:
                continue
            mu2 = sa[par] + sb[par]
            if mu2 == 0:
                continue                          # the zero vector
            if best is None or mu2 < best:
                best = mu2
    mu_min = best / 2.0

    # ---- shortest ternary relation (weight = norm^2)
    def build3(idxs):
        tab = {}
        for vals in product((-1, 0, 1), repeat=len(idxs)):
            w = sum(1 for v in vals if v)
            syn = sum(pw[i] * v for i, v in zip(idxs, vals)) % p
            if syn not in tab or w < tab[syn]:
                tab[syn] = w
        return tab
    A3, B3 = build3(range(0, HALF)), build3(range(HALF, H))
    wmin = None
    for syn, wa in A3.items():
        wb = B3.get((-syn) % p)
        if wb is None:
            continue
        w = wa + wb
        if w == 0:
            continue
        if wmin is None or w < wmin:
            wmin = w

    # ---- true lambda_1 over {-2..2} (min norm^2), for reference
    def buildn(idxs):
        tab = {}
        for vals in product((-2, -1, 0, 1, 2), repeat=len(idxs)):
            nn = sum(v * v for v in vals)
            syn = sum(pw[i] * v for i, v in zip(idxs, vals)) % p
            if syn not in tab or nn < tab[syn]:
                tab[syn] = nn
        return tab
    An, Bn = buildn(range(0, HALF)), buildn(range(HALF, H))
    lam = None
    for syn, na in An.items():
        nb = Bn.get((-syn) % p)
        if nb is None:
            continue
        nn = na + nb
        if nn == 0:
            continue
        if lam is None or nn < lam:
            lam = nn

    return dict(p=p, cert=cert, lam1sq=lam, mu_min=mu_min, tern_w=wmin)


if __name__ == "__main__":
    targets = [10 ** 6, 10 ** 7, 10 ** 8, 10 ** 9, 4 * 10 ** 9, 2 * 10 ** 10, 10 ** 11]
    print(f"{'p':>14} {'cert p^(2/16)':>14} {'lam1^2 meas':>12} {'lam1^2/cert':>12} "
          f"{'min mu = m*':>12} {'min tern wt':>12} {'||.||^2/4':>10}")
    rows = []
    for t in targets:
        p = next(c for c in range(t, t + 2000000) if c % 32 == 1 and is_prime(c))
        r = analyse(p)
        rows.append(r)
        tw = r['tern_w'] if r['tern_w'] is not None else '-'
        print(f"{r['p']:>14} {r['cert']:>14.2f} {r['lam1sq']:>12} "
              f"{r['lam1sq']/r['cert']:>12.2f} {r['mu_min']:>12} {str(tw):>12} "
              f"{r['lam1sq']/4:>10.2f}")
    print("\nm* (=min mu) vs the naive threshold lam1^2/4, and vs min ternary weight:")
    for r in rows:
        tw = r['tern_w'] if r['tern_w'] is not None else 99
        print(f"  p={r['p']:>12}: m*={r['mu_min']:>5}   naive lam1^2/4={r['lam1sq']/4:>6.2f}   "
              f"ternary wt={str(r['tern_w']):>4}   gain over naive = "
              f"{r['mu_min']/(r['lam1sq']/4):.2f}x")
