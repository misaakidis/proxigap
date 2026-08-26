#!/usr/bin/env python3
"""R546 probe — does the (8,2) cell open up at n = 64 in structured families?

Object: pair-free U, |U| = 8, e_2(U) = 0  (equivalently e_1(U)^2 = e_1(pi U)).
Families scanned exhaustively (up to rotation, which acts on solutions):
  F1: U = A  u  zeta^s A          -> e_2(U) = 0  <=>  e_1(A)^2 = -e_2(A)(x^s + x^-s)
  F2: U = A  u  zeta^s conj(A)    -> e_2(U) = beta + x^{2s} s_-1(beta) + x^s e_1 s_-1(e_1)
with A a pair-free 4-set containing address 0 (rotation gauge), all arithmetic exact
in Z[x]/(x^{h}+1).  Any hit is verified as a full pair-free 8-set with e_2 = 0.
"""
import sys
from itertools import combinations


def run(n):
    h = n // 2

    def shift(vec, c):
        c %= n
        s = 1
        if c >= h:
            c -= h
            s = -1
        out = [0] * h
        for i in range(h):
            v = vec[i]
            if v:
                j = i + c
                if j < h:
                    out[j] += s * v
                else:
                    out[j - h] -= s * v
        return out

    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    def neg(a):
        return [-x for x in a]

    def mul(a, b):
        out = [0] * h
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    if bj:
                        k = i + j
                        if k < h:
                            out[k] += ai * bj
                        else:
                            out[k - h] -= ai * bj
        return out

    def conj_vec(a):
        # sigma_{-1}: x^c -> x^{-c}
        out = [0] * h
        out[0] = a[0]
        for i in range(1, h):
            # x^{-i} = -x^{h-i}
            out[h - i] -= a[i]
        return out

    def mon(c):
        return shift([1] + [0] * (h - 1), c)

    zero = [0] * h

    def e12(addrs):
        p1, p2 = zero[:], zero[:]
        for a in addrs:
            t = mon(a)
            p2 = add(p2, mul(t, p1))
            p1 = add(p1, t)
        return p1, p2

    def pair_free(addrs):
        s = set(addrs)
        return len(s) == len(addrs) and all((c + h) % n not in s for c in s)

    classes = list(range(1, h))       # antipode classes other than 0's
    hits = []
    tested = 0
    for cls in combinations(classes, 3):
        for signs in range(8):
            A = [0] + [cls[t] + h * ((signs >> t) & 1) for t in range(3)]
            if not pair_free(A):
                continue
            tested += 1
            e1, e2 = e12(A)
            alpha = mul(e1, e1)
            gamma = mul(e1, conj_vec(e1))
            ce2 = conj_vec(e2)
            for s in range(1, n):
                # F1: alpha + e2*(x^s + x^{-s}) = 0
                if add(alpha, add(shift(e2, s), shift(e2, -s))) == zero:
                    B = [(a + s) % n for a in A]
                    U = A + B
                    if pair_free(U):
                        hits.append(("F1", sorted(U)))
                # F2: e2 + x^{2s} conj(e2) + x^s e1*conj(e1) = 0
                if add(e2, add(shift(ce2, 2 * s), shift(gamma, s))) == zero:
                    B = [(s - a) % n for a in A]
                    U = A + B
                    if pair_free(U):
                        hits.append(("F2", sorted(U)))
    print(f"n={n}: {tested} base 4-sets scanned x {n-1} shifts x 2 families; "
          f"hits: {len(hits)}")
    for fam, U in hits[:10]:
        e1, e2 = e12(U)
        print(f"  {fam} U={U}  e_2 == 0: {e2 == zero}")


if __name__ == "__main__":
    for n in [int(a) for a in sys.argv[1:]] or [32, 64]:
        run(n)
