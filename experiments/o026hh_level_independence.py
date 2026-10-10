"""o026hh -- fold time: the excess over the energy floor does not depend on the level (toolkit section 42).

A configuration is fixed as 2-adic integers k_1, ..., k_N (k = 1 mod 4) and refined one rung at a time: at level n (Cyc(n), v(2) = n) it is
k mod 2n, admissible when the k are distinct mod n.  Energy floor 4N + n + E_min (toolkit section 40) with E_min the cheapest five-point
pair energy sum_{a<b} 2^{v_2(k_a - k_b)}, which is constant in level units once the configuration is admissible.
Excess = v(G_n) - (4N + n + E_min).
Claims.
  (1) [T] level independence: the excess is the same at every level at which the configuration is admissible, i.e. v(G_n) = n + lambda with
          lambda fixed from the first admissible level on (Iwasawa growth with mu = 1 and no transient).  Here: 30 + 30 five- and seven-point
          configurations resolved at level 32 (k < 1024, distinct mod 32; levels 32..512) and 30 + 30 born at level 128 (k < 4096, distinct
          mod 128 but not mod 64; levels 128..512).  Longer scratch run (2026-10-10, about 8 minutes): 400 configurations resolved at 32 through
          levels 32..1024 and 200 born at 128 through levels 128..1024, constant in 600/600 (excess 0 for N = 5; 16 for every early-resolved
          N = 7; 0..136 for N = 7 born at 128).
  (2) [T] named: (377, 1173, 2233, 2313, 3017, 3213, 3537), born at level 128 with E_min = 64 and excess 136 > n there, keeps excess 136 at
          levels 256, 512 and 1024.
  (3) [P]/[T] the Newton clock on the root of M~ (framework section 64): for x' = (x + M~/x)/2, M~ - x'^2 = -(M~ - x^2)^2/(4x^2), so the relative
          depth r goes to 2r - 2e and the excess over the tie (2r) to 2 excess - n, fixed point one turn.  From D, Newton converges iff the tie
          excess exceeds n (Hensel); it diverges for every ramified configuration and for the boundary squares at n - 4, while the fold-plane
          step D + T~ decides the class in one move (o026hd).  Level 32, all 2816: identity exact, no convergence from D (the squares sit at
          n - 4).  Level 64, 60 + 60 + 60 (N = 5, 7, 9): 169 ramified and 2 boundary squares diverge, 9 squares above one turn converge.
  (4) [T] Herbrand rung time is not canonical: the square class of M~ is stable under sigma_{-1} always (framework section 66) but not under
          sigma_5 in 1280 of the 2816 level-32 configurations, so K(sqrt M~)/Q_2 is in general not Galois and the break of K(sqrt M~)/K has no
          rung time over Q_2.
  (5) [T] [X] on (1) as a general statement: (13, 17, 37, 61, 93, 237, 241) is first admissible at level 64 (E_min = 88) with excess 96 there
          and excess 80 at levels 128, 256, 512 (v(G_n) - n = 212, then 196): the birth level can carry a transient (a zero of the Iwasawa element
          on the birth shell).  Counterexample from o026hg claim 3.  (1) stands for the samples it names; constancy from the first admissible
          level is not a theorem and fails rarely, at the birth level only in every case checked.
Runtime: about 50 s.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gv_fold_plane_angle import channels, pell_coords, sigma  # noqa: E402
from o026gw_square_class import admissible, to_K  # noqa: E402
from o026hd_quadratic_defect import defect, random_configs  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1
CYC = {}


def cyc(n):
    if n not in CYC:
        CYC[n] = Cyc(n)
    return CYC[n]


def e_min(ks):
    return min(sum(2 ** v2(abs(a - b)) for a, b in itertools.combinations(S, 2)) for S in itertools.combinations(ks, 5))


def excess_along(ks, levels):
    E, N = e_min(ks), len(ks)
    return [cyc(n).val(cyc(n).G([k % (2 * n) for k in ks])) - (4 * N + n + E) for n in levels]


def sample(seed, bound, N, count, ok):
    rng, pool, out = random.Random(seed), list(range(1, bound, 4)), []
    while len(out) < count:
        ks = sorted(rng.sample(pool, N))
        if ok(ks):
            out.append(ks)
    return out


def fold_plane(C, CK, ks):
    N = len(ks)
    q1, q2 = pell_coords(C, ks)
    q2t = C.add(q2, C.scal(N - 1, q1))
    A1, B1 = channels(C, q1)
    A2, B2 = channels(C, q2t)
    T = to_K(C, C.sub(C.mul(A1, A2), C.mul(C.mono(4), C.mul(B1, B2))))
    D = to_K(C, C.sub(C.mul(A1, B2), C.mul(A2, B1)))
    M = to_K(C, C.scal(-1, C.mul(C.mul(C.mul(q1, sigma(C, q1)), C.mul(q2t, sigma(C, q2t))), C.mono(-4))))
    return T, D, M


def galois(CK, x, a):
    m, y = CK.n, [0] * CK.n
    for i, c in enumerate(x):
        if c:
            j = (a * i) % (2 * m)
            if j < m:
                y[j] += c
            else:
                y[j - m] -= c
    return y


def newton_and_class(n, cfgs, stability=False):
    C, CK = cyc(n), cyc(n // 4)
    e, d = CK.n, CK.mono(1)
    tab, stab = Counter(), Counter()
    for ks in cfgs:
        T, D, M = fold_plane(C, CK, ks)
        vM = CK.val(M)
        r0 = CK.val(CK.sub(M, CK.mul(D, D))) - vM
        den = CK.scal(2, CK.mul(d, D))                       # x1 = X1/den is the Newton step from D
        X1 = CK.sub(CK.mul(den, D), CK.mul(T, T))
        r1 = CK.val(CK.sub(CK.mul(M, CK.mul(den, den)), CK.mul(X1, X1))) - CK.val(CK.mul(den, den)) - vM
        assert r0 == 0 or r1 == 2 * r0 - 2 * e, ("claim 3 identity", ks, r0, r1)
        delta = defect(CK, M)
        cls = "square" if delta is None else ("unramified" if delta == 2 * e else "ramified")
        x = CK.add(D, T)
        rp = CK.val(CK.sub(M, CK.mul(x, x))) - vM
        step = "ramified" if rp % 2 and rp < 2 * e else ("unramified" if rp == 2 * e else "square")
        assert step == cls, ("claim 3 fold-plane step", ks, step, cls)
        tab[(cls, r0 > 2 * e)] += 1
        if stability:
            for a in (5, -1):
                stab[(a, defect(CK, CK.mul(M, galois(CK, M, a))) is None)] += 1
    return tab, stab


if __name__ == "__main__":
    t0 = time.time()
    early = [ks for N in (5, 7) for ks in sample(2026 + N, 1024, N, 30, lambda ks: len({k % 32 for k in ks}) == len(ks))]
    born = [ks for N in (5, 7) for ks in
            sample(2027 + N, 4096, N, 30, lambda ks: len({k % 128 for k in ks}) == len(ks) > len({k % 64 for k in ks}))]
    seq = Counter()
    for ks in early:
        ex = excess_along(ks, (32, 64, 128, 256, 512))
        assert len(set(ex)) == 1, ("claim 1", ks, ex)
        seq[(len(ks), "early", ex[0])] += 1
    for ks in born:
        ex = excess_along(ks, (128, 256, 512))
        assert len(set(ex)) == 1, ("claim 1", ks, ex)
        seq[(len(ks), "born128", ex[0])] += 1
    assert seq[(5, "early", 0)] == 30 and seq[(7, "early", 16)] == 30 and seq[(5, "born128", 0)] == 30
    print(f"(1) level independence, 120 configurations, excess constant along every refinement: {dict(sorted(seq.items()))}")
    ks = [377, 1173, 2233, 2313, 3017, 3213, 3537]
    assert e_min(ks) == 64 and excess_along(ks, (128, 256, 512, 1024)) == [136] * 4
    print("(2) (377, 1173, 2233, 2313, 3017, 3213, 3537): excess 136 at levels 128, 256, 512, 1024")
    tab32, stab32 = newton_and_class(32, [ks for N in (5, 7) for ks in admissible(range(1, 64, 4), 32, N)], stability=True)
    assert tab32 == Counter({("ramified", False): 1792, ("square", False): 1024})
    tab64, _ = newton_and_class(64, [ks for N in (5, 7, 9) for ks in random_configs(64, N, 60, 4200 + N)])
    assert tab64 == Counter({("ramified", False): 169, ("square", True): 9, ("square", False): 2})
    print(f"(3) Newton clock exact; (class, Newton from D converges): level 32 {dict(tab32)}, level 64 {dict(tab64)}")
    assert stab32 == Counter({(-1, True): 2816, (5, True): 1536, (5, False): 1280})
    print(f"(4) square class of M~ under sigma_a (a, stable): {dict(stab32)}")
    ks = [13, 17, 37, 61, 93, 237, 241]
    assert len({k % 64 for k in ks}) == 7 > len({k % 32 for k in ks}) and e_min(ks) == 88
    assert excess_along(ks, (64, 128, 256, 512)) == [96, 80, 80, 80]
    print("(5) [X] (13, 17, 37, 61, 93, 237, 241): excess 96 at its birth level 64, then 80 at 128, 256, 512 (a birth-level transient)")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
