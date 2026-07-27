#!/usr/bin/env python3
"""G-DICT settled: Lambda_max is a STRICT lower bound on the RS list size.

objects.md line 18 calls Lambda_max a "reparameterization of the list face
[exact]", attributed by notes/core_object.md to "the interpolation/Prony
bijection".  Proxigap/Domain/Dictionary.lean proves one direction of that
bijection:

    with received word  f = -sigma_{M0}|_{mu_n}  (minus the locator of any
    m-subset M0), the syndrome fibre over E_w(M0) IS the list of codewords of
    RS[F, mu_n, k] at agreement m = k + w.

Hence Lambda_max(m, m-k) <= max_f |Lambda(RS_k, delta, f)|.

This script checks that direction numerically AND refutes the reverse.

RESULT (p=97, n=16, k=2, w=2, m=4):

    Lambda_max                    = 4
    max over ALL locator words    = 4     <- the theorem, confirmed
    an explicit received word f   = 7     <- STRICTLY MORE

    f = [3, 9, 20, 17, 78, 81, 26, 70, 4, 56, 66, 33, 57, 82, 1, 11]
    (indices are exponents: pts[i] = g^i with g the least element of order 16)

    7 codewords g(x) = a*x + b, each agreeing with f on exactly 4 of the 16
    points, pairwise meeting in at most k-1 = 1 point:

        (a,b) = (36,46)  on {3,4,5,9}      (41,59)  on {0,4,7,14}
                (43,83)  on {2,10,11,13}   (52,48)  on {0,2,8,9}
                (80,76)  on {1,8,10,12}    (81,88)  on {1,7,9,11}
                (89,55)  on {2,6,7,15}

    Since the largest fibre has only 4 members, those 7 agreement sets cannot
    all share an E_w-syndrome -- at least 4 distinct syndromes occur.  That is
    the mechanism: for a locator word the prefix is monic of degree exactly m,
    so the cofactor is 1 and the agreement set determines the syndrome; for a
    general word the cofactor has degree n-1-m and varies, so the codewords'
    agreement sets satisfy w f-DEPENDENT linear conditions instead of carrying
    one common syndrome.

CONSEQUENCE.  Lower bounds on Lambda_max transfer to the grand challenge
(the condensate, CAP.FALSE, the capacity deficit).  UPPER bounds do not:
IT.INJECTIVITY, block elimination and the B=4 milestone bound Lambda_max, and
Lambda_max is not the challenge quantity.
"""
from itertools import combinations, product
from collections import Counter


def generator(p, n):
    for x in range(2, p):
        o, y = 1, x % p
        while y != 1:
            y = y * x % p
            o += 1
        if o == n:
            return x
    return None


def lambda_max(p, pts, m, w):
    c = Counter()
    for S in combinations(range(len(pts)), m):
        c[tuple(sum(pow(pts[i], r, p) for i in S) % p for r in range(1, w + 1))] += 1
    return max(c.values())


def code_list(p, pts, k, m, f):
    """All (coeffs, agreement set) with agreement >= m, by brute force."""
    out = []
    for cs in product(range(p), repeat=k):
        A = [i for i, x in enumerate(pts)
             if sum(c * pow(x, j, p) for j, c in enumerate(cs)) % p == f[i]]
        if len(A) >= m:
            out.append((cs, tuple(A)))
    return out


def locator_word(p, pts, M):
    """f(x) = -prod_{y in M} (x - y), the word of the Dictionary.lean bijection."""
    out = []
    for x in pts:
        v = 1
        for j in M:
            v = v * (x - pts[j]) % p
        out.append((-v) % p)
    return out


WITNESS = [3, 9, 20, 17, 78, 81, 26, 70, 4, 56, 66, 33, 57, 82, 1, 11]


def main():
    p, n, k, w = 97, 16, 2, 2
    m = k + w
    g = generator(p, n)
    pts = [pow(g, i, p) for i in range(n)]

    L = lambda_max(p, pts, m, w)
    print(f"p={p} n={n} k={k} w={w} m={m}   generator g={g}")
    print(f"  Lambda_max(m,w)                 = {L}")

    loc = max(len(code_list(p, pts, k, m, locator_word(p, pts, M)))
              for M in combinations(range(n), m))
    print(f"  max over ALL locator words      = {loc}   "
          f"({'confirms' if loc == L else 'CONTRADICTS'} Dictionary.lean)")

    lst = code_list(p, pts, k, m, WITNESS)
    print(f"  the witness word                = {len(lst)}   "
          f"({'STRICTLY MORE' if len(lst) > L else 'no'})")
    for cs, A in lst:
        print(f"      g(x) = {cs[1]}*x + {cs[0]}   agrees on {len(A)} pts {A}")

    syns = {tuple(sum(pow(pts[i], r, p) for i in A) % p for r in range(1, w + 1))
            for _, A in lst}
    print(f"  distinct E_w syndromes among those {len(lst)} agreement sets: {len(syns)}")
    print("  (a locator word would force all of them equal -- see Dictionary.lean)")


if __name__ == "__main__":
    main()
