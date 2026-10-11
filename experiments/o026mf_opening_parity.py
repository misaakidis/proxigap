"""o026mf -- the general-N seed step: the parity law of openings.  In the square-wave model the lead of a seed with singles r (|r| <= 3) and pairs P
is the sum over the minimal openings I (|I| = i0 = (5 - |r|)/2) of Vand(r ∪ P_I), each a single five-point Vandermonde with residue 1 at depth
20 + e_I; so an odd number of cheapest openings gives the exact skeleton e_cheapest - E_min, and only even ties can cancel (framework note
section 176).

Definitions (proxigap-0f, sections 172, 175): a pair is {c, c + n/2} (classes mod n), the singles are the unpaired points, an opening I is a set
of pairs, opened with both points; e(B) is the energy of a five-point set, E_min the cheapest committee of the whole configuration.

Claims.
  (1) [P] given the inclusion-exclusion over opened pairs and the restriction rule s_delta(y, t, t) = s_delta(y) (section 172), with the
          openings beyond i0 deeper: each minimal opening is one Vandermonde of depth exactly 20 + e_I whose residue mod pi is 1, so the residue
          of the lead at the cheapest depth is the number of cheapest openings mod 2.  Odd: skeleton = e_cheapest - E_min exactly, and the seed is
          nonzero.  Even: the leading digits cancel.
  (2) [T] On the exhaustive nine-point census at level 64 (scratch census64_9.py, all 715 Galois orbits, true-model skeletons): a unique
          cheapest opening gives the exact skeleton on all 496 orbits; three tied openings give it on all 24; two or four tied openings are
          strictly deeper on all 131, never shallower.  The two-octagons-plus-single maximum (72) is a four-way tie.  Named rows re-checked.
  (3) [T] In the true model the cancelling nine-point seeds at 64 (no one-pair value dominates, section 173) all contain an octagon or the
          8-ball (scratch seeddom9.py, 16 lifts per orbit).
  (4) [D] General N: a configuration with five or more singles is newborn-type (its lead is the singles' own committee sum, handled by the
          level induction); a seed has at most three singles, its lead is decided by the parity of its cheapest openings, and the accidents are
          exactly the even ties, which the two-pair tie formula (sections 164, 172, 175) has to resolve pairwise.
  (5) [T] In the true model the skeleton equals v(sum over ALL minimal openings of Vand(eta of r cup P_I)) - 20 - E_min exactly, on all 11,375
          seven-point seed orbits at 128 and all 651 nine-point orbits with at most five singles at 64 (scratch lead7.py, lead9.py): the
          deeper-openings lemma holds there, and even ties resolve digit by digit (proxigap-0f).  Named rows: the four-way ties and a 128 seed.
Runtime: about 10 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

v2 = lambda x: (x & -x).bit_length() - 1


def energy(S, n):
    return sum(2 ** v2((a - b) % (2 * n)) for a, b in itertools.combinations(S, 2))


def skeleton(C, cs):
    eta = [C.add(C.mono(k), C.mono(-k)) for k in cs]
    s = [0] * C.n
    for S in itertools.combinations(range(len(cs)), 5):
        r = C.mono(0)
        for i, j in itertools.combinations(S, 2):
            r = C.mul(r, C.sub(eta[i], eta[j]))
        s = C.add(s, r)
    return C.val(s) - 20 - min(energy(T, C.n) for T in itertools.combinations(cs, 5))


def openings(cs, n):
    S = set(cs)
    pairs = [(c, c + n // 2) for c in cs if c < n // 2 and c + n // 2 in S]
    paired = {x for pq in pairs for x in pq}
    singles = [c for c in cs if c not in paired]
    i0 = (5 - len(singles)) // 2
    return sorted(energy(singles + [x for pq in I for x in pq], n) for I in itertools.combinations(pairs, i0))


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    rows = (([1, 5, 25, 29, 33, 37, 49, 53, 61], 1, 16), ([1, 5, 17, 25, 33, 49, 53, 57, 61], 3, 24), ([1, 5, 17, 25, 33, 37, 49, 57, 61], 3, 40),
            ([1, 5, 21, 25, 33, 37, 49, 53, 61], 2, 40), ([1, 5, 25, 29, 33, 37, 49, 57, 61], 2, 48), ([1, 5, 17, 25, 29, 33, 37, 49, 61], 4, 48),
            ([1, 5, 17, 21, 25, 33, 37, 49, 53], 4, 72))
    for cs, ties, sk in rows:
        eo = openings(cs, n)
        Emin = min(energy(T, n) for T in itertools.combinations(cs, 5))
        assert eo.count(eo[0]) == ties and skeleton(C, cs) == sk, (cs, eo, sk)
        if ties % 2:
            assert sk == eo[0] - Emin
        else:
            assert sk > eo[0] - Emin
        print(f"    {cs}: {ties} cheapest opening(s) at {eo[0]}, E_min {Emin}: skeleton {sk} ({'= cheapest - E_min' if ties % 2 else 'deeper: even tie'})")
    # the residue of an opening Vandermonde is 1: v(Vand) = 20 + e and the unit part is 1 mod pi (checked on one opening)
    cs = [1, 5, 25, 29, 33, 37, 49, 53, 61]
    op = [1, 5, 25, 29, 61]
    eta = [C.add(C.mono(k), C.mono(-k)) for k in op]
    vd = C.mono(0)
    for i, j in itertools.combinations(range(5), 2):
        vd = C.mul(vd, C.sub(eta[i], eta[j]))
    assert C.val(vd) == 20 + energy(op, n)
    print(f"(1),(2) odd ties exact, even ties deeper on seven named rows; an opening Vandermonde sits at 20 + e [{time.time() - t0:.0f} s]")
    def lead_skeleton(Cc, cs):
        m = Cc.n
        S = set(cs)
        P = [(c, c + m // 2) for c in cs if c < m // 2 and c + m // 2 in S]
        sing = [c for c in cs if c not in {x for pq in P for x in pq}]
        i0 = (5 - len(sing)) // 2
        lead = [0] * m
        for I in itertools.combinations(P, i0):
            pts = sorted(sing + [x for pq in I for x in pq])
            eta = [Cc.add(Cc.mono(k), Cc.mono(-k)) for k in pts]
            vd = Cc.mono(0)
            for i, j in itertools.combinations(range(5), 2):
                vd = Cc.mul(vd, Cc.sub(eta[i], eta[j]))
            lead = Cc.add(lead, vd)
        return Cc.val(lead) - 20 - min(energy(T, m) for T in itertools.combinations(cs, 5))
    for cs, sk in (([1, 5, 17, 21, 25, 33, 37, 49, 53], 72), ([1, 5, 9, 17, 25, 33, 41, 49, 57], 64), ([1, 5, 17, 25, 29, 33, 37, 49, 61], 48)):
        assert lead_skeleton(C, cs) == sk == skeleton(C, cs), cs
    C128 = Cyc(128)
    for cs in ([1, 5, 13, 17, 33, 65, 97], [1, 5, 29, 69, 81, 93, 113]):
        assert lead_skeleton(C128, cs) == skeleton(C128, cs), cs
    print(f"(5) the sum of all minimal openings gives the skeleton: four-way ties 72, 64, 48 at 64 and two seeds at 128 [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
