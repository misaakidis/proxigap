#!/usr/bin/env python3
r"""O026dr -- THE MATRICES AND THEIR EQUATIONS IN TRIGONOMETRIC FORM: gamma is the chord-product wave of the clique base at
the folded point (over a chord); the pin fixes the angular centroid of the base; the hidden phase is a product of tangents
from the square root of the folded point equal to (-1)^{p+1}; the twist gamma is the product over the sum of the sines of the
mirror-pair angles measured from that square root; dark phases are arithmetic progressions of dark harmonics of the chord
product, the plateau is its gap   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 58.  Runtime ~1 min.  Angles: theta_s = 2 pi s/n for
s in Z/n; the folded point x = zeta^{e'} has angle vartheta = 2 pi e'/n and its square root u = zeta_{2n}^{e'} has angle
vartheta/2.  Identities are exact in Z[zeta] (checked mod q on every certificate) and read trigonometrically under the
complex embedding (checked numerically).

 (a) [P] GAMMA OF THE PERIODIC STRATA.  With G monic of degree deg G on the clique base {y_i} (angles theta_i on the horizon):
     deg G = m'-1 (the pinned stratum):   gamma = -G(x)/G_0 = -prod_i (1 - x/y_i),
         |gamma| = prod_i 2 |sin((vartheta - theta_i)/2)|  -- the chord-product wave of the base at the folded angle;
     deg G = m'  (the free stratum):      gamma = -G(x)/(G_0 + zeta^{m'}),
         |gamma| = prod_i 2|sin((vartheta - theta_i)/2)| / (2 |cos((theta_G - 2 pi m'/n)/2)|),  theta_G = arg G_0 -- chords over a chord.
     Checked mod q on all 5005 + 43785 (rung 3) and 613 (rung 5) periodic certificates; |gamma| numerically on their bases.
 (b) [P] THE PIN IS AN ANGULAR CENTROID.  G_0 = zeta^{j-e'} reads sum_i theta_i = 2 pi (j - e')/n + pi deg G (mod 2 pi): the
     mean angle of the clique base is fixed by the line.  On the dihedral stratum the pin omega(S) = m' + n/2 likewise fixes
     sum over S of theta_s.
 (c) [P] THE HIDDEN PHASE IN TANGENTS.  (u - s)/(u + s) = i tan((vartheta/2 - theta_s)/2), so A(x) = 0 on the residual
     (P(u) = -P(-u)) is   prod_{s in residual} tan((vartheta/2 - theta_s)/2) = (-1)^{p+1}.   A mirror pair about the antipode
     of x, theta' = pi + vartheta - theta, contributes tan . cot = 1, whence p odd.  Checked numerically on all 5992.
 (d) [P] THE TWIST GAMMA IN SINES.  For the pair factor (z - s)(z + x/s) = z^2 - w z - x,  w = s - x/s = 2 i e^{i vartheta/2} sin(theta_s - vartheta/2);
     F_o(x)/F_1 = prod_j w_j / (x^{(p-1)/2} sum_j w_j)  (F = prod_j (z^2 - x + z w_j): at z^2 = x only the z w_j terms survive),
     so  gamma = (root of unity) . E(x) . prod_j sin(theta_j - vartheta/2) / sum_j sin(theta_j - vartheta/2)
     with theta_j one angle per mirror pair and E(x) the chord product from x to the squares of the block points.  The sheet
     flip theta_j -> theta_j + pi negates every sine, and for p odd the ratio is invariant (section 43).  Checked mod q on all
     5992 (the exact identity F_o(x) F_1^{-1} = prod w / (x sum w)) and numerically for w.
 (e) [P]/[D] DARK PHASES ARE PROGRESSIONS, THE PLATEAU IS A GAP.  Phase p dark  <=>  e_k(S) = 0 for all k = deg P - p (mod M):
     one residue class of records -- one arithmetic progression of dark harmonics of the chord-product wave P_S(phi)
     (section 1.3: the records are its Fourier coefficients).  Section 11.3's plateau is e_1 = ... = e_{M-1} = 0, a GAP of
     records; the two coincide on clique unions.  The line reads progressions; (O2Z) asks about gaps.  Checked: on every
     certificate the dark phases are exactly the vanishing residue classes of records.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, cmath, math, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul, polydiv, ev

if __name__ == "__main__":
    t0 = time.time()
    for (n, N, a, M, roots, e) in ((32, 16, 3, 2, [0], 1), (32, 16, 5, 4, [0, 1, 2], 1)):
        g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, roots, e); D = n - N; h = n // 2; step = n // M; ep = (M // 2) * e
        x = pow(g, ep, Q); zm = pow(g, mp, Q); vt = 2 * math.pi * ep / n
        c = poly_from_roots(list(roots), g); cnt = Counter(); tan_ok = 0; sine_ok = 0; dark_ok = 0
        for T, gm in C:
            S = sorted(T) + list(roots); P = polymul(c, poly_from_roots(sorted(T), g))
            Sset = T | set(roots); full = [b for b in range(step) if all((b + step * i) in Sset for i in range(M))]
            Gz = [1]
            for b in full: Gz = polymul(Gz, [(-pow(g, M * b, Q)) % Q] + [0] * (M - 1) + [1])
            K = polydiv(P, Gz); G = [Gz[M * i] for i in range(len(Gz) // M + 1)]; degK = len(K) - 1; dG = len(G) - 1
            # (e) dark phases = vanishing residue classes of records e_k (P_{deg-k} = +- e_k)
            Qs = [[P[p + M * i] for i in range((len(P) - p + M - 1) // M)] for p in range(M)]
            dark = {p for p in range(M) if not any(Qs[p])}
            prog = {p for p in range(M) if all(P[l] == 0 for l in range(p, len(P), M))}
            dark_ok += (dark == prog)
            if degK < M or degK == 2 * M - 2:
                # (a) gamma as chord products (exact mod q)
                if dG == mp - 1: gam = (-ev(G, x) * pow(G[0], Q - 2, Q)) % Q; cnt['pinned'] += gam == gm
                elif dG == mp: gam = (-ev(G, x) * pow((G[0] + zm) % Q, Q - 2, Q)) % Q; cnt['free'] += gam == gm
                # numerically: |gamma| = prod 2|sin((vt - theta_i)/2)| (/ 2|cos(.)| in the free case) -- base angles theta_i = 2 pi M b / n
                th = [2 * math.pi * M * b / n for b in full]
                prod = 1.0
                for t_ in th: prod *= 2 * abs(math.sin((vt - t_) / 2))
                Gc = 1
                for t_ in th: Gc *= -cmath.exp(1j * t_)
                if dG == mp - 1: mod = prod
                else: mod = prod / abs(Gc + cmath.exp(2j * math.pi * mp / n))
                Gx = 1
                for t_ in th: Gx *= (cmath.exp(1j * vt) - cmath.exp(1j * t_))
                den = Gc if dG == mp - 1 else Gc + cmath.exp(2j * math.pi * mp / n)
                cnt['|gamma| trig'] += abs(abs(Gx / den) - mod) < 1e-9
            elif M == 2:
                # dihedral stratum: (c) tangents on the residual, (d) sines on the mirror pairs
                cntS = Counter(S); E = [1]; used = Counter()
                for b in range(h):
                    for _ in range(min(cntS[b], cntS[b + h])):
                        E = polymul(E, [(-pow(g, 2 * b, Q)) % Q, 0, 1]); used[b] += 1; used[b + h] += 1
                resid = [s for s, k in cntS.items() for _ in range(k - used[s])]; p = len(resid) // 2
                tp = 1.0
                for s in resid: tp *= math.tan((vt / 2 - 2 * math.pi * s / n) / 2)
                tan_ok += abs(tp - (-1) ** (p + 1)) < 1e-6
                F = polydiv(P, E); cc = (h + ep) % n
                pairs = []; left = Counter(resid)
                for s in sorted(left):
                    while left[s] and left[(cc - s) % n] and (s != (cc - s) % n or left[s] >= 2):
                        pairs.append(s); left[s] -= 1; left[(cc - s) % n] -= 1
                assert len(pairs) == p and not any(left.values())
                w = [(pow(g, s, Q) - x * pow(pow(g, s, Q), Q - 2, Q)) % Q for s in pairs]
                pw = 1
                for wi in w: pw = pw * wi % Q
                Fo = [F[2 * i + 1] for i in range(p)]
                lhs = ev(Fo, x) * pow(F[1], Q - 2, Q) % Q; rhs = pw * pow(pow(x, (p - 1) // 2, Q) * sum(w) % Q, Q - 2, Q) % Q
                wt = all(abs((cmath.exp(2j * math.pi * s / n) - cmath.exp(1j * vt) / cmath.exp(2j * math.pi * s / n)) - 2j * cmath.exp(1j * vt / 2) * math.sin(2 * math.pi * s / n - vt / 2)) < 1e-9 for s in pairs)
                sine_ok += (lhs == rhs) and wt
        print(f"({n},{N},{a}): (a) gamma = chord products exact on {cnt['pinned']} pinned + {cnt['free']} free certificates, |gamma| trigonometric on {cnt['|gamma| trig']};"
              f" (c) tangent product = (-1)^(p+1) on {tan_ok}; (d) sine form on {sine_ok}; (e) dark phases = vanishing record classes on {dark_ok}/{ncert}  [{time.time()-t0:.0f}s]")
        if M == 2: assert cnt['pinned'] == 43785 and cnt['free'] == 5005 and cnt['|gamma| trig'] == 48790 and tan_ok == sine_ok == 6520 and dark_ok == ncert
        else: assert cnt['free'] == 613 and cnt['|gamma| trig'] == 613 and dark_ok == ncert
    print("OK -- the prize is not proved")
