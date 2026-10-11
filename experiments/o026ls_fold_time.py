"""o026ls -- the dynamic picture with the fold as time: the fold is the binary shift, the excess is a conserved quantity between
collisions, collisions are explicit, and every accident is the shadow of the configuration's first collision (framework section 168).

Claims.
  (1) [P] the fold is the shift.  Halving the level keeps the integer exponents and reduces them mod 2n' = n: the top bit of each exponent (its
          lift) is erased.  A pair with difference D, v2(D) = b, has energy 2^b in its own units at every level until it turns antipodal, after
          t = m - b folds from level n = 2^m: energy = n 2^(-t), a discounted collision clock.  Checked on random pairs.
  (2) [T] conservation.  On 80 fold chains from level 256 down to 16 (60 random seven-point configurations and 20 with a planted top quad, random
          lifts), every fold step at which no pair becomes antipodal or coincident leaves the excess v(G) - 28 - n - E_min exactly unchanged
          (58 steps); all changes happen at collision events, where section 116 factors the certificate explicitly, and the certificate dies
          only with at least two antipodal pairs.  (The peer's exhaustive test at 128 -> 64, section 166, has the same shape: deviation 0 outside
          the event and transient classes.)
  (3) [T] the lift law is a corollary.  The fold erases the lifts, so a configuration whose excess equals its fold's cannot depend on its lifts.
          On 100 random seven-point configurations at level 128 with no quarter-turn pair (no collision at the next fold), all 8 tested lift
          patterns give the same excess, equal to the fold's excess at 64.  Lifts can act only one fold before a collision, i.e. on seeds and
          newborns, which is where section 162 found them (equality configurations are two-quarter-turn-pair seeds).
Runtime: about 1 min.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ic_cauchy_binet import energy  # noqa: E402

CS = {n: Cyc(n) for n in (16, 32, 64, 128, 256)}


def v2(x):
    return (x & -x).bit_length() - 1


def claim_1():
    rng = random.Random(1)
    for _ in range(200):
        m = rng.randint(4, 8)
        n = 2 ** m
        a, b = rng.randrange(1, 2 * n, 4), rng.randrange(1, 2 * n, 4)
        D = (a - b) % (2 * n)
        if D % n == 0:
            continue
        bb = v2(D)
        t = m - bb
        for s in range(t):
            ns = n >> s
            assert 2 ** v2((a - b) % (2 * ns)) == 2 ** bb and (a - b) % (2 * ns) not in (0, ns)
        assert (a - b) % (2 * (n >> t)) == (n >> t) and 2 ** bb == n * 2.0 ** (-t)


def state(ks, n):
    C = CS[n]
    anti = sum(1 for a, b in itertools.combinations(ks, 2) if (a - b) % (2 * n) == n)
    coinc = sum(1 for a, b in itertools.combinations(ks, 2) if (a - b) % (2 * n) == 0)
    v = C.val(C.G([k % (2 * n) for k in ks]))
    if v is None:
        return None, anti, coinc
    if anti or coinc:
        return "event", anti, coinc
    Emin = min(energy(B, n) for B in itertools.combinations(ks, 5))
    return v - 28 - n - Emin, anti, coinc


def claim_2():
    rng = random.Random(256)
    cases = [[k + 256 * rng.randint(0, 1) for k in rng.sample(range(1, 256, 4), 7)] for _ in range(60)]
    for _ in range(20):
        a = rng.choice([4, 5, 6])
        c = rng.randrange(1, 256, 4)
        sub = [(c + e1 * (1 << a) + e2 * 128) % 256 for e1 in (0, 1) for e2 in (0, 1)]
        rest = rng.sample([k for k in range(1, 256, 4) if k not in sub], 3)
        cases.append([k + 256 * rng.randint(0, 1) for k in sub + rest])
    quiet = 0
    for ks in cases:
        prev = None
        for n in (256, 128, 64, 32, 16):
            st, anti, coinc = state(ks, n)
            if st is None:
                assert anti >= 2, (ks, n)
                break
            if isinstance(prev, int) and isinstance(st, int):
                assert st == prev, (ks, n, prev, st)
                quiet += 1
            prev = st
    assert quiet == 58, quiet
    return quiet


def claim_3():
    rng = random.Random(128)
    n = 128
    done = 0
    while done < 100:
        cls = rng.sample(range(1, n, 4), 7)
        if any((a - b) % n == n // 2 for a, b in itertools.combinations(cls, 2)):
            continue
        Emin = min(energy(B, n) for B in itertools.combinations(cls, 5))
        Emin2 = min(energy(B, n // 2) for B in itertools.combinations(cls, 5))
        if any((a - b) % n == 0 for a, b in itertools.combinations([k % n for k in cls], 2)):
            continue
        fold = CS[64].val(CS[64].G([k % 128 for k in cls])) - 28 - 64 - Emin2
        excs = set()
        for _ in range(8):
            ks = [k + n * rng.randint(0, 1) for k in cls]
            excs.add(CS[128].val(CS[128].G(ks)) - 28 - n - Emin)
        assert excs == {fold}, (cls, excs, fold)
        done += 1
    return done


if __name__ == "__main__":
    import time

    t0 = time.time()
    claim_1()
    print("(1) the fold erases the top bit; pair energy n 2^(-t) is conserved until the pair turns antipodal at fold t = m - v2(D)")
    print(f"(2) excess conserved on all {claim_2()} collision-free fold steps of 80 chains 256 -> 16; changes only at collisions")
    print(f"(3) lift law as corollary: {claim_3()} configurations at 128 without quarter-turn pairs: lift-independent excess equal to the fold's")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
