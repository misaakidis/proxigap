"""o026ma -- where the lift part lives: the committee expansion carries the full depth of the certificate, lifts included, and the five-point
units are not phases (not roots of unity within one turn), so the lift part u is set by the units' further digits, the second binary layer
(mod + fold plane note MOD_FOLD_PLANE_20261011.md, section M17).

Conventions of o026gi / o026kj.  Committee expansion (section 58): X = sum over five-point committees S of G5(S) w_S with
w_S = prod over the other points of (x^-2 - x^2).

Claims.
  (1) [T] v(X) = v(G) on all 240 tested certificates at level 64 (60 class sets, half of them with floor excess >= 40, each at lift 0 and three
          random lift patterns; scratch committee_u.py), the remainder G - X lying 96 to 208 ticks above the floor.  So the whole excess,
          skeleton and lift part, is decided by the 21 committee terms.
  (2) [T] The five-point units are not phases: the best agreement of G5(S) with +-2 zeta^a Vand(eta_S) over all a is 6 ticks beyond the leading
          term on 47 of 60 random five-point sets (12, 14 or 28 on the rest; scratch fivepoint_phase.py).  So a committee is not "its Vandermonde
          times an angle" to within one turn, and the lift part cannot be read as per-committee phases.
  (3) [P] A lift x -> -x multiplies by (1 + pi)^n = -1, which is 1 mod 2: lifts are invisible to the characteristic-2 rule of section M16 and act
          only through the five-point units' digits below one turn (section 114: a lift moves G5 at relative depth n - e*, e* the point's
          deepest odd chord).  This is why u is a second-layer quantity (u = 4 mod 8, u <= [X] n -> n + 4 in the data, attained on the section 110 orbit; review M20) and why its general rule needs the
          Witt-length-2 normalisation of H = G/2 (the peer lanes of sections 158, 165, 172).
Runtime: about 2 s.  The prize is not proved.
"""
import itertools
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402

n = 64
C = Cyc(n)


def expansion(ks):
    tot = [0] * n
    for S in itertools.combinations(range(len(ks)), 5):
        w = C.mono(0)
        for i in range(len(ks)):
            if i not in S:
                w = C.mul(w, C.sub(C.mono(-2 * ks[i]), C.mono(2 * ks[i])))
        tot = C.add(tot, C.mul(C.G([ks[i] for i in S]), w))
    return tot


def vand(ks):
    eta = [C.add(C.mono(k), C.mono(-k)) for k in ks]
    r = C.mono(0)
    for i, j in itertools.combinations(range(len(ks)), 2):
        r = C.mul(r, C.sub(eta[i], eta[j]))
    return r


def phase_agreement(ks):
    G5, V, best = C.G(ks), vand(ks), -1
    base = C.val(G5)
    for a in range(2 * n):
        for s in (1, -1):
            d = C.val(C.sub(G5, C.scal(2 * s, C.mul(V, C.mono(a)))))
            best = max(best, 10 ** 6 if d is None else d - base)
    return best


if __name__ == "__main__":
    t0 = time.time()
    for ks in ([1, 5, 9, 17, 25, 49, 57], [1 + 64, 5, 9 + 64, 17, 25, 49 + 64, 57], [5, 9, 21, 29, 37, 41, 53], [5, 9 + 64, 21, 29, 37 + 64, 41, 53]):
        assert C.val(expansion(ks)) == C.val(C.G(ks)), ks
    print(f"(1) committee expansion carries the full depth, lifts included (named rows) [{time.time() - t0:.0f} s]")
    assert phase_agreement([93, 37, 33, 73, 85]) == 6 and phase_agreement([93, 77, 45, 61, 33]) == 28
    print(f"(2) five-point units are not phases: agreement 6 and 28 ticks on named sets [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
