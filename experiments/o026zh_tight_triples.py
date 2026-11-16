#!/usr/bin/env python3
"""o026zh -- Euclid's axiom for a pencil: three bad challenges sharing k agreement points have collinear codewords.

Harness for notes/INDEPENDENT_SCROLL_PICTURE_20261116.md section 15.  Runtime about 2 seconds,
standard library only, seeded.  RS[k] on N points of F_p; a challenge z is bad at agreement a
if u + z v agrees with a codeword P_z on a set A_z of at least a points.

[P] (any evaluation set, any field, any challenges).
(i)  If |A_1 n A_2 n A_3| >= k for three distinct bad challenges, then
     (z_2 - z_3) P_1 + (z_3 - z_1) P_2 + (z_1 - z_2) P_3 = 0: it has degree < k and vanishes on
     the triple intersection, because sum (z_2 - z_3)(u + z_1 v) = 0 identically.
(ii) If P_l = P_0 + z_l V for l in a set I of challenges, then u = P_0 and v = V on at least
     a - (N - a)/(|I| - 1) points.

Claims encoded by the asserts ([T], N = 10, k = 2, p = 31, a = 6, the smooth-like domain
{g^i} and a random domain, 60 seeded pencils each with a planted pair of codewords on 5 points, one fewer than a):
every triple of bad challenges with a common agreement set of at least k points satisfies (i),
and every maximal collinear class satisfies the bound (ii).

The prize is not proved.
"""
import itertools
import random

p, N, k, a = 31, 10, 2, 6


def interp(pts):                       # the polynomial of degree < 2 through two points
    (x1, y1), (x2, y2) = pts
    s = (y1 - y2) * pow(x1 - x2, -1, p) % p
    return ((y1 - s * x1) % p, s)


def bad(X, u, v):
    out = {}
    for z in range(p):
        w = [(u[i] + z * v[i]) % p for i in range(N)]
        best = None
        for i, j in itertools.combinations(range(N), 2):
            c = interp([(X[i], w[i]), (X[j], w[j])])
            A = frozenset(m for m in range(N) if (c[0] + c[1] * X[m]) % p == w[m])
            if len(A) >= a and (best is None or len(A) > len(best[1])):
                best = (c, A)
        if best:
            out[z] = best
    return out


if __name__ == "__main__":
    rnd = random.Random(5)
    for label in ("geometric domain", "random domain"):
        triples = classes = 0
        for _ in range(60):
            X = [pow(3, i, p) for i in range(N)] if label.startswith("geo") else rnd.sample(range(1, p), N)
            P0 = (rnd.randrange(p), rnd.randrange(p))
            V = (rnd.randrange(p), rnd.randrange(p))
            S = set(rnd.sample(range(N), 5))
            u = [(P0[0] + P0[1] * X[i]) % p if i in S else rnd.randrange(p) for i in range(N)]
            v = [(V[0] + V[1] * X[i]) % p if i in S else rnd.randrange(p) for i in range(N)]
            B = bad(X, u, v)
            for z1, z2, z3 in itertools.combinations(sorted(B), 3):
                if len(B[z1][1] & B[z2][1] & B[z3][1]) >= k:
                    for e in range(k):
                        assert ((z2 - z3) * B[z1][0][e] + (z3 - z1) * B[z2][0][e] + (z1 - z2) * B[z3][0][e]) % p == 0
                    triples += 1
            zs = sorted(B)
            if len(zs) >= 3:
                z1, z2 = zs[0], zs[1]
                Vl = tuple((B[z1][0][e] - B[z2][0][e]) * pow(z1 - z2, -1, p) % p for e in range(k))
                Pl = tuple((B[z1][0][e] - z1 * Vl[e]) % p for e in range(k))
                I = [z for z in zs if all((Pl[e] + z * Vl[e] - B[z][0][e]) % p == 0 for e in range(k))]
                Z = [i for i in range(N) if (Pl[0] + Pl[1] * X[i]) % p == u[i] and (Vl[0] + Vl[1] * X[i]) % p == v[i]]
                if len(I) >= 2:
                    assert len(Z) * (len(I) - 1) >= a * (len(I) - 1) - (N - a), (len(Z), len(I))
                    classes += 1
        assert triples > 0 and classes > 0
        print(f"{label}: {triples} tight triples collinear, {classes} collinear classes satisfy the agreement bound")
    print("PASS")
