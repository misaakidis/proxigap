"""o026ix -- the parity polynomial is a fourth power two octaves down, the depth pattern unfolds one digit per octave, and the deep
configurations are newborns (framework section 108).

Setting as in o026iu: G = sum_e c_e zeta^e, content m = min v2(c_e), parity polynomial H = (G / 2^m) mod 2 in F_2[x]/(x^n + 1) = F_2[x]/(x+1)^n,
position j* = ord_{x=1} H, v(G) = n m + j*.
Claims.
  (1) [P]/[T] the wound counts sit on harmonics e = 2 mod 4 (G = x^2 P(x^4), G on the perpendicular axis of the fold plane, kappa G = -G), so
          by Frobenius H = x^2 Ptilde(x)^4 with Ptilde = P mod 2 of degree < n/4: every irreducible factor of H other than x and x + 1 has
          multiplicity a multiple of 4, j* = 4 ord_{x=1} Ptilde, and j* = 4 mod 8 says ord_{x=1} Ptilde is odd.  Named: the deepest level-64
          tail (1, 9, 17, 49, 69, 97, 101) has H = x^10 (x+1)^36 (x^2+x+1)^4; (21, 45, 61, 69, 77, 97, 101) has H = x^18 (x+1)^28.  All 28
          seven-point shapes of o026ij at level 64 and the three named configurations checked by factoring over F_2.
  (2) [T] the Gram determinant's own position (o026ij's det M, content and ord_{x=1}) is 0 mod 8 on all 28 shapes, and its t-order minus twice the
          skeleton is 40 + 2 E_min - n (content): no "skeleton + constant" law.
  (3) [T] octave rule: lifting a configuration one octave sends (m, j*) to ((m+1)/2, j*) if m is odd and (m/2, n + j*) if m is even (this is
          level independence v(G_2n) = v(G_n) + n in the odometer), so the content unrolls into top bits of the position and the limit
          pattern is v(G_b) - n_b at the birth level b.  Checked 64 -> 128 -> 256 on (1, 37, 85, 93, 113, 117, 121): (2, 28) -> (1, 92) ->
          (1, 92); (1, 5, 13, 21, 29, 45, 61): (3, 12) -> (2, 12) -> (1, 140); (21, 45, 61, 69, 77, 97, 101): (3, 28) -> (2, 28) -> (1, 156).
          The tail (1, 9, 17, 49, 69, 97, 101) is a birth-level transient: 292 at 64 but 324 (not 356) at 128, then 452 = 324 + 128 at 256,
          limit pattern 196.
  (4) [T] newborns carry the depth.  A configuration is a lift if admissible one level down (all pair energies <= n/4) and a newborn if some
          pair has energy n/2 (the two points differ by a quarter turn: antipodal after one fold, equal after two).  Random seven-point
          samples: level 64 (600): 52 lifts with excess <= 16 and 548 newborns with excess up to 72, every excess >= n/2 (63) and >= n (5) a
          newborn; level 128 (120): 49 lifts with excess <= 48, 71 newborns up to 72, both excesses >= n/2 newborns.  All four named deep
          configurations are newborns.  A dilation (all points 1 mod 8) is a newborn whose excess is twice its preimage's (section 107), so
          the induction over octaves (lifts by level independence, dilations by the doubling law) reduces the bound to the seeds: newborns
          with points in both classes mod 8.
Runtime: about 15 s.
"""
import itertools
import sys
import time
from collections import defaultdict

import sympy
from sympy import Poly, factor_list, symbols

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026hd_quadratic_defect import random_configs  # noqa: E402
from o026ij_gram_skeleton import alphabets, det, e_min, excesses  # noqa: E402
from o026iu_turns_and_position import content_and_position  # noqa: E402

v2 = lambda y: (y & -y).bit_length() - 1
x = symbols("x")


def parity_factors(G):
    m = min(v2(abs(c)) for c in G if c)
    P = sum(((abs(c) >> m) & 1) * x ** e for e, c in enumerate(G))
    out = {}
    for fac, mult in factor_list(P, modulus=2)[1]:
        fp = Poly(fac, x, modulus=2)
        key = "x" if fp.degree() == 1 and fp.eval(0) % 2 == 0 else ("x+1" if fp.degree() == 1 else str(fp.as_expr()))
        out[key] = mult
    return m, out


def moment(C, ks):
    n = C.n
    eta, xi = alphabets(C, ks)
    pe, px = [[C.mono(0)] for _ in ks], [[C.mono(0)] for _ in ks]
    for k in range(len(ks)):
        for _ in range(4):
            pe[k].append(C.mul(pe[k][-1], eta[k]))
            px[k].append(C.mul(px[k][-1], xi[k]))
    M = [[None] * 5 for _ in range(5)]
    for i in range(5):
        for j in range(5):
            s = [0] * n
            for k in range(len(ks)):
                s = C.add(s, C.mul(pe[k][i], px[k][j]))
            M[i][j] = s
    return M


