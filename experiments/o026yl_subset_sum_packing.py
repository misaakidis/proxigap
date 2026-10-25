#!/usr/bin/env python3
"""O026 §226 — Johnson packing for subset-sum fibers and its field-size limit.

Claims:
  (1) [P] If distinct r-subsets in each fiber of a sum map have Johnson
      distance at least D, disjoint Johnson balls give at least
      sum_{i <= floor((D-1)/2)} C(r,i) C(s-r,i) distinct sums.
  (2) [T] The bound is attained by a two-fiber synthetic code in J(6,3).
  (3) [T] At p=65537, the KKH sign-separated family in the order-8 subgroup
      has exactly 2^r C(4,r) distinct sums for r=1..4.
  (4) [D] With s=log_2(n), p=n^3 and the norm threshold ell^(s/2)<p,
      only relation lengths ell<64 are excluded. The resulting Johnson ball
      at s=256 is smaller than n, hence this packing route is polylogarithmic
      in n for fixed beta, not n^tau.

Runtime: under one second. No external dependencies.
"""
from itertools import combinations, product
from math import comb


def johnson_distance(a, b):
    return len(a - b)


def johnson_ball_volume(s, r, radius):
    return sum(comb(r, i) * comb(s - r, i) for i in range(radius + 1))


def check_packing(fibers, s, r):
    """Check the packing conclusion using the minimum within-fiber distance."""
    colliding_distances = [
        johnson_distance(a, b)
        for fiber in fibers
        for a, b in combinations(fiber, 2)
    ]
    if not colliding_distances:
        assert len(fibers) == comb(s, r)
        return None, len(fibers)

    minimum_distance = min(colliding_distances)
    radius = (minimum_distance - 1) // 2
    volume = johnson_ball_volume(s, r, radius)
    layer = set(combinations(range(s), r))
    for fiber in fibers:
        balls = []
        for center in fiber:
            ball = {
                point for point in layer
                if johnson_distance(set(center), set(point)) <= radius
            }
            balls.append(ball)
        assert all(not (balls[i] & balls[j])
                   for i in range(len(balls)) for j in range(i))
        assert len(fiber) * volume <= comb(s, r)
    assert len(fibers) >= volume
    return minimum_distance, volume


def prime_subgroup_generator(p, s):
    for a in range(2, p):
        g = pow(a, (p - 1) // s, p)
        if pow(g, s, p) == 1 and pow(g, s // 2, p) != 1:
            return g
    raise AssertionError("no element of the requested 2-power order")


def main():
    # A sharp Johnson-packing example: two disjoint triples have distance 3.
    layer = [frozenset(x) for x in combinations(range(6), 3)]
    first_fiber = {frozenset((0, 1, 2)), frozenset((3, 4, 5))}
    fibers = [first_fiber] + [{x} for x in layer if x not in first_fiber]
    d, volume = check_packing(fibers, 6, 3)
    assert d == 3 and volume == 10 and len(fibers) == 19
    print("J(6,3): two distance-3 triples have disjoint radius-1 balls of size 10")

    # Exact finite instance of the KKH sign-separated sum family.
    p, s = 65537, 8
    g = prime_subgroup_generator(p, s)
    G = [pow(g, i, p) for i in range(s)]
    assert len(set(G)) == s and p > s ** (s // 2)
    representatives = G[: s // 2]
    for r in range(1, s // 2 + 1):
        sums = {
            sum(sign * representatives[i] for i, sign in zip(indices, signs)) % p
            for indices in combinations(range(s // 2), r)
            for signs in product((1, -1), repeat=r)
        }
        expected = (2 ** r) * comb(s // 2, r)
        assert len(sums) == expected
    print("F_65537, subgroup order 8: sign-separated sums attain 2^r*C(4,r)")

    # Scaling audit: n=2^s and beta=3 are used only to evaluate the asymptotic
    # threshold; the illustrative p=n^beta need not itself be prime.
    beta, s = 3, 256
    max_excluded_terms = (1 << (2 * beta)) - 1  # ell^(s/2) < (2^s)^beta
    assert max_excluded_terms == 63
    # A 2d-term equal-weight collision is excluded for d <= 31, so min
    # Johnson distance is at least 32 and the guaranteed radius is 15.
    radius = 15
    volume = johnson_ball_volume(s, s // 2, radius)
    assert volume.bit_length() < s  # volume < 2^s = n (already tau = 1)
    assert volume <= (radius + 1) * (s ** (2 * radius))
    print(f"polynomial-field scale: relation cutoff={max_excluded_terms}; "
          f"J({s},{s//2}) radius={radius}; log2(volume)<{volume.bit_length()} < log2(n)={s}")
    print("PASS")


if __name__ == "__main__":
    main()
