"""o026jb -- the odd part of the certificate in one point is two turns plus a constant deep: the mechanism of level independence, of the
transients, and of the lift-degree threshold (framework section 112).

Setting: G the certificate at level n, G^(a) the certificate with point a lifted (k_a -> k_a + n, x_a -> -x_a), D_a = G - G^(a) twice the odd
part of G in x_a.  Pair energies of a point: 2^v2(k_a - k_b) over the other points; pe0(a) is its deepest chord.
Claims.
  (1) [T] v(D_a) = 2n + c_a with c_a independent of the level: (1, 37, 85, 93, 113, 117, 121) has min_a v(D_a) = 204, 332, 588 at levels 64,
          128, 256 (c = 76); (1, 5, 13, 21, 29, 45, 61): 220, 348, 604 (c = 92); (21, 45, 61, 69, 77, 97, 101): 228, 356, 612 (c = 100).  Since
          v(G) = n + c' (level independence), the margin v(D_a) - v(G) grows by one turn per octave.
  (2) [T] five points (one committee): v(D_a) = v(G_5) + n - e*(a), where e*(a) is the largest pair energy of a occurring an odd number of
          times among its four chords; when every multiplicity is even, v(D_a) - v(G_5) - n >= 0 (a tie).  Exact in 480 + 200 cases with an
          odd multiplicity at levels 64 and 128, and >= 0 in the 120 + 50 even cases.
  (3) [T] seven points: v(D_a) >= 2n + 4N + min over committees S containing a of (E(S) - e*_S(a)), the committee expansion applied to (2):
          420 + 175 cases at levels 64 and 128, equality in 96 + 54, the gap a multiple of 8.
  (4) [T] mechanism: a lift can change v(G) only when v(G) >= min_a v(D_a).  On 114 lifts of 6 random level-64 class sets the margin
          min v(D_a) - v(G) is 40 or 48 (never <= 0); on the tying orbit of o026iz, min_a v(D_a) = 228 on all 128 lifts while v(G) = 228 on the
          64 untied lifts and > 228 on the 64 tied: the tie is the cancellation of G against D_a at equal depth, zero margin.
  (5) [X] on o026ja claim 1: the first lift-dependent layer is not log2(512/n) but floor((2n + c_min)/n) = 2 + floor(c_min/n), c_min = 84 in
          the samples (76 at level 128): 4, 3, 2, 2 at levels 32, 64, 128, 256.  Level 256, seven points: degrees 0, 1, 2, 4 at layers 1..4.
  (6) [D] the doubling of o026ja is the carry structure of addition: a lift multiplies each monomial by (-1)^(parity of a's exponent), so a
          wound count is c_e(0) - 2 sum Phi_mono chi_mono(l) with chi_mono an XOR of lift bits, and the k-th binary digit of a sum of Boolean
          variables has algebraic degree 2^k.
Runtime: about 31 s.
"""
import itertools
import random
import sys
import time
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402
from o026ja_lift_degree_law import degree_law  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def lifted(ks, a, n):
    kk = list(ks)
    kk[a] = (kk[a] + n) % (2 * n)
    return kk


def odd_part_depth(C, ks, a):
    G = C.G(list(ks))
    return C.val(C.sub(G, C.G(lifted(ks, a, C.n))))


def pe_of(ks, a, n):
    return [2 ** v2((ks[a] - ks[b]) % (2 * n)) for b in range(len(ks)) if b != a]


def e_star(pe):
    odd = [e for e, c in Counter(pe).items() if c % 2]
    return max(odd) if odd else None


