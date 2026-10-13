"""o026rl -- the tie lemma as an approximation of the sine unit: with x_0 = Psi and x_1 = delta Psi the Witt coordinates of section 224, the
minimal ghost terms at the second fold are x_0^4 and 2 x_1^2, a tie means v(x_0^2) = v(sqrt(-2) x_1), and the gain at the tie is 2 rho - n with

        rho(S) = v( x_0^2 - sqrt(-2) x_1 ) - v(x_1)  =  v( x_0^2 + sqrt(-2) x_1 ) - v(x_1)     (equal below 3n/2),

the closeness of Psi^2 / delta Psi to the sine unit sqrt(-2) = zeta_8 - zeta_8^(-1) beyond its own valuation; the half-turn cap of
section 222 is rho <= 3n/4, attained once on the orbit (framework section 225).

Setting.  Level n = 256 (Z[zeta_512]); the h = 2 ghost is the level-64 reading.  Off a tie, rho = min(2 v(Psi) - v(delta Psi), n/2):
below n/2 when the square is shallower (the conserved class; rho = n minus the margin v(delta) - 2 v(Psi) of section 222), exactly n/2 when
the derivation is shallower (the capped class); at a tie rho >= n/2 and the excess over n/2 is half the gain.

Claims.
  (1) [P] rho is the same for both signs whenever it is below 3n/2 (the two roots differ by 2 sqrt(-2), at 3n/2 relative to x_1); at a tie
          the gain v(w_2) - v(x_0^4) equals 2 rho - n; off a tie rho = min(2 v(Psi) - v(delta Psi), n/2).  Checked on the sixteen lift patterns.
  (2) [T] the sixteen lift patterns of (17, 33, 37, 49): rho = n/4 on eight (plain), n/2 on four (loss), and 160, 160, 176, 192 on the four
          accident patterns (gains 64, 64, 96, 128), i.e. 5n/8, 5n/8, 11n/16, 3n/4: the cap rho <= 3n/4 is attained exactly once.
  (3) [T] forty random chiral 7-sets below 512 and two-pair seeds read at 256, all live through level 64 (distinct and no antipodal pair at
          256, 128, 64; a coincidence at 64 is an event whose jump is the restriction rule's, not a tie): rho <= 3n/4 throughout, with the
          distribution reported: rho in {4, 16, 32, 64, 112}, no ties, all in the conserved class.
  (4) [C] the tie lemma: rho(S) <= 3n/4 for every configuration and level, i.e. Psi^2/delta Psi never agrees with the sine unit beyond three
          quarters of a turn; with section 223 this gives depth(n) <= Lucas order + n uniformly.
Runtime: about 10 s.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026rk_witt_vector import C, n, pw, term_vals, witt  # noqa: E402

R2 = C.sub(C.mono(n // 4), C.mono(-n // 4))  # sqrt(-2) = zeta_8 - zeta_8^-1, zeta_8 = zeta_512^64


def rho(ks):
    w, x = witt(ks)
    a = C.sub(pw(x[0], 2), C.mul(R2, x[1]))
    b = C.add(pw(x[0], 2), C.mul(R2, x[1]))
    v1, v2 = C.val(a) - C.val(x[1]), C.val(b) - C.val(x[1])
    tv = term_vals(w, x, 2)
    tie = tv[0] == tv[1]
    gain = (C.val(w[2]) - min(tv)) if C.val(w[2]) is not None else None
    return v1, v2, tie, gain, tv


def x0_of(ks):
    return witt(ks)[1][0]


def x1_of(ks):
    return witt(ks)[1][1]


def claims_1_2():
    assert C.mul(R2, R2) == C.scal(-2, C.mono(0))
    base = [1, 5, 9, 17, 33, 37, 49]
    out = Counter()
    for lifts in itertools.product((0, 1), repeat=4):
        ks = base[:3] + [k + 64 * b for k, b in zip(base[3:], lifts)]
        v1, v2, tie, gain, tv = rho(ks)
        assert v1 == v2 < 3 * n // 2
        if tie:
            assert gain == 2 * v1 - n
        else:
            assert gain == 0 and v1 == min(2 * C.val(x0_of(ks)) - C.val(x1_of(ks)), n // 2)
        out[v1] += 1
    assert dict(out) == {64: 8, 128: 4, 160: 2, 176: 1, 192: 1}, dict(out)
    return dict(out)


def seeds64(rng, count):
    cls = list(range(1, 128, 4))
    out = []
    while len(out) < count:
        a, b = rng.sample(cls, 2)
        pa, pb = (a, (a + 32) % 128), (b, (b + 32) % 128)
        if len({*pa, *pb}) < 4:
            continue
        rest = rng.sample([k for k in cls if k not in pa + pb], 3)
        ks = sorted(rest + list(pa) + list(pb))
        if all((x - y) % 128 != 64 for x, y in itertools.combinations(ks, 2)):
            out.append(ks)
    return out


def claim_3():
    rng = random.Random(225)
    sets = []

    def live_through_64(ks):
        return all((x - y) % (2 * L) not in (0, L) for L in (256, 128, 64) for x, y in itertools.combinations(ks, 2))

    while len(sets) < 40:
        ks = sorted(rng.sample(range(1, 512, 4), 7))
        if live_through_64(ks):
            sets.append(ks)
    sets += [ks for ks in seeds64(rng, 10) if live_through_64(ks)]
    dist, ties = Counter(), 0
    for ks in sets:
        v1, v2, tie, gain, tv = rho(ks)
        assert v1 == v2 <= 3 * n // 4, (ks, v1, v2)
        dist[v1] += 1
        ties += tie
    return dict(sorted(dist.items())), ties


if __name__ == "__main__":
    t0 = time.time()
    print("(1)(2) sixteen patterns, rho distribution:", claims_1_2())
    print("(3) forty random sets and ten seeds at 256: rho distribution and tie count:", claim_3())
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
