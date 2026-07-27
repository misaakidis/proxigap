#!/usr/bin/env python3
"""The shape cap at growing w.

SETUP.  Syndrome E_w(S) = (p_1, ..., p_w), the first w power sums.  Blocks are cosets of mu_{d0}
with d0 = least power of two exceeding w.  Fix a SHAPE (r_2, ..., r_{m-w+1}) in mu_n^{m-w} and put

      S  =  { x, r_2 x, ..., r_{m-w+1} x }  u  { y_1, ..., y_{w-1} }          (|S| = m)
      R_k  =  1 + sum_j r_j^k                                                  (k = 1..w)

Then p_k = x^k R_k + sum_i y_i^k, so with q_k(x) := p_k - x^k R_k the y's have power sums
q_1, ..., q_w.  But there are only w-1 of them, so q_1..q_{w-1} DETERMINE the multiset {y_i}
(Newton), and the w-th equation becomes a single consistency condition in x:

      q_w(x)  =  N_w( q_1(x), ..., q_{w-1}(x) )

where N_w is the Newton relation expressing the w-th power sum of w-1 variables in terms of the
first w-1.  Giving q_k weight k makes N_w weighted-homogeneous of weight w, and deg_x q_k = k, so:

      *** the condition is a polynomial of degree w in x -- INDEPENDENT OF m. ***

      ==>  at most w subsets S per (shape, syndrome), for every m.

w = 2 recovers the earlier quadratic: q_2 = q_1^2 gives x^2(R_1^2 + R_2) - 2 p_1 R_1 x + (p_1^2-p_2).
w = 3: 2 q_3 = 3 q_1 q_2 - q_1^3, leading coefficient -(2R_3 + 3R_1R_2 + R_1^3).

The DEGENERACY is the vanishing of that leading coefficient, a weighted-homogeneous D_w(R_1..R_w);
equivalently (-R_1, ..., -R_w) are the first w power sums of some multiset of w-1 elements.

This script measures (A) the cap for w = 2,3,4 and several m, and (B) the degeneracy locus at
m >= 5, which random shape sampling CANNOT reach (it is codimension 1, so a fraction ~1/p of
shapes) -- an omission in the earlier w=2 note, which only ever sampled degenerate shapes at m = 4.

Usage:  python3 cap_at_growing_w.py cap <n> <wmax>
        python3 cap_at_growing_w.py degen <n> <mmax>
"""
import sys
from itertools import combinations
from collections import defaultdict
import random

from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu


def window(n):
    return [q for q in range(n * n + 1, 4 * n * n, n) if isprime(q)]


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def blocks_of(U, p, d0):
    """cosets of mu_{d0} inside mu_n."""
    n = len(U)
    g = None
    for x in U:                       # find an element of order exactly d0
        o = 1
        y = x
        while y != 1:
            y = y * x % p
            o += 1
        if o == d0:
            g = x
            break
    if g is None:
        return []
    sub = [pow(g, k, p) for k in range(d0)]
    seen, out = set(), []
    for x in U:
        if x in seen:
            continue
        c = frozenset(x * s % p for s in sub)
        seen |= c
        out.append(c)
    return out


def psums(S, p, w):
    return tuple(sum(pow(x, k, p) for x in S) % p for k in range(1, w + 1))


def cap(n, wmax):
    p = window(n)[0]
    U = [int(x) for x in mu(n, p)]
    rng = random.Random(7)
    print(f"n = {n}, p = {p}     cap predicted = w, independent of m")
    print(f"{'w':>3} {'d0':>4} {'m':>3} {'shapes':>7} {'max/(shape,z) ALL':>18} "
          f"{'BLOCK-FREE':>12} {'predicted':>10}")
    for w in range(2, wmax + 1):
        d0 = d0_of(w)
        B = blocks_of(U, p, d0)
        for m in range(w + 1, w + 5):
            if m - w + 1 > n:
                continue
            worst = worstbf = 0
            ns = 0
            for _ in range(40):
                rs = [rng.choice(U) for _ in range(m - w)]
                ball, bbf = defaultdict(set), defaultdict(set)
                for x in U:
                    E = [x] + [x * r % p for r in rs]
                    if len(set(E)) != m - w + 1:
                        continue
                    Es = set(E)
                    rest = [u for u in U if u not in Es]
                    for Y in combinations(rest, w - 1):
                        S = frozenset(E) | frozenset(Y)
                        if len(S) != m:
                            continue
                        z = psums(S, p, w)
                        ball[z].add(S)
                        if not any(b <= S for b in B):
                            bbf[z].add(S)
                if not ball:
                    continue
                ns += 1
                worst = max(worst, max(len(v) for v in ball.values()))
                if bbf:
                    worstbf = max(worstbf, max(len(v) for v in bbf.values()))
            print(f"{w:3d} {d0:4d} {m:3d} {ns:7d} {worst:18d} {worstbf:12d} {w:10d}")
            sys.stdout.flush()