if __name__ == "__main__":
    t0 = time.time()
    CYC = {}
    expect = {(1, 37, 85, 93, 113, 117, 121): (204, 332, 588), (1, 5, 13, 21, 29, 45, 61): (220, 348, 604), (21, 45, 61, 69, 77, 97, 101): (228, 356, 612)}
    for ks, exp in expect.items():
        got = tuple(min(odd_part_depth(CYC.setdefault(n, Cyc(n)), ks, a) for a in range(7)) for n in (64, 128, 256))
        assert got == exp and len({v - 2 * n for v, n in zip(got, (64, 128, 256))}) == 1, ("claim 1", ks, got)
    print(f"(1) min_a v(D_a) = 2n + c, c = 76, 92, 100 level-independent on three configurations to level 256 [{time.time() - t0:.0f} s]")
    for n, cnt, exp in ((64, 120, (480, 120)), (128, 50, (200, 50))):
        C = CYC[n]
        res = Counter()
        for ks in random_configs(n, 5, cnt, 31):
            G = C.G(list(ks))
            vG = C.val(G)
            for a in range(5):
                d = C.val(C.sub(G, C.G(lifted(ks, a, n)))) - vG - n
                e = e_star(pe_of(ks, a, n))
                res["exact" if e is not None and d == -e else ("tie" if e is None and d >= 0 else "FAIL")] += 1
        assert (res["exact"], res["tie"]) == exp and res["FAIL"] == 0, (n, res)
    print(f"(2) five points: v(D_a) = v(G_5) + n - e*(a) exactly (680 cases), >= when all multiplicities are even (170) [{time.time() - t0:.0f} s]")
    for n, cnt, exp in ((64, 60, (420, 96)), (128, 25, (175, 54))):
        C = CYC[n]
        ok, eq = 0, 0
        for ks in random_configs(n, 7, cnt, 41):
            G = C.G(list(ks))
            for a in range(7):
                vD = C.val(C.sub(G, C.G(lifted(ks, a, n))))
                best = None
                for S in itertools.combinations(range(7), 5):
                    if a not in S:
                        continue
                    sub = [ks[i] for i in S]
                    E = sum(2 ** v2((x - y) % (2 * n)) for x, y in itertools.combinations(sub, 2))
                    e = e_star(pe_of(sub, S.index(a), n))
                    val = E - (e if e is not None else 0)
                    best = val if best is None else min(best, val)
                pred = 2 * n + 28 + best
                assert vD >= pred and (vD - pred) % 8 == 0, ("claim 3", n, ks, a, vD, pred)
                ok += 1
                eq += vD == pred
        assert (ok, eq) == exp, (n, ok, eq)
    print(f"(3) seven points: v(D_a) >= 2n + 4N + min_S (E(S) - e*_S(a)) in 595 cases, equality in 150 [{time.time() - t0:.0f} s]")
    C = CYC[64]
    random.seed(9)
    margins = Counter()
    for _ in range(6):
        cs = sorted(random.sample(list(range(1, 64, 4)), 7))
        for lift in range(0, 128, 7):
            ks = [c + 64 * ((lift >> i) & 1) for i, c in enumerate(cs)]
            G = C.G(ks)
            margins[min(C.val(C.sub(G, C.G(lifted(ks, a, 64)))) for a in range(7)) - C.val(G)] += 1
    assert margins == {40: 19, 48: 95}, margins
    cs0 = [1, 5, 9, 17, 33, 37, 49]
    crit = Counter()
    for lift in range(128):
        ks = [c + 64 * ((lift >> i) & 1) for i, c in enumerate(cs0)]
        G = C.G(ks)
        vG = C.val(G)
        md = min(C.val(C.sub(G, C.G(lifted(ks, a, 64)))) for a in range(7))
        crit[(md, vG > md)] += 1
    assert crit == {(228, False): 64, (228, True): 64}, crit
    print(f"(4) random lifts: margin 40 or 48, never zero; tying orbit: min v(D_a) = 228 on all lifts, v(G) = 228 untied, > 228 tied [{time.time() - t0:.0f} s]")
    random.seed(2)
    cs = sorted(random.sample(list(range(1, 256, 4)), 7))
    conts, got = degree_law(CYC[256], cs, [1, 2, 3, 4])
    assert got == [0, 1, 2, 4], ("claim 5", cs, got)
    print(f"(5) level 256: first lift-dependent layer 2 (degrees 0, 1, 2, 4 at layers 1..4): threshold 2 + floor(c/n), not log2(512/n) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
