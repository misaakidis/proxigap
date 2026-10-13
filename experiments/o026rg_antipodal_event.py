"""o026rg -- the antipodal event: when a seven-point configuration contains an antipodal pair its certificate factors exactly through the
five-point certificate of the rest, five-point certificates have no excess, so the seven-point excess over the chord floor is a constant plus a
DIFFERENCE OF FLOORS, E(rest) - floor(S), which is a difference of star sums and is capped by the chord tree strictly below two turns
(fold calculus section XXIV).

Setting.  Level n = 64, chiral points k = 1 mod 4 on the 128-gon; chord depth 2^v2(k_i - k_j) (= n for an antipodal pair); E(T) the sum of
chord depths of T; floor(S) = min over five-point committees of E; depth = v(G) - n in level units.  For S = {x, -x} + rest:
G_7(S) = -y(x)^4 G_5(rest) (section 116) and depth_5(rest) = E(rest) + 20 (section 202), v(y^4) = 8.

Claims.
  (1) [P] on sixty random one-antipodal-pair configurations: depth_5(rest) = E(rest) + 20 and depth(S) = depth_5(rest) + 8 exactly, so
          excess(S) := depth(S) - floor(S) = 28 + (E(rest) - floor(S)).
  (2) [P] floor(S) = min( E(rest), min over 4-subsets Q of rest [star(x, Q) + E(Q)], min over 3-subsets T [n + 2 star(x, T) + E(T)] ), since a
          chord to -x equals the chord to x below one turn and the antipodal chord is one turn; checked on the same sets.
  (3) [T] the caps at 64, by enumeration: star(p, Q) over 4-subsets Q with no antipodal pair among the five lies in [16, 72] (the tree: one
          partner at n/2, two at n/4, one at n/8; chiral chords are at least 4), and the seven-chord sum star(y4, T) + star(y5, T) + chord(y4, y5)
          is at most 128; hence E(rest) - floor(S) <= max(72 - 16, 128 - n - 24) = 56 and excess(S) <= 84 < 2n = 128 for EVERY one-antipodal-pair
          configuration at 64 (observed maximum 76 on the sample).  For general n the tree gives star <= 9n/8 and the same bound
          28 + 9n/8 - 16 < 2n.
Runtime: about 6 s.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

n = 64
M = 2 * n


def v2(x):
    return (x & -x).bit_length() - 1


def chord(a, b):
    d = (a - b) % M
    return None if d == 0 else (n if d == n else 2 ** v2(d))


def E(T):
    return sum(chord(a, b) for a, b in itertools.combinations(T, 2))


def star(p, T):
    return sum(chord(p, t) for t in T)


def floor7(ks):
    return min(E(S) for S in itertools.combinations(ks, 5))


def claims_1_2(count=60):
    C = Cyc(n)
    rng = random.Random(31)
    cls = list(range(1, M, 4))
    mx = 0
    done = 0
    while done < count:
        x = rng.choice(cls)
        rest = rng.sample([k for k in cls if k not in (x, (x + n) % M)], 5)
        if any((a - b) % M == n for a, b in itertools.combinations(rest + [x], 2)):
            continue
        S = sorted(rest + [x, (x + n) % M])
        g = C.val(C.G(S))
        if g is None:
            continue
        d, d5, Er, fl = g - n, C.val(C.G(rest)) - n, E(rest), floor7(S)
        assert d5 == Er + 20 and d == d5 + 8
        f2 = min([Er] + [star(x, Q) + E(Q) for Q in itertools.combinations(rest, 4)] + [n + 2 * star(x, T) + E(T) for T in itertools.combinations(rest, 3)])
        assert fl == f2, (S, fl, f2)
        mx = max(mx, d - fl)
        done += 1
    assert mx == 76, mx
    return mx


def claim_3():
    cls = list(range(1, M, 4))
    smax, smin = 0, 10 ** 9
    for p in cls[:4]:
        others = [k for k in cls if k != p and (k - p) % M != n]
        for Q in itertools.combinations(others, 4):
            if any((a - b) % M == n for a, b in itertools.combinations(Q, 2)):
                continue
            s = star(p, Q)
            smax, smin = max(smax, s), min(smin, s)
    best = 0
    for T in itertools.combinations(cls, 3):
        if any((a - b) % M == n for a, b in itertools.combinations(T, 2)):
            continue
        rem = [k for k in cls if k not in T and all((k - t) % M != n for t in T)]
        for y4, y5 in itertools.combinations(rem, 2):
            if (y4 - y5) % M == n:
                continue
            best = max(best, star(y4, T) + star(y5, T) + chord(y4, y5))
    assert (smax, smin, best) == (72, 16, 128), (smax, smin, best)
    bound = max(smax - smin, best - n - 2 * 12)
    assert bound == 56 and 28 + bound < 2 * n
    return bound


if __name__ == "__main__":
    t0 = time.time()
    mx = claims_1_2()
    b = claim_3()
    print(f"(1)(2) excess = 28 + E(rest) - floor(S) on 60 one-antipodal-pair sets, max excess {mx}; (3) caps: star in [16, 72], seven-chord max 128, so excess <= 28 + {b} = {28 + b} < 2n = {2 * n}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
