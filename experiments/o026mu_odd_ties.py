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
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
