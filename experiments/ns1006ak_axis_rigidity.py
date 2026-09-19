"""Rigidity on a mirror axis, by trigonometry (the cross of axes of the sketch).  Axis = the x-axis; a chord with midpoint direction S and half-width D
(units pi/n, s = d mod 2) meets the axis at rho = cos D / cos S.   PROPOSITION: cos D1 cos S2 = cos D2 cos S1  (both chords off the vertices +-1, not diameters,
not parallel to the axis)  iff  (S2, D2) = (+-S1, +-D1)  - the chord itself or its mirror image.  Proof: product-to-sum gives four cosines at multiples of pi/n,
which are Q-independent, so they cancel in pairs; the pairings give: same chord, mirror image, or D = +-S (the chord passes through the vertex +-1).
Checked exactly (by grouping the values of rho to 1e-12) for n = 16, 32, 64, together with the product-formula duality
     sum over twists g of log2 |rho^g| = v(rho) = v(2 cos D) - v(2 cos S)  (2-adic radius; v(1 - zeta_n) = 1)."""
import math, collections, itertools
def v2(k, n):
    k %= n
    return None if k == 0 else (k & -k)
def run(n):
    h = n // 2; pts = collections.defaultdict(set); dual_ok = 0; tested = 0
    for a in range(n):
        for b in range(a + 1, n):
            s, d = a + b, b - a                      # S = pi s/n, D = pi d/n
            if (s % n) == h or d == h: continue      # parallel to the axis (cos S = 0) / a diameter
            if a == 0 or a == h or b == h: continue  # through the vertices +-1
            if (s % n) == 0: continue                # perpendicular to the axis: its own mirror image
            rho = math.cos(math.pi * d / n) / math.cos(math.pi * s / n)
            pts[round(rho, 10)].add((min(a, (-b) % n), ) + tuple(sorted(((a, b), tuple(sorted(((-a) % n, (-b) % n)))))))
            # duality: sum_g log2|rho^g| over odd g mod 2n (twists of xi = e^{i pi/n}), halved for the real subfield of degree n/2 ... use v in zeta_n units
            tot = sum(math.log2(abs(math.cos(math.pi * g * d / n) / math.cos(math.pi * g * s / n))) for g in range(1, 2 * n, 2)) / 2   # n/2 embeddings
            val = (v2(d + h, n) or 0) - (v2(s + h, n) or 0)
            tested += 1; dual_ok += abs(tot - val) < 1e-6
    worst = max(len({m[1:] for m in v}) for v in pts.values())
    print(f"n={n}: {len(pts)} distinct axis points from {tested} chords; largest number of mirror pairs through one point: {worst};  duality holds for {dual_ok}/{tested}")
    assert worst == 1
for n in (16, 32, 64): run(n)
