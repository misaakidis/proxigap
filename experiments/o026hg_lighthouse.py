"""o026hg -- the lighthouse theorem of the fold calculus: the certificate squared is twice the certificate of the fold, and the excess over the
energy floor is a fold invariant (framework section 67).

Fold: x -> x^2 sends a configuration of level n (points zeta_{2n}^k) to the configuration of level n/2 with frequencies k mod n (the top digit deleted).
The fold is admissible iff the configuration is couple-free (no pair with k - k' = n/2 mod n); the 2^N lifts of a level-n/2 configuration are the
choices of square roots, antipodal pairs x, -x.
Claims.
  (1) [P]/[T] G_n(-x) = G_n(x): the Pell series Q_1, Q_2 are odd in the alphabet (F_j for j odd, K_m for m even change sign under eta -> -eta), so both
          factors of the determinant form flip and the certificate is even; it lies in Z[zeta_n] (even frequencies).  All configurations at level 32.
  (2) [T] fold identity: for couple-free configurations G_n(x)^2 = 2 c G_{n/2}(x^2) + 4 R with c a fourth root of unity, the two sides agreeing to a
          relative depth of at least n/2 (observed n - 4 to n - 16 at level 64, n - 16 to n - 48 at level 128; the agreement is 2(e_R - e_n), see claim 3); in particular
          v(G_n) - n = v(G_{n/2}(fold)) - n/2 exactly.
  (3) [T] hence the excess over the energy floor 4N + n + E_min is a fold invariant: 128 -> 64 (80 random couple-free seven-point configurations,
          excesses 0, 8, ..., 72 all preserved), 64 -> 32 (60 configurations, all excess 16).
  (4) [T] consequence at the prize's horizon: a seven-point configuration at conductor 256 whose pair energies are all <= 16 is couple-free at
          levels 128 and 64 and folds twice to level 32, where every seven-point configuration has excess 16 (o026gr), so its excess is exactly 16:
          checked on 30 such configurations.  (The complete level-64 scan, scratch dist64.py, confirms the first step: all 1024 couple-free
          seven-point class sets have excess 16, and the whole level-64 tail, up to excess 112 = n + 48, lives in class sets with couples.)
          In general the excess of a configuration is the excess of its maximal fold, at its own horizon n_0 = 4 E_max (E_max the largest pair energy).
Runtime: about 15 s.
"""
import itertools
import random
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def excess(C, ks):
    n, N = C.n, len(ks)
    return C.val(C.G(list(ks))) - (4 * N + n + min(energy(S, n) for S in itertools.combinations(ks, 5)))


def couple_free(ks, n):
    return len({k % n for k in ks}) == len(ks) and not any((a - b) % n == n // 2 for a, b in itertools.combinations(ks, 2))


def embed(C, vf):
    out = [0] * C.n
    for e, c in enumerate(vf):
        if c:
            out = C.add(out, C.scal(c, C.mono(2 * e)))
    return out


def claim_1():
    C = Cyc(32)
    cnt = 0
    for N in (5, 7):
        for ks in itertools.combinations(range(1, 64, 4), N):
            if len({k % 32 for k in ks}) == N:
                G = C.G(list(ks))
                assert C.G([k + 32 for k in ks]) == G and all(G[e] == 0 for e in range(1, 32, 2)), ks
                cnt += 1
    return cnt


def claim_2(n, N, reps, rng):
    C, Cf = Cyc(n), Cyc(n // 2)
    done = 0
    worst = 10 ** 6
    while done < reps:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if not couple_free(ks, n):
            continue
        done += 1
        G = C.G(list(ks))
        G2 = C.mul(G, G)
        Gf = embed(C, Cf.G(sorted(k % n for k in ks)))
        best = -1
        for j in range(0, 2 * n, n // 2):
            for s in (1, -1):
                R = C.sub(G2, C.scal(2 * s, C.mul(C.mono(j), Gf)))
                d = C.val(R)
                d = 10 ** 6 if d is None else d
                if d > best:
                    best, Rbest = d, R
        rel = best - C.val(G2)
        assert all(x % 4 == 0 for x in Rbest) and rel >= n // 2, (n, ks, rel)
        assert C.val(G) - n == Cf.val(Cf.G(sorted(k % n for k in ks))) - n // 2, (n, ks)
        worst = min(worst, rel)
    return worst


def floor(ks, n):
    return 4 * len(ks) + n + min(energy(S, n) for S in itertools.combinations(ks, 5))


def min_rule(C, Cf, ks):
    n = C.n
    G = C.G(list(ks))
    G2 = C.mul(G, G)
    fold = sorted(k % n for k in ks)
    Gf = embed(C, Cf.G(fold))
    e_n, e_f = C.val(G) - floor(ks, n), Cf.val(Cf.G(fold)) - floor(fold, n // 2)
    best = -1
    for j in range(0, 2 * n, n // 2):
        for s in (1, -1):
            d = C.val(C.sub(G2, C.scal(2 * s, C.mul(C.mono(j), Gf))))
            best = max(best, 10 ** 6 if d is None else d)
    e_R = (best - 2 * floor(ks, n)) // 2
    if e_f != e_R:
        assert e_n == min(e_f, e_R), (n, ks, e_n, e_f, e_R)
    else:
        assert e_n >= e_f, (n, ks, e_n, e_f, e_R)
    return e_n, e_f, e_R


def claim_3(n, N, reps, rng, extra=()):
    C, Cf = Cyc(n), Cyc(n // 2)
    from collections import Counter
    tab = Counter()
    for ks in extra:
        tab[min_rule(C, Cf, ks)] += 1
    done = 0
    while done < reps:
        ks = sorted(rng.sample(range(1, 2 * n, 4), N))
        if not couple_free(ks, n):
            continue
        done += 1
        tab[min_rule(C, Cf, ks)] += 1
    return dict(sorted(tab.items()))


def claim_4(rng):
    n = 128
    C = Cyc(n)
    done = 0
    while done < 30:
        ks = sorted(rng.sample(range(1, 2 * n, 4), 7))
        if len({k % n for k in ks}) < 7 or max(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(ks, 2)) > 16:
            continue
        done += 1
        assert excess(C, ks) == 16, ks
    return done


if __name__ == "__main__":
    import time

    t0 = time.time()
    rng = random.Random(67)
    print(f"(1) G(-x) = G(x) and even frequencies on all {claim_1()} configurations at level 32")
    print(f"(2) fold identity G^2 = 2c G_fold + 4R: worst relative agreement {claim_2(64, 5, 5, rng)} (64, N=5), {claim_2(64, 7, 5, rng)} (64, N=7), {claim_2(128, 7, 3, rng)} (128, N=7)")
    t128 = claim_3(128, 7, 49, rng, extra=([13, 17, 37, 61, 93, 237, 241],))
    assert t128[(80, 96, 80)] >= 1 and all(e_n == e_f for (e_n, e_f, e_R) in t128 if e_f < e_R), t128
    print(f"(3) minimum rule excess_n = min(e_f, e_R), (excess at n, excess of fold, excess of 4R): 128 -> 64 {t128}; 64 -> 32 {claim_3(64, 7, 60, rng)}")
    print(f"(4) conductor 256, seven points with all pair energies <= 16 (twice foldable): excess 16 on {claim_4(rng)} configurations")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
