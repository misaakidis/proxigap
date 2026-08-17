"""ROUND 170 -- the certificate's looseness, decomposed: AM-GM (flatness) defect vs resultant index.

A relation d in p  <->  a sparse integer polynomial D(x) = sum d_i x^i, height <= 2, with
p | Res(D, Phi_{2h}) = prod_{j odd} D(zeta^j) = Norm_{Q(zeta)/Q}(D(zeta)).

The 2h-th roots of unity are the level-h backward orbit of the fixed point 1 under the fold
z -> z^2, and they equidistribute to the fold's Julia/equilibrium measure (uniform on the
circle).  So  log|Res| = h * <log|D|>  is a DISCRETE MAHLER MEASURE, and the known certificate is
exactly AM-GM applied to it:

    Parseval : (1/h) sum_j |D(zeta^j)|^2 = ||d||_2^2
    AM-GM    : prod_j |D(zeta^j)|^2 <= (||d||_2^2)^h
    p^2 <= Res^2 = prod_j |D|^2 <= (||d||_2^2)^h   =>   ||d||_2^2 >= p^{2/h}   [the certificate]

EQUALITY in AM-GM  <=>  |D| constant on the roots of unity  <=>  d has zero periodic
autocorrelation  <=>  d is a FLAT (perfect-autocorrelation) sequence.  So the certificate is
tight exactly on the flat-Littlewood locus, and its looseness splits EXACTLY as

    log2( ||d||^2 / cert )  =  [ AM-GM (flatness) defect  +  2 log2(Res/p) ] / h

This measures both terms for the ACTUAL shortest vectors of p, and compares their flatness
against random vectors of the same norm -- testing the campaign's standing belief that the short
vectors of p are flat Littlewood polynomials pinned to the Clifford torus.
"""
import math
import random
from itertools import product
from fractions import Fraction

H = 16                       # rank; n = 2H = 32, zeta of order 2H
NH = 2 * H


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


def root2h(p):
    for g in range(2, 1000):
        a = pow(g, (p - 1) // NH, p)
        if pow(a, NH, p) == 1 and pow(a, H, p) != 1:
            return a
    raise RuntimeError


def negacyclic_det(d):
    """Norm_{Q(zeta_{2H})/Q}( sum d_i zeta^i )  =  det of the skew-circulant matrix (exact)."""
    M = [[0] * H for _ in range(H)]
    for j in range(H):
        for i in range(H):
            k = i + j
            M[k % H][j] += d[i] * (-1 if k >= H else 1)
    # fraction-free Bareiss
    A = [row[:] for row in M]
    sign, prev = 1, 1
    for k in range(H - 1):
        if A[k][k] == 0:
            for r in range(k + 1, H):
                if A[r][k] != 0:
                    A[k], A[r] = A[r], A[k]
                    sign = -sign
                    break
            else:
                return 0
        for i in range(k + 1, H):
            for j in range(k + 1, H):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[H - 1][H - 1]


def shortest_relations(p, pw, cap=200):
    """all minimal-norm^2 relations with entries in {-2..2} (MITM), up to sign."""
    def build(idxs):
        tab = {}
        for vals in product((-2, -1, 0, 1, 2), repeat=len(idxs)):
            syn = sum(pw[i] * v for i, v in zip(idxs, vals)) % p
            nn = sum(v * v for v in vals)
            tab.setdefault(syn, []).append((nn, vals))
        return tab
    A = build(range(0, H // 2))
    B = build(range(H // 2, H))
    best, out = None, []
    for syn, la in A.items():
        lb = B.get((-syn) % p)
        if not lb:
            continue
        for na, va in la:
            for nb, vb in lb:
                nn = na + nb
                if nn == 0:
                    continue
                if best is None or nn < best:
                    best, out = nn, []
                if nn == best and len(out) < cap:
                    out.append(list(va) + list(vb))
    return best, out


def evals(d):
    """|D(zeta^j)| for the H primitive 2H-th roots of unity."""
    vs = []
    for j in range(1, NH, 2):
        th = 2 * math.pi * j / NH
        re = sum(d[i] * math.cos(th * i) for i in range(H))
        im = sum(d[i] * math.sin(th * i) for i in range(H))
        vs.append(math.hypot(re, im))
    return vs


def report(p):
    pw = [pow(root2h(p), i, p) for i in range(H)]
    cert = p ** (2.0 / H)
    nn, rels = shortest_relations(p, pw)
    print(f"\np = {p}   certificate ||d||^2 >= p^(2/{H}) = {cert:.3f}   "
          f"measured min ||d||^2 = {nn}   (loose by {nn/cert:.2f}x)")
    print(f"{'#':>3} {'Res/p':>10} {'flat max/min':>13} {'AM-GM defect (bits)':>20} "
          f"{'2log2(Res/p)':>13} {'check':>8}")
    seen = set()
    shown = 0
    for d in rels:
        key = tuple(d)
        if tuple(-x for x in d) in seen or key in seen:
            continue
        seen.add(key)
        R = abs(negacyclic_det(d))
        assert R % p == 0, "resultant must be divisible by p"
        v = evals(d)
        amgm = H * math.log2(nn) - 2 * math.log2(R)          # >= 0
        idx = 2 * math.log2(R // p) if R // p > 0 else 0.0
        lhs = math.log2(nn / cert)
        print(f"{shown:>3} {R//p:>10} {max(v)/min(v):>13.2f} {amgm:>20.2f} "
              f"{idx:>13.2f} {abs(lhs-(amgm+idx)/H):>8.1e}")
        shown += 1
        if shown >= 4:
            break
    # comparison: random {-2..2} vectors of the same norm^2
    rng = random.Random(11)
    ratios, defects = [], []
    tries = 0
    while len(ratios) < 400 and tries < 400000:
        tries += 1
        d = [0] * H
        rem = nn
        idxs = list(range(H))
        rng.shuffle(idxs)
        ok = True
        for i in idxs:
            if rem == 0:
                break
            c = rng.choice([1, 1, 1, 2]) if rem >= 4 else 1
            if c * c > rem:
                c = 1
            d[i] = rng.choice([-c, c])
            rem -= c * c
        if rem != 0 or sum(x * x for x in d) != nn:
            continue
        R = abs(negacyclic_det(d))
        if R == 0:
            continue
        v = evals(d)
        ratios.append(max(v) / min(v))
        defects.append(H * math.log2(nn) - 2 * math.log2(R))
    ratios.sort()
    defects.sort()
    print(f"    random {{-2..2}} vectors of the same norm^2 ({len(ratios)} samples):")
    print(f"      flat max/min   median {ratios[len(ratios)//2]:.2f}   "
          f"best(flattest) {ratios[0]:.2f}")
    print(f"      AM-GM defect   median {defects[len(defects)//2]:.2f} bits   "
          f"best {defects[0]:.2f} bits")


if __name__ == "__main__":
    for t in (10 ** 6, 10 ** 7, 10 ** 8, 10 ** 9):
        p = next(c for c in range(t, t + 2000000) if c % NH == 1 and is_prime(c))
        report(p)
