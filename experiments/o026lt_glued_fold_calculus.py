"""o026lt -- the fold calculus in the 2-adic, with the ends of every period glued: the fold circle is the projective line P^1(F) through the Cayley
chart t = tan(phi) = D/T, nothing is undefined at 2, the fold-plane doubling is t -> 2t/(1 + d t^2), invariant under the chart exchange
t -> 1/(d t), and it glues the accident end (t -> infinity, rho -> -1) to the regular end (t -> 0) (framework note section 169).

Conventions of o026ku: F = Q_2(zeta_(n/2)), L = Q_2(zeta_n) = F(zeta_n), d = zeta_n^2 = zeta_(n/2), sigma = sigma_(1 + n/2) the fold-plane involution
(zeta_n -> -zeta_n), z = q~2 sigma(q1) = T + zeta_n D (T the certificate leg, D the anti-certificate leg, both in F), w = v(z) = v(q1) + v(q~2),
rho = z / sigma(z) the doubled fold rotation (norm one, Hilbert 90).

Claims.
  (1) [P] The Cayley chart.  rho = (1 + zeta_n t)/(1 - zeta_n t) with t = D/T = tan(phi) in P^1(F).  The denominators vanish only at t = +-zeta_n^-1,
          the light cone, which is not in F (zeta_n^-1 is moved by sigma); t = infinity (the certificate leg vanishes) goes to rho = -1, the
          straight angle of the doubled rotation.  So at 2 the doubled fold circle is P^1(F) with its one end glued to -1, and nothing is undefined.
          The missing right angle of section 157 (on the undoubled circle) becomes the honest point -1 after the doubling.
  (2) [P] The fold in the chart.  Squaring z gives the channels (T^2 + d D^2, 2 T D), so the fold-plane doubling is t -> Phi_d(t) = 2t/(1 + d t^2).
          Phi_d is invariant under the chart exchange t -> 1/(d t) (tan <-> cot in the plane's metric).  Its poles (t^2 = -1/d, the right angle) and
          the exchange's fixed points (t^2 = 1/d, the holes) are not in F: -1/d = (i zeta_n^-1)^2, 1/d = (zeta_n^-1)^2.  So over F the fold is
          everywhere defined, and the exchange is free: each accident-side t is glued to the regular-side 1/(d t).  Checked: the channels of z^2.
  (3) [P] / [T] Depths.  v(rho + 1) - n = v(T) - w and v(rho - 1) - n = v(D) - w; one of v(T), v(D) equals w (section 47's dichotomy), so
          v(rho^2 - 1) - 2n = |v(T) - v(D)| = |v(t)|, and v(Phi_d(t)) = n + |v(t)| for v(t) != 0: one fold-plane doubling sends both ends to the
          identity side, one turn plus the distance deeper.  Checked on 80 random configurations at level 64 (69 on the accident side v(t) < 0,
          11 on the regular side; scratch run cayley.py) and on named rows.
  (4) [D] The 2-adic logarithm glues the two ends of the half period: log(-rho) = log(rho), and v(log rho^2) = v(rho^2 - 1) = 2n + |v(t)|, so the
          logarithm cannot tell an accident (rho near -1) from a regular configuration (rho near 1); the side is one bit, which the fold erases.
  (5) [D] Places.  At 2 the fold circle is complete (anisotropic): the right angle, the light cone and the holes are all outside F.  Mod the
          prize prime they are inside F_p (zeta_n in F_p): the light cone exists, the circle is F_p^x = P^1 minus two points, the fold has
          poles, and an exact accident is a coincidence (a fair dart).  At infinity the fold plane is split as well; the Euclidean circle there
          belongs to complex conjugation.  Modulo pi^m an accident of depth e is the glued end itself for m <= n + e: the modular fold calculus is
          the reduction of P^1(F), and modulo one turn the fold sends every angle to the identity.
Runtime: about 2 s.  The prize is not proved.
"""
import sys
import time

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from o026gi_coset_law import Cyc  # noqa: E402
from o026ij_gram_skeleton import galois  # noqa: E402
from o026ku_fold_geometry import pell  # noqa: E402


if __name__ == "__main__":
    t0 = time.time()
    n = 64
    C = Cyc(n)
    sg = 1 + n // 2
    zn, d = C.mono(2), C.mono(4)
    # (1), (2): the light cone and the right angle are outside F
    zinv = C.mono(-2)
    assert galois(C, zinv, sg) == C.scal(-1, zinv)                       # zeta_n^-1 not in F
    ri = C.mul(C.mono(n // 2), zinv)
    assert C.mul(ri, ri) == C.scal(-1, C.mono(-4))                       # (i zeta_n^-1)^2 = -1/d
    assert galois(C, ri, sg) == C.scal(-1, ri)
    print(f"(1),(2) the light cone zeta_n^-1, the right angle i zeta_n^-1 and the holes are moved by sigma: not in F [{time.time() - t0:.0f} s]")
    rows = (([1, 13, 41, 57, 85, 101, 117], -20), ([25, 33, 53, 65, 85, 113, 121], 12), ([1, 5, 9, 17, 33, 37, 113], -68))
    for ks, vt_expected in rows:
        q1, qt = pell(C, ks)
        z, zs = C.mul(qt, galois(C, q1, sg)), C.mul(q1, galois(C, qt, sg))
        w = C.val(z)
        assert C.val(zs) == w
        twoT, twozD = C.add(z, zs), C.sub(z, zs)                         # 2T, 2 zeta_n D
        vT, vD = C.val(twoT) - n, C.val(twozD) - n
        assert min(vT, vD) == w and vD - vT == vt_expected, (ks, vT, vD, w)
        # (2): the channels of z^2 are (T^2 + d D^2, 2TD): 4 z^2 = (2T)^2 + (2 zeta_n D)^2 + 2 (2T)(2 zeta_n D)
        assert C.scal(4, C.mul(z, z)) == C.add(C.add(C.mul(twoT, twoT), C.mul(twozD, twozD)), C.scal(2, C.mul(twoT, twozD)))
        # (3): v(rho + 1) = v(z + sigma z) - w, v(rho - 1) = v(z - sigma z) - w, v(rho^2 - 1) = v(z^2 - sigma z^2) - 2w
        r_plus, r_minus = C.val(twoT) - w, C.val(twozD) - w
        r2 = C.val(C.sub(C.mul(z, z), C.mul(zs, zs))) - 2 * w
        assert (r_plus - n, r_minus - n) == (vT - w, vD - w) and r2 - 2 * n == abs(vD - vT)
        # the doubled element: its tangent depth is n + |v(t)|
        z2, z2s = C.mul(z, z), C.mul(zs, zs)
        T2, D2 = C.val(C.add(z2, z2s)), C.val(C.sub(z2, z2s))
        assert D2 - T2 == n + abs(vD - vT), (ks, D2 - T2)
        side = "accident side" if vD < vT else "regular side"
        print(f"    {ks}: v(t) = {vD - vT} ({side}), v(rho^2 - 1) - 2n = {r2 - 2 * n}, after one doubling v(t') = {D2 - T2}")
    print(f"(3) depths of rho +- 1 and of the doubled tangent on three named rows [{time.time() - t0:.0f} s]")
    print(f"runtime {time.time() - t0:.0f} s. The prize is not proved.")
