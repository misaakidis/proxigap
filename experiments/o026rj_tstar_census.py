"""o026rj -- the first unbalanced pattern depth t* (section XXV: the first Gram radius is 4 t* - 4 up to unit corrections) censused
exhaustively: over all live chiral seven-sets at level 64, t* <= 16, every seven-set with t* > 16 contains an antipodal pair, the distribution
decays geometrically, and the maximum grows with the number of points and with the level (fold calculus section XXVI).

Setting.  Exponents j in Z/(n/2) (chiral k = 1 + 4j); s_t(d) = C(d, t) + (-1)^t C(d + t - 1, t) mod 2; t*(S) = min{t : sum over pairs of
s_t(j_i - j_j) is odd}; a set is live when no two exponents differ by n/4 modulo n/2 (no antipodal pair at level n).

Claims.
  (1) [T] level 64, N = 7, all C(32, 7) = 3,365,856 sets of which 1,464,320 are live: on live sets t* takes the values 4, 6, 8, 10, 12, 14, 16 with
          counts 720896, 360448, 212992, 81920, 40960, 24576, 22528 (ratios about 1/2, 3/5, 2/5, 1/2, 3/5, 9/10), maximum 16 attained first at
          (0, 1, 2, 3, 4, 6, 9); the 31,456 sets with t* > 16 all contain an antipodal pair.  Hence the first Gram radius of every live
          seven-set at 64 is at most 60 (up to the unit corrections of section XXV, which lower it).
  (2) [T] level 64, N = 5, all live sets: t* <= 24, maximum at (0, 2, 4, 8, 28); the bound is not monotone in N.
  (3) [T] samples of 200,000 live sets: N = 9 at 64 reaches t* = 42; N = 7 at 128 reaches t* = 32: the maximum grows with N and with the level.
Runtime: about 1 min.
"""
import itertools
import random
import time
from collections import Counter
from math import comb

TMAX = 80


def ext(d, t):
    return comb(d, t) if d >= 0 else (-1) ** t * comb(-d + t - 1, t)


def table(R):
    tab = {}
    for d in range(-R, R + 1):
        m = 0
        for t in range(1, TMAX + 1):
            if (ext(d, t) + ext(-d, t)) % 2:
                m |= 1 << t
        tab[d] = m
    return tab


def live(S, half):
    return all((a - b) % (2 * half) != half for a, b in itertools.combinations(S, 2))


def tstar(S, tab):
    m = 0
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            m ^= tab[S[i] - S[j]]
    return (m & -m).bit_length() - 1 if m else 0


def claim_1(tab):
    cnt, cnt_dead, worst, total = Counter(), Counter(), (0, None), 0
    for S in itertools.combinations(range(32), 7):
        total += 1
        t = tstar(S, tab)
        if live(S, 16):
            cnt[t] += 1
            if t > worst[0]:
                worst = (t, S)
        else:
            cnt_dead[t] += 1
    assert total == 3365856 and sum(cnt.values()) == 1464320
    assert dict(cnt) == {4: 720896, 6: 360448, 8: 212992, 10: 81920, 12: 40960, 14: 24576, 16: 22528}, dict(cnt)
    assert worst == (16, (0, 1, 2, 3, 4, 6, 9)), worst
    assert sum(v for t, v in cnt_dead.items() if t > 16) == 31456
    return dict(cnt)


def claim_2(tab):
    worst = (0, None)
    for S in itertools.combinations(range(32), 5):
        if live(S, 16):
            t = tstar(S, tab)
            if t > worst[0]:
                worst = (t, S)
    assert worst == (24, (0, 2, 4, 8, 28)), worst
    return worst


def claim_3(tab):
    out = {}
    for N, half in ((9, 16), (7, 32)):
        rng = random.Random(N * half)
        got, worst = 0, 0
        while got < 200000:
            S = sorted(rng.sample(range(2 * half), N))
            if not live(S, half):
                continue
            got += 1
            worst = max(worst, tstar(S, tab))
        out[(N, 2 * half * 2)] = worst
    assert out[(9, 64)] >= 42 and out[(7, 128)] >= 32, out
    return out


if __name__ == "__main__":
    t0 = time.time()
    tab = table(64)
    c1 = claim_1(tab)
    w2 = claim_2(tab)
    w3 = claim_3(tab)
    print(f"(1) live seven-sets at 64: t* distribution {c1}, max 16; dead sets carry every t* > 16; (2) five-sets: max t* {w2}; (3) sampled maxima {w3}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
