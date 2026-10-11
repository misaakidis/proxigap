"""o026no -- the zeros of the five-point cofactor are universal collapse zeros, so the five-point lemma says "no accidents", and the
collision-free conjecture H (every zero of g at a chord level) would give the octave rule outright (framework section 202).

Setting (section 200).  g_k(pi) = Psi((1 + pi)^k) along the integer exponent vector k; a zero rho has effective level 1/v2(rho); the depth
at level m counts the zeros by min(1, m/level).  The finest chord of a configuration is d = max 2^v2(k_a - k_b).

Claims.
  (1) [P] a chord factor's zeros.  x_i + x_j = x_i (1 + (1 + pi)^D), D = k_j - k_i, b = v2(D): its zeros in the disk are pi = zeta - 1 with
          zeta^D = -1 and zeta of 2-power order, i.e. the 2^b primitive 2^(b+1)-th roots of unity, each at level 2^b.  So the chord
          contributes exactly 2^b zeros, all at level 2^b (its own depth).
  (2) [T] the five-point cofactor is universal.  With g_5 = 2i prod (x_i + x_j) H_5 (section 199), the zeros of g_5 minus the chord zeros of
          (1) are the same on every five-point set tested (25 at 64, 10 at 128): order 3 at 0, then 3 at level 1, 6 at level 2, 8 at level 4,
          20 in all.  These are collapse zeros at the 8th roots of unity: H_5 has no zero that depends on the configuration.
  (3) [D] the five-point lemma (v(H_5) = 20 at every level) is exactly this: all twenty cofactor zeros lie at level <= 4.  Every zero of g_5
          is then at a chord level or at a collapse level <= 4, so the five-point certificate has no accidents, at any level.
  (4) [T] / [C] H: a configuration without quarter-turn pairs has every zero of g at level <= max(4, d).  Checked on 12 seven-point sets at
          64 (top zero level = d = 16 on all) and 2 at 128 (top zero level <= d).  Given H, a collision-free X (d <= n/4) has no zero in
          (n/2, n], so the twist-free law holds at X and at X^2 and the fold conserves the excess exactly (section 200 claim 3): H implies (O)
          for collision-free folds.  With quarter-turn pairs H fails (clusters at 48 > 32 and 152 > 128, sections 200 and 194).
Runtime: about 30 s.
"""
import itertools
import random
import sys
from collections import Counter
from fractions import Fraction

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import o026nl_one_power_series as nl  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def zero_levels(ks, M):
    jmin, j0, segs = nl.polygon(nl.series(ks, M))
    z = Counter()
    for L, s in segs:
        if s:
            z[1 / s] += L
    return jmin, z


def claim_2():
    out = Counter()
    for n, cnt, M in ((64, 25, 200), (128, 10, 260)):
        rng = random.Random(n + 1)
        for _ in range(cnt):
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 5)]
            jmin, z = zero_levels(ks, M)
            for a, b in itertools.combinations(ks, 2):
                d = 2 ** v2((a - b) % (2 * n))
                z[Fraction(d)] -= d
            rest = {k: v for k, v in z.items() if v}
            assert jmin == 3 and rest == {1: 3, 2: 6, 4: 8}, (ks, jmin, rest)
            out[n] += 1
    return dict(out)


def claim_4():
    out = []
    for n, cnt, M in ((64, 12, 300), (128, 2, 560)):
        rng = random.Random(n + 23)
        done = 0
        while done < cnt:
            ks = [k + n * rng.randint(0, 1) for k in rng.sample(range(1, n, 4), 7)]
            if any((a - b) % n == n // 2 for a, b in itertools.combinations(ks, 2)):
                continue
            done += 1
            jmin, z = zero_levels(ks, M)
            d = max(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(ks, 2))
            top = max(z)
            assert top <= max(4, d), (ks, top, d)
            if n == 64:
                assert top == d == 16
            out.append((n, int(top), d))
    return Counter(out)


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(2) five-point cofactor zeros universal (0^3, level 1: 3, level 2: 6, level 4: 8) on {claim_2()} sets by level")
    print(f"(4) H on collision-free seven-point sets, (level, top zero level, finest chord): {dict(claim_4())}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
