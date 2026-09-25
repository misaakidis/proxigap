#!/usr/bin/env python3
r"""O026dz -- THE REMAINDER FORM OF THE CERTIFICATE, AND THE PROOF CHAIN IN THIS FRAMING: on a carrier line, gamma is bad iff
some hole-completed locator P has  P mod (z^M - x) = -gamma (P_low + zeta^j P_top)  -- the values of P at the M lifts of the
folded point (the deep holes) proportional to its two ends -- with the extra rows of a rung given by z^k P mod (z^M - x).  The
rotation mechanism is one line: P = G(z^M) K(z), deg K < M, gives P mod (z^M - x) = G(x) K and ends = (G_0 + zeta^j G_{m'}) K.
The reflection mechanism at M = 2 is the remainder (A(x), B(x)) with A(x) = 0 and A's end zero   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 66; core note THE_PHASE_MATRIX section 9.  Runtime ~1 min.

 (a) [P] P(z) = sum_q z^q Q_q(z^M) = sum_q z^q Q_q(x)  (mod z^M - x): the vector U = (Q_q(x))_q is the remainder of P modulo the
     deep-hole polynomial z^M - x, i.e. P evaluated at the M-th roots of x (the M lifts of the folded point) in the monomial
     basis of F[z]/(z^M - x).  W = (Q_{q,0} + zeta^j Q_{q,m'})_q = P_low + zeta^j P_top (low block of M coefficients, top block
     shifted by M m').  The certificate at rung M+1 is  P mod (z^M - x) = -gamma (P_low + zeta^j P_top)  plus row 0 of
     z P mod (z^M - x) against zeta^j P_{M m' - 1}; rung M + k reads rows 0..k-1 of z P mod (z^M - x), etc.
     Verified on all certificates of (32,16,3), (32,16,4), (32,16,5), (32,16,9).
 (b) [P] ROTATION IN ONE LINE.  P = G(z^M) K(z), deg K < M:  P mod (z^M - x) = G(x) K(z);  P_low = G_0 K, P_top = G_{m'} K;  so the
     two sides are proportional with -gamma = G(x)/(G_0 + zeta^j G_{m'}) whatever K is.  Verified on all periodic certificates.
 (c) [P] REFLECTION AT M = 2.  Remainder (A(x), B(x)), ends (P_0 + zeta^j P_{D-2}, P_1): the mirror family gives A(x) = 0 and
     P_0 = -zeta^j (both coordinates of row 0 zero) and B(x)/P_1 = -gamma with the extra row automatic.  Verified on all
     5992 dihedral certificates.
 (d) [D] THE CHAIN.  0. reduce to carrier lines (open: (R)/(star) of the corpus);  1. the degree rule (row by row, [P]);
     2. classification: remainder proportional to ends  =>  rotation stratum, or (M = 2 only) reflection stratum
        (sufficiency [P]; necessity [T] on 1600+ lines at n = 32, open in general -- this is (O2Z) in this framing);
     3. census: C_1-shaped with at most one pin, plus the dihedral count at M = 2 ([P] given 2);
     4. field-freeness: root-of-unity equalities and exact minors ((K) on the line, [P] given 2);
     5. the crossing: the exponent of C_1 doubles per unfold from four parameters at the singularity ([P] given 1-4).
     Two open steps, 0 and the necessity in 2, replace the corpus's four.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul, polydiv, ev

def polymod(P, mod):
    P = list(P); d = len(mod) - 1
    for i in range(len(P) - 1, d - 1, -1):
        c = P[i]
        if c:
            for k in range(d + 1): P[i - d + k] = (P[i - d + k] - c * mod[k]) % Q
    return P[:d]

if __name__ == "__main__":
    t0 = time.time()
    for (n, N, a, M, roots, e) in ((32, 16, 3, 2, [0], 1), (32, 16, 4, 2, [0], 1), (32, 16, 5, 4, [0, 1, 2], 1), (32, 16, 9, 8, list(range(7)), 1)):
        g, mp, red, (nbad, ncert), C = build(n, N, a, M, roots, e); D = n - N; x = pow(g, (M // 2) * e, Q); zj = pow(g, mp, Q); step = n // M
        c = poly_from_roots(roots, g); mod = [(-x) % Q] + [0] * (M - 1) + [1]
        nper = ndih = 0
        for T, gm in C:
            P = polymul(c, poly_from_roots(sorted(T), g)); P = P + [0] * (D - len(P))
            R = polymod(P, mod); ends = [(P[q] + zj * P[M * mp + q]) % Q for q in range(M)]
            assert all((R[q] + gm * ends[q]) % Q == 0 for q in range(M)), "(a) remainder form"
            for k in range(1, a - M + 1):   # extra rows: rows 0..a-M-1 of z^k P mod (z^M - x)
                Rk = polymod([0] * k + P, mod)
                assert all((Rk[q] + gm * ((P[q - k] if q >= k else 0) + zj * (P[M * mp + q - k] if M * mp + q - k >= 0 else 0)) % Q) % Q == 0 for q in range(a - M - k + 1)), "(a) extra rows"
            # (b) periodic: P = G(z^M) K with deg K < M
            S = T | set(roots); full = [b for b in range(step) if all((b + step * i) in S for i in range(M))]
            Gz = [1]
            for b in full: Gz = polymul(Gz, [(-pow(g, M * b, Q)) % Q] + [0] * (M - 1) + [1])
            K = polydiv(P, Gz); G = [Gz[M * i] for i in range(len(Gz) // M + 1)]
            if len(K) - 1 < M:
                nper += 1; Gx = ev(G, x); den = (G[0] + zj * (G[mp] if len(G) > mp else 0)) % Q
                Kp = K + [0] * (M - len(K))
                assert R == [Gx * Kp[q] % Q for q in range(M)] and ends == [den * Kp[q] % Q for q in range(M)] and (Gx + gm * den) % Q == 0, "(b)"
            # (c) reflection at M = 2: hidden row 0 and the ratio on row 1
            elif M == 2 and len(K) - 1 >= 6:
                ndih += 1; assert R[0] == 0 and ends[0] == 0 and (R[1] + gm * ends[1]) % Q == 0 and ends[1], "(c)"
        print(f"({n},{N},{a}) M={M}: remainder form on all {ncert} certificates (extra rows for rung {a}); rotation one-liner on {nper} periodic, reflection form on {ndih} dihedral  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