def degen(n, mmax):
    """w = 2: CONSTRUCT degenerate shapes (R_1^2 + R_2 = 0) at m >= 5 and test blockiness."""
    p = window(n)[0]
    U = [int(x) for x in mu(n, p)]
    Us = set(U)
    B = blocks_of(U, p, 4)
    rng = random.Random(11)
    inv2 = (p + 1) // 2
    print(f"n = {n}, p = {p}, w = 2, d0 = 4     CONSTRUCTED degenerate shapes R_1^2 + R_2 = 0")
    print(f"{'m':>3} {'degen shapes found':>19} {'max/(shape,z)':>14} {'all over-counts blocky?':>24}")
    for m in range(4, mmax + 1):
        found = 0
        worst = 0
        blocky = True
        for _ in range(4000):
            rs = [rng.choice(U) for _ in range(m - 3)]          # free part of the shape
            A = (1 + sum(rs)) % p
            Bq = (1 + sum(r * r for r in rs)) % p
            # (A+s)^2 + Bq + s^2 = 0  ->  2 s^2 + 2 A s + (A^2 + Bq) = 0
            disc = (4 * A * A - 8 * (A * A + Bq)) % p
            r = pow(disc, (p + 1) // 4, p) if p % 4 == 3 else tonelli(disc, p)
            if r is None:
                continue
            for sgn in (r, (-r) % p):
                s = (-2 * A + sgn) % p * inv2 % p * inv2 % p * 2 % p
                s = ((-2 * A + sgn) * pow(4, p - 2, p)) % p
                if s not in Us:
                    continue
                shape = rs + [s]
                R1 = (1 + sum(shape)) % p
                R2 = (1 + sum(t * t for t in shape)) % p
                if (R1 * R1 + R2) % p != 0:
                    continue
                found += 1
                buck = defaultdict(set)
                for x in U:
                    E = [x] + [x * t % p for t in shape]
                    if len(set(E)) != m - 1:
                        continue
                    Es = set(E)
                    for y in U:
                        if y in Es:
                            continue
                        S = frozenset(E) | {y}
                        buck[psums(S, p, 2)].add(S)
                if buck:
                    mx = max(len(v) for v in buck.values())
                    worst = max(worst, mx)
                    for z, Ss in buck.items():
                        if len(Ss) > 2 and any(not any(b <= S for b in B) for S in Ss):
                            blocky = False
                if found >= 12:
                    break
            if found >= 12:
                break
        print(f"{m:3d} {found:19d} {worst:14d} {str(blocky):>24}")
        sys.stdout.flush()


def tonelli(a, p):
    a %= p
    if a == 0:
        return 0
    if pow(a, (p - 1) // 2, p) != 1:
        return None
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    mm, c, t, r = s, pow(z, q, p), pow(a, q, p), pow(a, (q + 1) // 2, p)
    while t != 1:
        i, t2 = 0, t
        while t2 != 1:
            t2 = t2 * t2 % p
            i += 1
        b = pow(c, 1 << (mm - i - 1), p)
        mm, c = i, b * b % p
        t, r = t * c % p, r * b % p
    return r


if __name__ == "__main__":
    if sys.argv[1] == "cap":
        cap(int(sys.argv[2]), int(sys.argv[3]))
    else:
        degen(int(sys.argv[2]), int(sys.argv[3]))
