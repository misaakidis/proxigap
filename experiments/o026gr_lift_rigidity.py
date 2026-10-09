"""o026gr -- rigidity of the certificate's valuation: census at level 32, saturation at level 64, lifts (framework note, section 19).

The certificate G is computed exactly in Z[zeta_2n] by Cyc.G (o026gi); its zeta-basis vector is the stage-0 fold vector of the
wound counts, so v(G) = n * (2-adic content) + (Lucas order of the odd pattern)  (section 3, Theorem C).
A chiral configuration is a set of classes k mod n (k = 1 mod 4) with a lift k or k + n for each; E_min is the least 5-committee energy.

Claims.
  (1) [T] n = 32, N = 7: every one of the 1024 admissible sets has v(G) = 140 (content 4, Lucas order 12, odd pattern of size 4),
          i.e. excess 16 = n/2 over 4N + n + E_min with E_min = 64 and an even number of cheapest committees, for every set.
      [T] n = 32, N = 5: all 1792 admissible sets have v(G) = 4N + n + E_min (the five-point lemma), with v in {116, 124, 132}.
  (2) [T] n = 64, N = 15 (every chiral class but one occupied): v(G) = 268 for every missing class and every lift sampled (16 x 12).
  (3) [T] n = 64, N = 5, 7, 9: v(G) does not depend on the lifts: for 6 random class sets each, all 2^N lifts give one value.
  (4) [T] Lift-independence is not universal: at n = 64 the 13 classes (1, 5, 9, 13, 21, 25, 29, 33, 37, 41, 45, 53, 61) (six couples)
          take at least two distinct values of v(G) over the lifts.
Runtime: about 60 s.
"""
import itertools
import math
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def val(C, ks):
    n = C.n
    c_e = C.G(list(ks))
    gcd = 0
    for x in c_e:
        gcd = math.gcd(gcd, x)
    c = v2(gcd)
    M = [e for e in range(n) if (c_e[e] >> c) & 1]
    ordk = min(k for k in range(n) if sum(1 for e in M if (k & ~e) == 0) % 2 == 1)
    return n * c + ordk, c, ordk, len(M)


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def admissible(ks, n):
    return all(k % 4 == 1 for k in ks) and len({k % n for k in ks}) == len(ks)


def claim_1():
    n = 32
    C = Cyc(n)
    ks_all = [k for k in range(1, 2 * n, 4)]
    seen7 = Counter()
    for ks in itertools.combinations(ks_all, 7):
        if not admissible(ks, n):
            continue
        v, c, o, m = val(C, ks)
        Emin = min(energy(S, n) for S in itertools.combinations(ks, 5))
        cnt = sum(1 for S in itertools.combinations(ks, 5) if energy(S, n) == Emin)
        assert (v, c, o, m, Emin, cnt % 2) == (140, 4, 12, 4, 64, 0), (ks, v, c, o, m, Emin, cnt)
        seen7[v] += 1
    assert sum(seen7.values()) == 1024
    seen5 = Counter()
    for ks in itertools.combinations(ks_all, 5):
        if not admissible(ks, n):
            continue
        v = val(C, ks)[0]
        assert v == 4 * 5 + n + energy(ks, n), ks
        seen5[v] += 1
    assert sum(seen5.values()) == 1792 and set(seen5) == {116, 124, 132}, seen5
    return dict(seen5)


def claim_2(rng):
    n = 64
    C = Cyc(n)
    classes = [k for k in range(1, n, 4)]
    for miss in classes:
        occ = [k for k in classes if k != miss]
        for _ in range(12):
            ks = [k + n * rng.randint(0, 1) for k in occ]
            assert val(C, ks)[0] == 268, (miss, ks)
    return 268


def claim_3(rng):
    n = 64
    C = Cyc(n)
    classes = [k for k in range(1, n, 4)]
    checked = 0
    for N in (5, 7, 9):
        for _ in range(6):
            occ = rng.sample(classes, N)
            vals = {val(C, [k + n * b for k, b in zip(occ, L)])[0] for L in itertools.product((0, 1), repeat=N)}
            assert len(vals) == 1, (occ, vals)
            checked += 1
    return checked


def claim_4(rng):
    n = 64
    C = Cyc(n)
    occ = [1, 5, 9, 13, 21, 25, 29, 33, 37, 41, 45, 53, 61]
    vals = {val(C, [k + n * rng.randint(0, 1) for k in occ])[0] for _ in range(60)}
    assert len(vals) >= 2, vals
    return sorted(vals)


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(17)
    print(f"(1) n = 32: all 1024 admissible 7-sets have v(G) = 140; 5-sets obey the five-point lemma with v in {claim_1()}")
    print(f"(2) n = 64, N = 15: v(G) = {claim_2(rng)} for every missing class and lift")
    print(f"(3) n = 64, N = 5, 7, 9: v(G) independent of the lifts on {claim_3(rng)} class sets (all 2^N lifts each)")
    print(f"(4) n = 64, N = 13, six couples: lift-dependent, values {claim_4(rng)}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
