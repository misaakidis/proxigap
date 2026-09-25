#!/usr/bin/env python3
r"""O026dm -- THE GEOMETRIC INDUCTION FROM THE HORIZON, made exact on the structured line: the base (rung 2) is one horizon
fibre; each octave adds one isotypic component of the deck group of the fold; the dihedral stratum is the reflection of the
horizon through the evaluation point lifted with the sheet flip (the odd lift gives every non-periodic certificate, the even
lift none)   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 53.  Runtime ~1 min.

 (a) [T] THE BASE, rung 2 (M = 1, no hole), line s^u_i = zeta^{e' i}, s^w = e_0 + zeta^{m'} e_{m'} (m' = D - 1), P = V_T of
     degree t = D - 2.  The two rows are P(x) + gamma P_0 = 0 and x P(x) + gamma zeta^{m'} = 0, so a certificate is
         P_0 = zeta^{m'-e'}   (one HORIZON FIBRE: prod T pinned)   with gamma = -P(x)/P_0,     or
         P(x) = 0            (x in T, the degenerate gamma = 0).
     (16,8,2), e' = 1, 3, 5: certificates 3314, 3314, 3313 = |fibre u {T through x}| = 497 + 3003 - 186 (187), gammas as stated.
 (b) [P] THE OCTAVE STEP.  The phases are the isotypic components of P under the deck group mu_M of z -> z^M:
         z^p Q_p(z^M) = (1/M) sum_{w^M = 1} w^{-p} P(w z).
     Each octave doubles the deck group and adds one component; the certificate condition (section 50.1) is one rung-2
     condition per component at the SAME half-point x of the horizon with a shared gamma.  Checked on all 55310 + 613 certs.
 (c) [T] THE DIHEDRAL STRATUM IS A HORIZON REFLECTION.  The reflection of the horizon polygon mu_{n/2} through the folded
     point x (w -> x^2/w, fixing +-x, mapping the horizon polygon to itself) has two lifts to mu_n: s -> x/s (even) and
     s -> -x/s (odd, composed with the sheet flip).  Residuals made of pairs of the odd lift give ALL 5992 non-periodic
     certificates of (32,16,3); the even lift gives a family of 3304 sets of which 0 are certificates (section 52.2: the
     parity factor is 1 + (-1)^p for the odd lift and 2 for the even one).
 (d) [D] Hence every stratum of the line is (a symmetry class) x (one horizon fibre): periodic + defect = deck-group
     invariance up to a defect, pin on the clique base's horizon (50.4); dihedral = the odd lift of a horizon reflection, pin
     on the horizon of S (52.2).  The block (full fibres of the fold) is transparent.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, itertools, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import ev
from o026dl_mirror_identity import family

if __name__ == "__main__":
    t0 = time.time()
    # (a) the base
    n, N, a = 16, 8, 2; D = n - N; t = N - a; mp = D - 1; g = ns.order_n_elt(n, Q)
    want = {1: (3314, 186), 3: (3314, 186), 5: (3313, 187)}
    for ep, (wc, wb) in want.items():
        su = [pow(g, ep * i, Q) for i in range(D)]; sw = [0] * D; sw[0] = 1; sw[mp] = pow(g, mp, Q)
        res, certs = ns.run(n, N, a, Q, [(su, sw)], dump=True, g=g)
        C = {frozenset(i for i in range(n) if m >> i & 1): gm for m, gm in certs[0]}
        x = pow(g, ep, Q); pin = pow(g, mp - ep, Q)
        fibre = {frozenset(T) for T in itertools.combinations(range(n), t) if poly_from_roots(list(T), g)[0] == pin}
        through = {frozenset(T) for T in itertools.combinations(range(n), t) if ep in T}
        assert set(C) == fibre | through and len(C) == wc and len(fibre) == 497 and len(through) == 3003 and len(fibre & through) == wb
        assert all((gm == 0) if (ep in T and T not in fibre) else gm == (-ev(poly_from_roots(sorted(T), g), x) * pow(pin, Q - 2, Q)) % Q for T, gm in C.items())
    print(f"(a) rung 2 (16,8,2): certificates = horizon fibre (497) u sets through x (3003), gamma = -P(x)/P_0 or 0  [{time.time()-t0:.0f}s]")
    # (b) phases = isotypic components of the deck group
    for (n, N, a, M, roots, e) in ((32, 16, 3, 2, [0], 1), (32, 16, 5, 4, [0, 1, 2], 1)):
        g, mp, red, (nbad, ncert), C = build(n, N, a, M, roots, e)
        om = [pow(g, (n // M) * k, Q) for k in range(M)]; invM = pow(M, Q - 2, Q); checked = 0
        for T, gm in C:
            c = poly_from_roots(list(roots), g); v = poly_from_roots(sorted(T), g); P = [0] * (len(c) + len(v) - 1)
            for i, ci in enumerate(c):
                for k, vk in enumerate(v): P[i + k] = (P[i + k] + ci * vk) % Q
            for p in range(M):
                comp = [(invM * sum(pow(w, (k - p) % M, Q) for w in om) * P[k]) % Q for k in range(len(P))]   # (1/M) sum_w w^{-p} P(wz): coefficient k gets w^{k-p}
                assert all(comp[k] == (P[k] if k % M == p else 0) for k in range(len(P))), "(b) isotypic component"
            checked += 1
        print(f"(b) ({n},{N},{a}) M={M}: z^p Q_p(z^M) = (1/M) sum_w w^(-p) P(wz) on all {checked} certificates  [{time.time()-t0:.0f}s]")
    # (c) the two lifts of the horizon reflection
    n, N, a, M, r, e = 32, 16, 3, 2, 0, 1; h = 16
    g, mp, red, (nbad, ncert), C = build(n, N, a, M, [r], e); pin = (mp + h) % n
    allS = {frozenset(T | {r}) for T, gm in C if r not in T}
    odd = family(n, N, a, r, (e + h) % n, pin); even = family(n, N, a, r, e % n, pin)
    assert len(odd) == 5992 and odd <= allS and len(even) == 3304 and not (even & allS), (len(odd), len(odd & allS), len(even), len(even & allS))
    print(f"(c) reflection of the horizon through x: odd lift -x/s gives {len(odd)} sets, all certificates; even lift x/s gives {len(even)} sets, none a certificate  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