SHAPES64 = [[1, 5, 13, 21, 29, 45, 61], [1, 5, 13, 29, 37, 45, 61], [1, 5, 13, 21, 29, 53, 61], [1, 5, 9, 13, 29, 45, 61], [1, 5, 9, 13, 21, 29, 61],
            [1, 5, 9, 13, 29, 37, 61], [1, 5, 13, 17, 29, 45, 61], [1, 5, 13, 17, 21, 29, 61], [1, 5, 13, 17, 29, 37, 61], [1, 5, 13, 29, 33, 45, 61],
            [1, 5, 13, 21, 29, 33, 61], [1, 5, 13, 29, 33, 37, 61], [1, 5, 9, 13, 25, 29, 61], [1, 5, 9, 13, 21, 25, 29], [1, 5, 9, 13, 21, 25, 45],
            [1, 5, 9, 13, 25, 37, 45], [1, 5, 9, 21, 25, 37, 53], [1, 5, 9, 13, 29, 41, 61], [1, 5, 9, 13, 21, 29, 41], [1, 5, 9, 13, 21, 41, 45],
            [1, 5, 9, 13, 37, 41, 45], [1, 5, 9, 21, 37, 41, 53], [1, 5, 13, 17, 29, 49, 61], [1, 5, 13, 17, 21, 29, 49], [1, 5, 13, 17, 21, 45, 49],
            [1, 5, 13, 17, 37, 45, 49], [1, 5, 17, 21, 37, 49, 53], [1, 9, 17, 25, 41, 49, 57]]
NAMED = [[1, 9, 17, 49, 69, 97, 101], [1, 37, 85, 93, 113, 117, 121], [21, 45, 61, 69, 77, 97, 101]]

if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    for ks in SHAPES64 + NAMED:
        G = C.G(ks)
        assert all(e % 4 == 2 for e, c in enumerate(G) if c), ("claim 1 harmonics", ks)
        m, fac = parity_factors(G)
        mG, jG = content_and_position(C, G)
        assert m == mG and fac["x+1"] == jG and jG % 8 == 4 and fac["x"] % 4 == 2, ("claim 1", ks, fac)
        assert all(mult % 4 == 0 for key, mult in fac.items() if key not in ("x", "x+1")), ("claim 1 fourth power", ks, fac)
    assert parity_factors(C.G([1, 9, 17, 49, 69, 97, 101])) == (4, {"x": 10, "x+1": 36, "x**2 + x + 1": 4})
    assert parity_factors(C.G([21, 45, 61, 69, 77, 97, 101])) == (3, {"x": 18, "x+1": 28})
    print(f"(1) H = x^2 Ptilde^4 on 31 configurations: x-power 2 mod 4, (x+1)-power 4 mod 8, all other factors to a multiple of 4; "
          f"tail H = x^10 (x+1)^36 (x^2+x+1)^4 [{time.time() - t0:.0f} s]")
    for ks in SHAPES64:
        D = det(C, moment(C, ks), 5)
        mD, jD = content_and_position(C, D)
        ex, dex = excesses(n, ks)
        assert jD % 8 == 0 and jD - dex == 40 + 2 * e_min(ks, n) - n * mD, ("claim 2", ks)
    print(f"(2) Gram determinant position 0 mod 8 on 28 shapes; ord - 2 skeleton = 40 + 2 E_min - n content [{time.time() - t0:.0f} s]")
    expect = {(1, 37, 85, 93, 113, 117, 121): [(2, 28), (1, 92), (1, 92)], (1, 5, 13, 21, 29, 45, 61): [(3, 12), (2, 12), (1, 140)],
              (21, 45, 61, 69, 77, 97, 101): [(3, 28), (2, 28), (1, 156)], (1, 9, 17, 49, 69, 97, 101): [(4, 36), (2, 68), (1, 196)]}
    for ks, rows in expect.items():
        got = []
        for lvl in (64, 128, 256):
            Cl = Cyc(lvl)
            got.append(content_and_position(Cl, Cl.G(list(ks))))
        assert got == rows, ("claim 3", ks, got)
        for (m0, j0), (m1, j1), lvl in zip(got, got[1:], (64, 128)):
            if ks != (1, 9, 17, 49, 69, 97, 101) or lvl == 128:
                assert (m1, j1) == (((m0 + 1) // 2, j0) if m0 % 2 else (m0 // 2, lvl + j0)), ("claim 3 rule", ks, lvl)
    assert Cyc(128).val(Cyc(128).G([1, 9, 17, 49, 69, 97, 101])) == 324
    print(f"(3) octave rule (m, j*) -> ((m+1)/2, j*) or (m/2, n + j*) on three configurations to level 256; the tail is a transient at 128 "
          f"(324, not 356) [{time.time() - t0:.0f} s]")
    for lvl, cnt, seed, exp in ((64, 600, 21, {("lift", 52, 16, 0, 0), ("newborn", 548, 72, 63, 5)}),
                                (128, 120, 22, {("lift", 49, 48, 0, 0), ("newborn", 71, 72, 2, 0)})):
        Cl = Cyc(lvl)
        cls = defaultdict(list)
        for ks in random_configs(lvl, 7, cnt, seed):
            pe = [2 ** v2((a - b) % (2 * lvl)) for a, b in itertools.combinations(ks, 2)]
            E = e_min(ks, lvl)
            ex = Cl.val(Cl.G(list(ks))) - (28 + lvl + E)
            assert max(pe) <= lvl // 2
            cls["newborn" if max(pe) == lvl // 2 else "lift"].append(ex)
        got = {(k, len(v), max(v), sum(e >= lvl // 2 for e in v), sum(e >= lvl for e in v)) for k, v in cls.items()}
        assert got == exp, (lvl, got)
    for ks in NAMED + [[9, 25, 41, 97, 101, 109, 121]]:
        assert max(2 ** v2((a - b) % 128) for a, b in itertools.combinations(ks, 2)) == 32
    print(f"(4) level 64: lifts (52) excess <= 16, newborns (548) up to 72 with all 63 cases >= 32 and all 5 cases >= 64; level 128: lifts "
          f"(49) <= 48, newborns (71) up to 72; the named deep configurations are newborns [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
