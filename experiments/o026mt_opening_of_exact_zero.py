"""o026mt -- a seed is a small opening of an exact zero: closing its quarter-turn pairs into diameters kills the certificate, the order of
vanishing is e = (5 - s)/2 for s singles (1 or 2, whatever N), each opened pair is a right angle at depth v(1 - i) = n/2 whose orientation
is the lift, and the octagon's two openings tie by Pythagoras; with the review's corrections to M20-M22 (mod + fold plane note
MOD_FOLD_PLANE_20261011.md, section M23).

Conventions of o026gi / o026kj.  A seed has p quarter-turn pairs {a_j, i a_j} and s = N - 2p <= 3 singles (sections 176, 182).  Writing the
pair as {a, -a u}, u = 1 is the diameter (antipodal pair) and u = -i, i the two right angles; t = u - 1 = -pi + s_u pi^2 with pi = 1 - i,
v(pi) = n/2, s_u the orientation bit.  eta(x) = x + 1/x, hole factor h = 2 - eta(x)^2 = -eta(x^2).

Claims.
  (1) [P] The exact zero and its order.  By section 116, G_N(x, -x, rest) = -h^2 G_(N-2)(rest), and G_m = 0 for odd m < 5 (no committee).
          Closing m pairs of a seed leaves G_(N-2m), so G vanishes iff at most e - 1 pairs stay open, e = (5 - s)/2: e = 1 with three singles,
          e = 2 with one single, for every N.  A polynomial in t_1..t_p that vanishes whenever at most e - 1 of the t_j are nonzero has only
          monomials in at least e distinct t_j, so G vanishes to order >= e at the exact zero, and modulo order e + 1 its order-e part is the
          signed sum over the C(p, e) minimal openings (section 176; a closed pair gives -eta(x^2)^2 = eta(x^4) mod 2).  That this part
          leads is (D) (review 3).  Checked: N = 7 with p = 2, 3 and N = 9 with p = 4 at 64 (zero iff <= e - 1 open).
  (2) [P] Opening and orientation.  At u = -i, i the opening t = -pi + s_u pi^2 has depth n/2, and the two orientations differ by 2i, depth n:
          they agree to first order in pi, so the orientation (a lift of one pair point, section 114) first enters one order above the
          leading one.  Every committee holding both points of a pair carries its chord factor (1 - u) (G_5(y, -y u, r) vanishes at u = 1).
          Checked: G_5(y, -y, r) = 0 on random r; 1 - i has depth n/2 and 2i depth n.
  (3) [P] Pythagoras of the octagon.  For pairs an eighth turn apart (b = zeta_8 a), b^4 = -a^4, so eta(a^4) + eta(b^4) = 0, i.e.
          h_A^2 + h_B^2 = 4: the two minimal openings of an octagon seed tie, and their difference is the rotation tie of M21.  Checked exactly.
  (4) [T] Review corrections.  The section 131 zero-pair transients at 128 are lift-dependent: (1, 5, 17, 41, 49, 97, 101) has skeleton 44
          and u = 68 / 92 (64 lifts each), (1, 5, 9, 33, 37, 49, 81) skeleton 44 and u = 68 / 84; so M21's "lift-independent padding" for
          sets without a pair was a sample statement [X].  They are not seeds.
  (5) [T] The lift part by e (maxima of u = fe - skeleton over all lifts).  N = 7: e = 1 (p = 2): 28 at 64, 68 = n/2 + 4 at 128 (M22,
          exhaustive two-pair census; attained on the W = 72 cousin (1, 5, 9, 37, 53, 65, 73)); e = 2 (p = 3): 68 = n + 4 at 64 (the
          section 110 orbit), 36 at 128 (section 131, exhaustive).  N = 9 at 64 (peer census, sections 173, 187): e = 1 (p = 3): 12; e = 2 (p = 4): 0.
          Named rows re-checked here: the orbit (68 at 64) and the W = 72 cousin (52 / 68 at 128).
      [C] u <= e n/2 + 4 at a seed's birth, on even ties of the minimal openings (u = 0 on odd ties, section 187): the deep orientation cancels at most e orders past the shallow one.  Since e <= 2 for every
          seed of every N, this is lemma (U), u <= n + 4, uniformly in N.  It replaces M21's (p - 1) n/2 + 4 [X].
Runtime: about 6 s.  The prize is not proved.
"""
import collections
import itertools
import random
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026kj_rotation_pencil import energy, lifted, skeleton  # noqa: E402


