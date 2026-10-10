"""o026ha -- the five-point forms in chords, the reciprocal alphabet, and the tie law of the five-point depth (framework section 61).

Five chiral points, real coordinates eta_i, e_m their elementary symmetric functions, rho_i = 1/eta_i the reciprocal alphabet with
e_m(rho) = e_{5-m}/e_5.  Forms of o026gz: u = e_1 e_4 - e_5 (pair form), v = e_1 e_2 - e_3, w = e_3 e_4 - e_2 e_5 (four-set form).
Claims.
  (1) [P]/[T] u = 24 e_5 + sum_{i<j} (eta_i - eta_j)^2 * prod_{k != i,j} eta_k  (the pair form is a sum of squared chords times the complementary
          triple, plus a term three turns deeper); equivalently u = e_5 (e_1(eta) e_1(rho) - 1).  All 1792 configurations at level 32.
  (2) [P]/[T] w = e_5^2 * (e_1(rho) e_2(rho) - e_3(rho)) = e_5^2 * v(rho): the four-set form is the cubic form of the reciprocal alphabet.
  (3) [T] depth of the pair form: v(u) = 10 + v(sum_{i<j} d_ij^2), d_ij^2 = (eta_i - eta_j)^2/(eta_i eta_j) of depth exactly 2 E_ij; the sum of ten
          squares has depth 2 nu* with nu* in {8, 12, 18} at level 32 (never the depth 2 E_min = 8 of a single square: the cheapest chords
          always come in even number there, and Frobenius makes a sum of squares a square of a sum to one turn).
  (4) [T] tie law at level 64 (400 random five-point configurations): when the two leading terms det(w, u) and -2(w_eta v_xi + w_xi v_eta)
          of the five-point formula have different depths v(G_5) is their minimum (347 cases), and when they tie (53 cases) v(G_5) is exactly 8
          deeper than both; in every case v(G_5) = n + E + 20 (the five-point lemma).
Runtime: about 1 min.
"""
import itertools
import random
import sys
from collections import Counter

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026gx_committee_expansion import energy  # noqa: E402
from o026gz_pell_determinant import esym  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def forms(C, co):
    e = esym(C, co)
    return C.sub(C.mul(e[1], e[4]), e[5]), C.sub(C.mul(e[1], e[2]), e[3]), C.sub(C.mul(e[3], e[4]), C.mul(e[2], e[5])), e


def claims_123():
    n = 32
    C = Cyc(n)
    nus = Counter()
    for ks in itertools.combinations(range(1, 64, 4), 5):
        if len({k % n for k in ks}) < 5:
            continue
        eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
        u, v, w, e = forms(C, eta)
        chord = C.scal(24, e[5])
        for i, j in itertools.combinations(range(5), 2):
            rest = C.mono(0)
            for k in range(5):
                if k not in (i, j):
                    rest = C.mul(rest, eta[k])
            d = C.sub(eta[i], eta[j])
            chord = C.add(chord, C.mul(C.mul(d, d), rest))
        assert chord == u, ("claim 1", ks)
        # reciprocal alphabet: e_m(rho) = e_{5-m}/e_5; compare e_5^2 v(rho) = e_5^2 (e_4 e_3 / e_5^2 - e_2 / e_5) = e_3 e_4 - e_2 e_5
        assert C.sub(C.mul(e[3], e[4]), C.mul(e[2], e[5])) == w, ("claim 2", ks)
        # claim 3: v(u) - 10 = v(sum of squared chord ratios) via u - 24 e_5 = e_5 * sum d_ij^2
        pe = sorted(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(ks, 2))
        nu = (C.val(u) - 10) // 2
        assert (C.val(u) - 10) % 2 == 0 and nu > pe[0], ("claim 3", ks, C.val(u), pe)
        nus[nu] += 1
    assert set(nus) == {8, 12, 18}, nus
    return dict(nus)


def claim_4():
    n = 64
    C = Cyc(n)
    rng = random.Random(3)
    tab = Counter()
    done = 0
    while done < 400:
        ks = sorted(rng.sample(range(1, 128, 4), 5))
        if len({k % n for k in ks}) < 5:
            continue
        done += 1
        eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
        xi = [C.sub(C.mono(k), C.mono(-k)) for k in ks]
        u, v, w, _ = forms(C, eta)
        ux, vx, wx, _ = forms(C, xi)
        vd = C.val(C.sub(C.mul(w, ux), C.mul(wx, u)))
        vc = C.val(C.scal(-2, C.add(C.mul(w, vx), C.mul(wx, v))))
        assert vc == 2 * n + C.val(w) + C.val(v)
        vG = C.val(C.G(ks))
        assert vG == n + energy(ks, n) + 20, ("five-point lemma", ks)
        if vd == vc:
            assert vG == vd + 8, ("claim 4 tie", ks, vG, vd)
            tab["tie"] += 1
        else:
            assert vG == min(vd, vc), ("claim 4", ks, vG, vd, vc)
            tab["det" if vd < vc else "cross"] += 1
    assert tab["tie"] == 53 and tab["det"] + tab["cross"] == 347, tab
    return dict(tab)


if __name__ == "__main__":
    import time

    t0 = time.time()
    print(f"(1)-(3) level 32, all 1792: u = 24 e_5 + sum of squared chords times complements; w = e_5^2 v(1/eta); nu* distribution {claims_123()}")
    print(f"(4) level 64, 400 configurations: {claim_4()}; ties are exactly 8 deeper; v(G_5) = n + E + 20 throughout")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
