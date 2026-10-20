"""Burnside count of G0-orbits (= affine-group orbits meeting the slice) of the coset-padded families at N = 64:
T = C_r (a full mu_16-coset of mu_64 inside the even class, r in {0, 2} mod 4) + X (|X| = 16 - |R| points of the other even coset)
+ Y (s odd points), |T| = 30; and the stabiliser-trivial count."""
import sys
N = 64
def fixed_subsets(points, perm, k):
    seen = set(); poly = [1] + [0] * k
    for p in points:
        if p in seen: continue
        L = 0; x = p
        while x not in seen: seen.add(x); x = perm(x); L += 1
        new = poly[:]
        for d in range(k, L - 1, -1): new[d] += poly[d - L]
        poly = new
    return poly[k]
for s in (3, 4, 5):
    nx = 30 - 16 - s; tot = 0; n_sets = 0
    odd = [k for k in range(N) if k % 2]
    for u in range(1, N, 2):
        for b in range(0, N, 2):
            perm = lambda k, u=u, b=b: (u * k + b) % N
            if b % 4: continue
            for r in (0, 2):
                other = [k for k in range(N) if k % 4 == (r + 2) % 4]
                tot += fixed_subsets(other, perm, nx) * fixed_subsets(odd, perm, s)
    from math import comb
    n_sets = 2 * comb(16, nx) * comb(32, s)
    print("s=%d: coset-padded family: %d sets in the slice, %d G0-orbits (sets/1024 = %.1f)" % (s, n_sets, tot // 1024, n_sets / 1024))
