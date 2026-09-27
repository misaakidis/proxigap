#!/usr/bin/env python3
r"""O026es -- THE CLASSICAL THEOREMS: Cotes, Thales, the inscribed angle, Apollonius and the power of a point applied to the
certificate of the structured line; Cotes gives gamma^M in closed form on every stratum, the inscribed angle ties the side of the
circle the ends point is on to the parity of the split of S by the deep-hole diameter   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 82.  Runtime ~1 min (engine runs: (32,16,3) M = 2 j = 7;
(32,16,5) M = 4 j = 6; (32,16,9) M = 8 j = 1).  S is the hole-completed set, u_t the M deep holes (u_t^M = x), L_S the ends
polynomial of sections 78 and 80.

 (a) [P]+[T] COTES (the chord product of a regular polygon: prod_t (z - u_t) = z^M - x).  prod_t P_S(u_t) = prod_{s in S} (x - s^M):
     the product of the locator over the deep-hole fibre is the folded locator at the folded point.  On every certificate: 55310
     (M = 2), 82871 (M = 4), 79 (M = 8).
 (b) [P]+[T] COTES ON THE CERTIFICATE.  P_S = -gamma L_S on the fibre, so
         gamma^M = prod_{s in S} (x - s^M) / Res(L_S, z^M - x),      Res = prod_t L_S(u_t) = lead^M prod_i (z_i^M - x),
     with the engine's gamma on every certificate, and the resultant never zero.  At M = 2: gamma^2 = prod (x - s^2)/(L_0^2 - x L_1^2),
     in modulus |gamma|^2 = prod |x - s^2| / | |omega + zeta^j|^2 - |p1|^2 |.
 (c) [P]+[T] THALES, INSCRIBED ANGLE, APOLLONIUS, POWER OF A POINT at M = 2, over C, on the 50305 certificates with p1 != 0:
     each (u - s)/(-u - s) is imaginary (Thales); the sign of T(S) = prod tan((psi - theta_s)/2) is (-1)^{N+}, N+ the number of
     points of S on the arc from u to -u (inscribed angle); sum_s log|tan((psi - theta_s)/2)| = log|(1 - lambda)/(1 + lambda)|
     (Apollonius: additive in the bipolar coordinate of the foci +-u); the power of the ends point z0 = lambda u is lambda^2 - 1,
     and | |omega + zeta^j|^2 - |p1|^2 | = |p1|^2 |lambda^2 - 1|.  Hence on a certificate
         N+ even  <=>  the ends point is inside the circle  <=>  |p1| > |omega + zeta^j|:
     all three on 28570, none on 21735, no mixed case.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at
from o026ec_emergent_symmetry import poly_from_roots

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; g = ns.order_n_elt(n, q); z = lambda k: pow(g, k % n, q); inv = lambda v: pow(v, q - 2, q)
    r64 = next(pow(w, (q - 1) // 64, q) for w in range(2, q) if pow(pow(w, (q - 1) // 64, q), 32, q) == q - 1); C2 = None
    # (a), (b)
    for M, j, a, ncw in ((2, 7, 3, 55310), (4, 6, 5, 82871), (8, 1, 9, 79)):
        roots = list(range(M - 1)); gl, red = line(n, h, M, roots, 1, j, q); (nb, nc), C = certs_at(n, h, a, q, red, gl); zj = z(j); x = z(M // 2)
        assert nc == ncw
        if M == 2: C2 = C
        v = next(pow(r64, k, q) for k in range(64) if pow(r64, M * k, q) == x); rM = pow(r64, 64 // M, q); holes = [v * pow(rM, t, q) % q for t in range(M)]
        assert len(set(holes)) == M and all(pow(ut, M, q) == x for ut in holes)
        for T, gm in C.items():
            S = sorted(T) + roots; P = poly_from_roots(S, g, q); P = P + [0] * (h - len(P)); L = [(P[k] + zj * P[h - M + k]) % q for k in range(M)]
            fibP = fibL = fold = 1
            for ut in holes:
                pu = 1
                for s in S: pu = pu * (ut - z(s)) % q
                fibP = fibP * pu % q; fibL = fibL * (sum(c * pow(ut, i, q) for i, c in enumerate(L)) % q) % q
            for s in S: fold = fold * (x - z(M * s)) % q
            assert fibP == fold and fibL != 0 and pow(gm, M, q) == fold * inv(fibL) % q
            if M == 2: assert fibL == (L[0] * L[0] - x * L[1] * L[1]) % q
        print(f"(a,b) M = {M}: Cotes and gamma^M = prod (x - s^M) / Res(L_S, z^M - x) on all {nc} certificates, Res never 0  [{time.time()-t0:.0f}s]")
    # (c)
    wc = lambda k: cmath.exp(2j * math.pi * k / n); psi = 2 * math.pi / 64; uc = cmath.exp(1j * psi); zjc = wc(7); tab = Counter(); n1 = 0
    for T in C2:
        S = sorted(T) + [0]; p1 = sum(wc(s) for s in S); om = wc(sum(S))
        if abs(p1) < 1e-9: continue
        Np = sum(1 for s in S if 1 <= s <= 16); chord = abs(om + zjc); Tt = 1.0; tau = 0.0
        for s in S:
            assert abs(((uc - wc(s)) / (-uc - wc(s))).real) < 1e-9
            t_ = math.tan((psi - 2 * math.pi * s / n) / 2); Tt *= t_; tau += math.log(abs(t_))
        lam = (1 + zjc * om.conjugate()) / p1.conjugate() / uc; assert abs(lam.imag) < 1e-9; lam = lam.real
        assert (Tt > 0) == (Np % 2 == 0) and abs(abs((1 - lam) / (1 + lam)) - math.exp(tau)) < 1e-7 * max(1, math.exp(tau))
        assert abs(abs(chord ** 2 - abs(p1) ** 2) - abs(p1) ** 2 * abs(lam * lam - 1)) < 1e-7
        tab[(Np % 2 == 0, abs(lam) < 1, abs(p1) > chord)] += 1; n1 += 1
    assert n1 == 50305 and dict(tab) == {(True, True, True): 28570, (False, False, False): 21735}, (n1, tab)
    print(f"(c) M = 2: Thales, the split parity, the Apollonius sum and the power of the ends point on {n1}; even split <=> inside <=> |p1| > twist chord: 28570 / 21735  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