def u_hist(C, cs):
    n = C.n
    sk = skeleton(C, cs)
    E = min(energy(S, n) for S in itertools.combinations(cs, 5))
    h = collections.Counter()
    for L in range(128):
        h[C.val(C.G(lifted(cs, L, n))) - (4 * len(cs) + n + E) - sk] += 1
    return sk, dict(sorted(h.items()))


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    A = lambda k: k + n                       # the antipode
    # (1) vanishing pattern
    assert not any(C.G([1, 5, 9]))
    for a, b, c, r in ((1, 13, 21, 9), (5, 29, 41, 17), (1, 25, 37, 53)):
        assert not any(C.G([a, A(a), b, A(b), c, c + 32, r])) and any(C.G([a, A(a), b, b + 32, c, c + 32, r]))   # p = 3, s = 1, e = 2
    for a, b, r1, r2, r3 in ((1, 13, 9, 29, 45), (5, 21, 1, 33, 57), (9, 25, 13, 37, 61)):
        assert not any(C.G([a, A(a), b, A(b), r1, r2, r3])) and any(C.G([a, A(a), b, b + 32, r1, r2, r3]))     # p = 2, s = 3, e = 1
    assert not any(C.G([1, A(1), 13, A(13), 21, A(21), 25, 57, 9])) and any(C.G([1, A(1), 13, A(13), 21, 53, 25, 57, 9]))  # N = 9, p = 4
    print(f"(1) closing pairs: zero iff at most e - 1 stay open, e = (5 - s)/2 (N = 7, 9) [{time.time() - t0:.0f} s]")
    # (2) opening and orientation
    pi, two_i = C.sub(C.mono(0), C.mono(n // 2)), C.scal(2, C.mono(n // 2))
    assert C.val(pi) == n // 2 and C.val(two_i) == n
    rng = random.Random(4)
    for _ in range(10):
        y, r = rng.randrange(1, 2 * n, 4), rng.sample(range(1, 2 * n, 4), 3)
        if len({k % n for k in [y] + r}) == 4:
            assert not any(C.G([y, A(y)] + r))
    print(f"(2) v(1 - i) = n/2, v(2i) = n; G_5 vanishes on a diameter [{time.time() - t0:.0f} s]")
    # (3) Pythagoras
    eta4 = lambda k: C.add(C.mono(4 * k), C.mono(-4 * k))
    hsq = lambda k: C.mul(C.add(C.mono(2 * k), C.mono(-2 * k)), C.add(C.mono(2 * k), C.mono(-2 * k)))
    for a in range(1, 2 * n, 4):
        b = a + n // 4                        # an eighth turn
        assert not any(C.add(eta4(a), eta4(b)))
        assert C.add(hsq(a), hsq(b)) == C.scal(4, C.mono(0))
    print(f"(3) eta(a^4) + eta(b^4) = 0 and h_A^2 + h_B^2 = 4 for pairs an eighth turn apart [{time.time() - t0:.0f} s]")
    # (4) transients at 128, (5) named maxima
    C128 = Cyc(128)
    assert u_hist(C128, [1, 5, 17, 41, 49, 97, 101]) == (44, {68: 64, 92: 64})
    assert u_hist(C128, [1, 5, 9, 33, 37, 49, 81]) == (44, {68: 64, 84: 64})
    print(f"(4) zero-pair transients at 128: u = 68/92 and 68/84 by the lift [{time.time() - t0:.0f} s]")
    assert max(u_hist(C, [1, 5, 9, 17, 33, 37, 49])[1]) == 68
    sk, h = u_hist(C128, [1, 5, 9, 37, 53, 65, 73])
    assert set(h) == {52, 68}, h
    print(f"(5) maxima: orbit u = 68 = n + 4 at 64 (e = 2); W = 72 cousin u = 52 / 68 = n/2 + 4 at 128 (e = 1) [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
