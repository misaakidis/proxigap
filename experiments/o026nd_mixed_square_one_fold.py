"""o026nd -- the mixed term of a two-pair seed is a five-point square of the folded set, so the fold recursion of the lift part ends after one
fold at seven points: the folded Pell law (proved in the carry-free model by folding the pair into a doubled letter), the depth law
v(M) = 2n + 28 + 2 dl + 2 d on equality seeds, the floor as the folded set's energy, the bound (W*) gives in closed form, and why it is not
sharp (mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M26).

Conventions of o026mw (split G = O_a + O_b + M; folded five-point set F = {x_a, x_b} + r; dl = 2^v2(k_a - k_b); d = ord(e1 e4 + e5) - ord(e5)
of F in the carry-free model F_2[pi]/pi^P, x = (1 + pi)^k), o026my (Delta_J), o026mz ((W*) v(G) <= v(Delta_full) + n/2).

Claims.
  (1) [P] (model; lane L2) the folded Pell law.  Folding F log2(n/dl) times makes the pair a doubled letter; the doubled-letter factorisation
          then gives q1(F) = eta_a^2 q1'(r) + pi^dl eta_a sum eta_j eta_k (eta_a + eta_l)^2 + O(pi^(2 dl)), so
              d >= min(E(r), dl + 2 e_min, 2 dl),  with d = E(r) when E(r) is the unique minimum
          (E(r) the singles' energy, e_min the least single-to-pair chord).  For octagons (dl = n/4) the mixed wall (R) of M24 holds in the model
          with margin n/2 + 2d - 2S - E(r) >= 16.  Checked on random folded sets at 64, 128, 256.
  (2) [T] (M5) on equality seeds: v(M) = 2n + 28 + 2 dl + 2 d, lift-independent (lane L1: exact on all 56 x 128 lifted equality seeds at 64 and
          1,384 x 128 at 128; the -8 / +8 / +24 deviations of section 189 come from non-equality seeds, u = 0).  [P] reduction: the square is
          carried by the mixed difference of the four committees taking one point of each pair, whose chord carries share one factor; open are
          the second digits of the cross weights, c(x) and N(S).  Re-checked here on an octagon at 64 and the W = 72 cousin at 128.
  (3) [P] (lane L3) the floor is the folded set's energy: a single has the same chord to x_a and i x_a, so E_min = E(F).  Hence (W*) reads
          fe <= 3n/2 + 2 dl + 2 d - E(F), a statement about one five-point set: for seven points the recursion ends after one fold.
  (4) [D] / [T] the closed form is not sharp: max over two-pair seeds of 3n/2 + 2 dl + 2 d - E(F) is 9n/4 - 24 + c_n on a folded top quad
          (c_64 = -8: 112 at 64, attained by (13, 21, 29, 33, 37, 45, 61), whose own fe is 32, lift-free), about twice the attained 72 (64) and
          144 (128).  For general N the folded set has (N + s)/2 points, five only for (N, s) = (7, 3), (9, 1).
Runtime: about 2 s.  The prize is not proved.
"""
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, lifted  # noqa: E402
from o026mw_seed_mixed_transfer import split  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def mul(a, b, mask):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = (a << 1) & mask
        b >>= 1
    return r


def d_of(ks, P):
    mask = (1 << P) - 1

    def power(e):
        r, b = 1, 0b11
        e %= P
        while e:
            if e & 1:
                r = mul(r, b, mask)
            b = mul(b, b, mask)
            e >>= 1
        return r
    L = [power(k) ^ power(-k) for k in ks]
    e = [1] + [0] * len(L)
    for x in L:
        for k in range(len(L), 0, -1):
            e[k] ^= mul(x, e[k - 1], mask)
    ordp = lambda a: (a & -a).bit_length() - 1
    return ordp(mul(e[1], e[4], mask) ^ e[5]) - ordp(e[5])


def parts(C, cs):
    n = C.n
    prs = [(x, y) for x, y in itertools.combinations(cs, 2) if (y - x) % n == n // 2]
    r = [c for c in cs if all(c not in p for p in prs)]
    return prs, r


if __name__ == "__main__":
    t0 = time.time()
    rng = random.Random(3)
    # (1) folded Pell law in the model
    for n in (64, 128, 256):
        N2 = 2 * n
        for _ in range(12):
            for dl in [x for x in (n // 4, n // 8, n // 16) if x >= 8]:
                ka = rng.randrange(1, N2, 4)
                kb = (ka + dl * rng.choice([1, 3, 5, 7])) % N2
                while True:
                    rr = [rng.randrange(1, N2, 4) for _ in range(3)]
                    if all(2 ** v2((r - ka) % N2) <= dl // 2 for r in rr) and len({r % n for r in rr}) == 3 and \
                       not any((x - y) % n == n // 2 for x, y in itertools.combinations(rr, 2)):
                        break
                d = d_of([ka, kb] + rr, 4 * n)
                es = [2 ** v2((r - ka) % N2) for r in rr]
                Er = sum(2 ** v2((x - y) % N2) for x, y in itertools.combinations(rr, 2))
                assert d >= min(Er, dl + 2 * min(es), 2 * dl)
                if Er < min(dl + 2 * min(es), 2 * dl):
                    assert d == Er
                if dl == n // 4:
                    assert n // 2 + 2 * d - 2 * sum(es) - Er >= 16
    print(f"(1) folded Pell law d >= min(E(r), dl + 2 e_min, 2 dl) and the octagon (R) margin >= 16, at 64, 128, 256 [{time.time() - t0:.0f} s]")
    # (2), (3) the mixed term and the floor
    for n, cs in ((64, [9, 13, 29, 37, 45, 49, 61]), (128, [1, 5, 9, 37, 53, 65, 73])):
        C = Cyc(n)
        (pa, pb), r = parts(C, cs)
        F5 = [pa[0], pb[0]] + r
        dl = 2 ** v2((pb[0] - pa[0]) % (2 * n))
        d = d_of(F5, 4 * n)
        Emin = min(energy(S, n) for S in itertools.combinations(cs, 5))
        assert Emin == energy(F5, n)
        vMs = set()
        for L in (0, 1, 6, 64):
            ks = dict(zip(cs, lifted(cs, L, n)))
            G, Oa, Ob, M = split(C, [ks[c] for c in r], (ks[pa[0]], ks[pa[1]]), (ks[pb[0]], ks[pb[1]]))
            vMs.add(C.val(M))
        assert vMs == {2 * n + 28 + 2 * dl + 2 * d}, (cs, vMs, dl, d)
    print(f"(2)-(3) v(M) = 2n + 28 + 2 dl + 2 d at every lift tested; E_min = E(folded set) [{time.time() - t0:.0f} s]")
    # (4) the (W*) closed form on its maximiser at 64
    C = Cyc(64)
    cs = [13, 21, 29, 33, 37, 45, 61]
    (pa, pb), r = parts(C, cs)
    G, Oa, Ob, M = split(C, r, pa, pb)
    F = 28 + 64 + min(energy(S, 64) for S in itertools.combinations(cs, 5))
    assert C.val(M) - F + 32 == 112 and C.val(G) - F == 32
    print(f"(4) (W*) right side 112 = 9n/4 - 24 - 8 on (13, 21, 29, 33, 37, 45, 61), whose fe is 32: not sharp [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
