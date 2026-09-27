#!/usr/bin/env python3
r"""O026fc -- PARITY AND SIGNS: on the level-2 line at rung 3 (gamma real) the certificate parameter is
    gamma = 2^{D-2} (PS - PC) / cos(Delta/2) = -2^{D-1} (PS + PC) / l,
PS and PC the products of the sines and of the cosines of the half-angles (psi - theta_s)/2 from the deep hole, and its sign is
    sign(gamma) = (-1)^{N-} sign(T - 1) sign(cos(Delta/2)),
three parities: the number of points past the antipode of the deep hole, the split by the deep-hole diameter, and the carry of
the index sum (which square root of the angular sum)   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 87.  Runtime ~20 s (one engine run: (32,16,3), M = 2, hole 0,
e = 1, j = 7).  S the hole-completed set, D = |S| = 14, angles theta_s = 2 pi a_s / n with the indices a_s in [0, n),
Theta = sum theta_s UNREDUCED, A = sum a_s, Delta = theta_j - Theta, psi = pi/32, T = PS/PC, p1 = l e^{i(psi - Delta/2)},
N+ = #{1 <= a_s <= 16}, N- = #{a_s >= 17}.

 (a) [P]+[T] u - s = 2i sin((psi - theta_s)/2) e^{i(psi + theta_s)/2}: the chord points along the half-sum of the angles.  Hence
     P(u) = -E PS, P(-u) = E PC with E = 2^D e^{i(D psi + Theta)/2} (D = 2 mod 4), and with gamma = -A(x)/(omega + zeta^j) =
     B(x)/(omega conj(p1)) the two forms above: the first on all 47329 certificates with cos(Delta/2) != 0, the second on all
     50305 with p1 != 0.  gamma is real on all 55310.
 (b) [P]+[T] sign(PC) = (-1)^{N-}, sign(PS) = (-1)^{N+ + N-}, sign(T) = (-1)^{N+}, and cos(Delta/2) = cos(theta_j/2 - pi A/n)
     depends on A modulo 2n: the carry.  On every certificate.
 (c) [P]+[T] The sign law on all 55310 (on the 7981 with cos(Delta/2) = 0 through the second form).  By stratum, negative /
     positive: free (p1 = 0) 2963 / 2042; omega = -zeta^j 4650 / 3331; the rest 27332 / 14992; total 34945 / 20365 (section 84.4).
 (d) [T] Among the 42324 generic certificates the classes (N- mod 2, T > 1, cos > 0) are populated 14204, 7722, 8070, 4396, 5058,
     2874; T > 1 does not occur with N- even.  Not explained.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at

q = 1179649

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; j = 7; gl, red = line(n, h, 2, [0], 1, j, q); (nb, nc), C = certs_at(n, h, 3, q, red, gl); assert nc == 55310
    wc = lambda k: cmath.exp(2j * math.pi * k / n); psi = math.pi / 32; tj = 2 * math.pi * j / n; x = wc(1); uc = cmath.exp(1j * psi)
    f1 = f2 = n1 = n2 = law = 0; tab = Counter(); strata = Counter()
    for T in C:
        S = sorted(T) + [0]; D = len(S); P = [1 + 0j]
        for s in S: P = [((P[i - 1] if i else 0) - wc(s) * (P[i] if i < len(P) else 0)) for i in range(len(P) + 1)]
        A_ = sum(P[2 * i] * x ** i for i in range(8)); B_ = sum(P[2 * i + 1] * x ** i for i in range(7)); om = wc(sum(S)); p1 = sum(wc(s) for s in S)
        gam = (-A_ / (om + wc(j))) if abs(om + wc(j)) > 1e-9 else (B_ / (om * p1.conjugate())); assert abs(gam.imag) < 1e-6 * (1 + abs(gam)); gam = gam.real
        th = [2 * math.pi * s / n for s in S]; PS = math.prod(math.sin((psi - t) / 2) for t in th); PC = math.prod(math.cos((psi - t) / 2) for t in th)
        A = sum(S); E = 2 ** D * cmath.exp(1j * (D * psi + 2 * math.pi * A / n) / 2); Pu = math.prod(uc - wc(s) for s in S); Pmu = math.prod(-uc - wc(s) for s in S)
        assert abs(Pu + E * PS) < 1e-6 * (1 + abs(Pu)) and abs(Pmu - E * PC) < 1e-6 * (1 + abs(Pmu))
        cosd = math.cos(tj / 2 - math.pi * A / n); Nm = sum(1 for s in S if s >= 17); Np = sum(1 for s in S if 1 <= s <= 16)
        assert (PC > 0) == (Nm % 2 == 0) and (PS > 0) == ((Np + Nm) % 2 == 0) and abs(cosd - math.cos(tj / 2 - math.pi * (A % (2 * n)) / n)) < 1e-12
        if abs(cosd) > 1e-9: n1 += 1; f1 += abs(gam - 2 ** (D - 2) * (PS - PC) / cosd) < 1e-6 * (1 + abs(gam))
        if abs(p1) > 1e-9:
            ell = (p1 / cmath.exp(1j * (psi - (tj - 2 * math.pi * A / n) / 2))); assert abs(ell.imag) < 1e-9; ell = ell.real
            n2 += 1; f2 += abs(gam + 2 ** (D - 1) * (PS + PC) / ell) < 1e-6 * (1 + abs(gam))
        Tt = PS / PC
        pred = ((1 if Nm % 2 == 0 else -1) * (1 if Tt > 1 else -1) * (1 if cosd > 0 else -1)) if abs(cosd) > 1e-9 else (-1 if (PS + PC) / ell > 0 else 1)
        law += (gam > 0) == (pred > 0); kind = "free" if abs(p1) < 1e-9 else ("pole" if abs(cosd) < 1e-9 else "rest"); strata[(kind, gam > 0)] += 1
        if kind == "rest": tab[(Nm % 2, Tt > 1, cosd > 0)] += 1
    assert (f1, n1, f2, n2, law) == (47329, 47329, 50305, 50305, 55310), (f1, n1, f2, n2, law)
    assert dict(strata) == {("free", False): 2963, ("free", True): 2042, ("pole", False): 4650, ("pole", True): 3331, ("rest", False): 27332, ("rest", True): 14992}, strata
    assert dict(tab) == {(0, False, True): 14204, (0, False, False): 7722, (1, False, False): 8070, (1, False, True): 4396, (1, True, True): 5058, (1, True, False): 2874}, tab
    print(f"(a) gamma = 2^(D-2)(PS - PC)/cos(Delta/2) on {f1}; gamma = -2^(D-1)(PS + PC)/l on {f2}  [{time.time()-t0:.0f}s]")
    print(f"(b,c) the three parities and the sign law on all {law}; negative / positive 34945 / 20365 by stratum {dict(strata)}")
    print(f"(d) generic classes {dict(tab)}; T > 1 never with N- even")
    print("OK -- the prize is not proved")
