"""o026mu -- the odd-tie law in the true model: a seed whose cheapest minimal openings are odd in number has excess exactly
e(cheapest opening) - E_min at every lift, so the orientation term u lives entirely on even ties (framework note section 187).

Conventions of o026gi / o026mf: level n, clock 2n, classes mod n lifted by + n, chiral exponents, a pair is {c, c + n/2} mod n, the
singles r are the unpaired points, a minimal opening is r together with i0 = (5 - |r|)/2 whole pairs, skeleton = v(sum of all five-point
cosine Vandermondes) - 20 - E_min, u = excess - skeleton.

Claims.
  (1) [P] given (D) in the true model.  By the five-point expansion of section 182 claim 7,
          G(S) = eps sum_{|I| = i0} eps_I prod_(j not in I) eta(x_j^4) G_5(r + P_I) + R,
      every term has depth 4N + n + e(r + P_I) at every lift: the five-point lemma prices G_5 exactly for any five points, and
      eta(x^4) = x^4 + x^-4 is invariant under the lift x -> -x, of depth 8.  If the cheapest terms are odd in number, their residues add
      to 1 in the residue field F_2, so v(G) = 4N + n + e_open, excess = e_open - E_min, at every lift; no lift can act, and u = 0.
  (2) [T] Seven points at level 128, every seed orbit of the section 131 census (scratch census128g.json, all lifts): the 8676 orbits
      with an odd number of cheapest openings have skeleton = e_open - E_min and u = 0 at every lift; u > 0 occurs on 1428 orbits, all
      even ties, and 1271 further even-tie orbits have u = 0 with a deeper skeleton.  Nine points at level 64 (scratch census64_9.json,
      all 512 lifts): the 184 odd-tie seed orbits (176 with three pairs, 8 with four) have u = 0 at every lift; u > 0 occurs on 16
      orbits, all even ties with three pairs.  Named rows re-checked here on all lifts.
  (3) [D] So (U) is not a separate obligation: it is the lift dependence of an even tie's cancellation.  The residual problem of the
      seed step for every N is one statement, how deep an even tie of five-point certificates cancels and that it never cancels
      completely; it contains (E') and the newborn part of (O) (section 182 addendum).
  (4) [P] The expansion is an exact identity.  For a seed or newborn S = r + P and any units eps_j, put C_j F(Y) = eps_j eta(x_j^4) F(Y - P_j)
      (remove pair j, scale by its quarter-turn factor) and D_j = 1 - C_j.  Since prod_j (C_j + D_j) = 1 and the operators of different
      pairs commute,
          G(S) = sum_(I subset P) prod_(j not in I) eps_j eta(x_j^4) . D_I G(r + P_I),
          D_I G(r + P_I) = sum_(K subset I) (-1)^|I - K| prod_(j in I - K) eps_j eta(x_j^4) G(r + P_K)   (Moebius on the cube of pairs).
      G vanishes on one and three points, so the terms with |r| + 2|I| < 5 vanish, and for |I| = i0 the difference is exactly the
      five-point certificate G_5(r + P_I).  So section 182 claim 7 is this identity, and its measured content is (D) in the true model:
      for a suitable choice of the eps_j the higher differences (|I| > i0, the mixed terms) lie deeper than the cheapest minimal term.
      For a newborn (|r| >= 5, i0 = 0) the I = empty term is the survivors' prod eps_j eta(x_j^4) G(r) and D_j G(r + P_j) is the opening
      difference of pair j.  Checked exactly on a seed with three pairs (arbitrary units) and on a newborn.
Runtime: about 15 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026mf_opening_parity import openings, skeleton, energy  # noqa: E402


def emin(ks, n):
    return min(energy(T, n) for T in itertools.combinations(ks, 5))


if __name__ == "__main__":
    t0 = time.time()
    rows = ((128, [1, 5, 9, 25, 65, 69, 125], "odd"), (128, [1, 5, 25, 65, 69, 89, 113], "odd"),
            (128, [1, 5, 29, 69, 81, 93, 113], "even, u > 0"), (128, [1, 5, 25, 33, 65, 97, 125], "even, u = 0"),
            (64, [1, 5, 25, 29, 33, 37, 49, 53, 61], "odd"), (64, [1, 5, 17, 25, 33, 37, 49, 57, 61], "odd"),
            (64, [1, 5, 9, 25, 29, 33, 37, 49, 61], "even, u > 0"))
    for n, cs, kind in rows:
        C = Cyc(n)
        eo = openings(cs, n)
        ties = eo.count(eo[0])
        E = emin(cs, n)
        sk = skeleton(C, cs)
        exs = set()
        for L in range(2 ** len(cs)):
            ks = [c + n * ((L >> i) & 1) for i, c in enumerate(cs)]
            exs.add(C.val(C.G(ks)) - (4 * len(cs) + n + E))
        u = sorted(x - sk for x in exs)
        if kind == "odd":
            assert ties % 2 == 1 and sk == eo[0] - E and exs == {sk}, (cs, ties, sk, exs)
        else:
            assert ties % 2 == 0 and sk > eo[0] - E and (max(u) > 0) == (kind == "even, u > 0"), (cs, ties, sk, exs)
        print(f"    n = {n}, {cs}: {ties} cheapest opening(s), e_open - E_min = {eo[0] - E}, skeleton {sk}, "
              f"u over all {2 ** len(cs)} lifts in {{{', '.join(map(str, sorted(set(u))))}}} ({kind}) [{time.time() - t0:.0f} s]")
    print(f"(1),(2) odd ties: excess = e_open - E_min at every lift; u > 0 only at even ties [{time.time() - t0:.0f} s]")
    # (4) the Moebius identity on the cube of pairs, with arbitrary units
    for n, r, pairs, units in ((64, [109], [(85, 53), (5, 37), (65, 97)], (1, 3, 6)), (64, [13, 9, 97], [(29, 61), (81, 113)], (5, 2)),
                               (128, [57, 229, 85, 145, 201], [(45, 109)], (7,))):
        C = Cyc(n)
        eps = [C.mul(C.mono(u * n // 4), C.add(C.mono(4 * a), C.mono(-4 * a))) for u, (a, _) in zip(units, pairs)]
        p = len(pairs)
        Gk = {}
        for k in range(p + 1):
            for K in itertools.combinations(range(p), k):
                Gk[K] = C.G(r + [y for j in K for y in pairs[j]])
        total = [0] * n
        i0 = max(0, (5 - len(r)) // 2)
        for k in range(p + 1):
            for I in itertools.combinations(range(p), k):
                dI = [0] * n
                for kk in range(k + 1):
                    for K in itertools.combinations(I, kk):
                        t = Gk[K]
                        for j in I:
                            if j not in K:
                                t = C.scal(-1, C.mul(eps[j], t))
                        dI = C.add(dI, t)
                if len(r) + 2 * k < 5:
                    assert not any(dI)
                if k == i0:
                    assert dI == Gk[I]
                for j in range(p):
                    if j not in I:
                        dI = C.mul(eps[j], dI)
                total = C.add(total, dI)
        assert total == Gk[tuple(range(p))]
        print(f"    n = {n}, r = {r}, {p} pair(s): G(S) = sum over the cube of pairs, minimal differences = five-point certificates [{time.time() - t0:.0f} s]")
    print(f"(4) the five-point expansion is an exact Moebius identity [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
