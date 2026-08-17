"""ROUND 177 section 2 -- the Mobius maps preserving mu_n form the DIHEDRAL group of order 2n.

This is the classification input for Theorem 177-B: every degree-2 rational map whose fibres pair
up mu_n has a deck involution in PGL_2 preserving mu_n, and the involutions of the stabiliser are
exactly x -> -x and x -> c/x (c in mu_n) -- 1 + n of them.  Hence R174's crystal list is complete.

A Mobius map is determined by the images of 3 points, so enumerate all n(n-1)(n-2) candidates
sending an ordered triple of mu_n to an ordered triple of mu_n and test set-preservation.
"""
import sys
import os
from itertools import permutations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prize_round174_involution_crystals_20260817 import is_prime, rootn


def comp(M, N, p):
    a, b, c, d = M
    e, f, g, h = N
    return ((a*e + b*g) % p, (a*f + b*h) % p, (c*e + d*g) % p, (c*f + d*h) % p)


def inv(M, p):
    a, b, c, d = M
    return (d % p, (-b) % p, (-c) % p, a % p)


def to_std(a, b, c, p):
    """the Mobius map sending (a,b,c) -> (0,1,infinity)."""
    return ((b - c) % p, (-a * (b - c)) % p, (b - a) % p, (-c * (b - a)) % p)


def mobius_from(pts3, imgs3, p):
    A = to_std(*pts3, p)
    B = to_std(*imgs3, p)
    M = comp(inv(B, p), A, p)
    a, b, c, d = M
    return None if (a * d - b * c) % p == 0 else M


def apply(M, x, p):
    a, b, c, d = M
    den = (c * x + d) % p
    return None if den == 0 else (a * x + b) * pow(den, p - 2, p) % p


if __name__ == "__main__":
    for n in (8, 16, 32):
        p = next(q for q in range(10 ** 4, 10 ** 4 + 40000) if q % n == 1 and is_prime(q))
        L = [pow(rootn(p, n), i, p) for i in range(n)]
        Ls, seen = set(L), set()
        rot = inv_ = other = 0
        base = (L[0], L[1], L[2])
        for imgs in permutations(L, 3):
            M = mobius_from(base, imgs, p)
            if M is None:
                continue
            img = {apply(M, x, p) for x in L}
            if None in img or img != Ls:
                continue
            a, b, c, d = M
            for t in range(1, p):                     # normalise the representative
                if (a * t) % p == 1:
                    M = ((a*t) % p, (b*t) % p, (c*t) % p, (d*t) % p)
                    break
            else:
                iv = pow(c if c else b, p - 2, p)
                M = ((a*iv) % p, (b*iv) % p, (c*iv) % p, (d*iv) % p)
            if M in seen:
                continue
            seen.add(M)
            if M[1] == 0 and M[2] == 0:
                rot += 1
            elif M[0] == 0 and M[3] == 0:
                inv_ += 1
            else:
                other += 1
        invols = sum(1 for M in seen
                     if all(apply(M, apply(M, x, p), p) == x for x in L)
                     and any(apply(M, x, p) != x for x in L))
        print(f"n={n:>3} p={p}: |stabiliser| = {len(seen)} (2n = {2*n});  "
              f"rotations {rot}, inversions {inv_}, OTHER {other};  "
              f"involutions {invols} (predicted 1+n = {1+n})")
