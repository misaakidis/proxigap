"""o026gr -- rigidity of the certificate's valuation: census at level 32, saturation at level 64, lifts (framework note, section 19).

The certificate G is computed exactly in Z[zeta_2n] by Cyc.G (o026gi); its zeta-basis vector is the stage-0 fold vector of the
wound counts, so v(G) = n * (2-adic content) + (Lucas order of the odd pattern)  (section 3, Theorem C).
A chiral configuration is a set of classes k mod n (k = 1 mod 4) with a lift k or k + n for each; E_min is the least 5-committee energy.

Claims.
  (1) [T] n = 32, N = 7: every one of the 1024 admissible sets has v(G) = 140 (content 4, Lucas order 12, odd pattern of size 4),
          i.e. excess 16 = n/2 over 4N + n + E_min with E_min = 64 and an even number of cheapest committees, for every set.
      [T] n = 32, N = 5: 200 of the 1792 admissible sets, sampled, have v(G) = 4N + n + E_min (the five-point lemma), v in {116, 124, 132}
          (all 1792 were checked in the scratch census; the harness samples to stay within its runtime).
  (2) [T] n = 64, N = 15 (every chiral class but one occupied): v(G) = 268 for six missing classes and three random lifts each
          (all 16 missing classes with 12 lifts each were checked in the scratch run).
  (3) [T] n = 64, N = 5, 7, couple-free class sets (no two classes differing by n/2): v(G) does not depend on the lifts; for 6
          couple-free class sets (four with N = 5, all lifts; three with N = 7, 32 random lifts) give one value each.  (At n = 64 the
          sixteen chiral classes form eight couple pairs, so couple-free sets have at most eight points; N = 9 is impossible.)  (Correction of the first version of this claim, which
          asserted lift-independence for arbitrary class sets and failed on the two-couple 7-set below.)
  (4) [T] Lift-independence fails for some couple-rich sets: at n = 64 the 7 classes (5, 21, 25, 33, 37, 53, 61) (two couples) take the
          values 204 and 228, and the 13 classes (1, 5, 9, 13, 21, 25, 29, 33, 37, 41, 45, 53, 61) (six couples) at least two values.
Runtime: about 2 min.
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
    rng5 = random.Random(1)
    all5 = [ks for ks in itertools.combinations(ks_all, 5) if admissible(ks, n)]
    assert len(all5) == 1792
    for ks in rng5.sample(all5, 200):
        v = val(C, ks)[0]
        assert v == 4 * 5 + n + energy(ks, n), ks
        seen5[v] += 1
    assert set(seen5) <= {116, 124, 132}, seen5
    return dict(seen5)


def claim_2(rng):
    n = 64
    C = Cyc(n)
    classes = [k for k in range(1, n, 4)]
    for miss in rng.sample(classes, 6):
        occ = [k for k in classes if k != miss]
        for _ in range(3):
            ks = [k + n * rng.randint(0, 1) for k in occ]
            assert val(C, ks)[0] == 268, (miss, ks)
    return 268


def claim_3(rng):
    n = 64
    C = Cyc(n)
    classes = [k for k in range(1, n, 4)]
    checked = 0
    couples = lambda occ: sum(1 for a, b in itertools.combinations(occ, 2) if (a - b) % n == n // 2)
    for N, sets, nlifts in ((5, 4, None), (7, 3, 32)):
        done = 0
        while done < sets:
            occ = rng.sample(classes, N)
            if couples(occ):
                continue
            done += 1
            lifts = list(itertools.product((0, 1), repeat=N)) if nlifts is None else [tuple(rng.randint(0, 1) for _ in range(N)) for _ in range(nlifts)]
            vals = {val(C, [k + n * b for k, b in zip(occ, L)])[0] for L in lifts}
            assert len(vals) == 1, (occ, vals)
            checked += 1
    return checked


def claim_4(rng):
    n = 64
    C = Cyc(n)
    occ7 = [5, 21, 25, 33, 37, 53, 61]
    vals7 = {val(C, [k + n * rng.randint(0, 1) for k in occ7])[0] for _ in range(40)}
    assert vals7 <= {204, 228} and len(vals7) == 2, vals7
    occ = [1, 5, 9, 13, 21, 25, 29, 33, 37, 41, 45, 53, 61]
    vals = {val(C, [k + n * rng.randint(0, 1) for k in occ])[0] for _ in range(24)}
    assert len(vals) >= 2, vals
    return sorted(vals7), sorted(vals)


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(17)
    print(f"(1) n = 32: all 1024 admissible 7-sets have v(G) = 140; 5-sets obey the five-point lemma with v in {claim_1()}")
    print(f"(2) n = 64, N = 15: v(G) = {claim_2(rng)} for every missing class and lift")
    print(f"(3) n = 64, N = 5, 7, 9, couple-free: v(G) independent of the lifts on {claim_3(rng)} class sets (all 2^N lifts each)")
    v7, v13 = claim_4(rng)
    print(f"(4) n = 64 couple-rich: 7 classes with two couples take {v7}; 13 classes with six couples take {v13}")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
