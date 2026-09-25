#!/usr/bin/env python3
r"""O026dp -- THE FOLDED PENCIL EXPLORED: the folded line is a geometric sequence with two end spikes, it has no annihilator
of degree <= m'-2, hence every phase of every certificate at every rung is dark or of degree m' (one condition) or m'-1 (two
conditions); the rung fixes how many rows each phase is read, the reading is always critical, and the staircase of the
census across the rungs of one hole period follows   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 56.  Runtime ~2 min (seven engine runs at n = 32).

The object (section 55.3).  On the horizon the structured line is the sequence
        h(gamma)_i = x^i + gamma ( [i = 0] + zeta^{m'} [i = m'] ),      i = 0..m',   x = zeta^{e'},
and the certificate says, for every phase Q_p of P = c V_T of degree d_p, that Q_p annihilates h(gamma) on the rows read:
        sum_kappa Q_{p,kappa} h_{alpha+kappa} = 0    for alpha = 0 .. rows(p) - 1,     rows(p) = floor((a + p)/M).

 (a) [P] CRITICAL READING.  deg P = t + |R| = D - a + M - 1 gives deg Q_p <= m' + 1 - rows(p): a phase is read exactly as
     many times as its degree deficit allows (the Hankel window of phase p is the full anti-triangle alpha + kappa <= m').
 (b) [P] NO SHORT ANNIHILATORS.  If d <= m' - 2 and gamma != 0, rows 1 .. m'-d-1 see only the geometric part, forcing
     Q(x) = 0; then row 0 gives Q_0 = 0 and row m'-d gives Q_d = 0 -- contradiction.  So a phase of a certificate is
         dark (Q_p = 0),   or  d = m'   (rows = 1: the base point),   or  d = m'-1  (rows = 2: base point and end-proportionality
         Q_{m'-1} = x zeta^{-m'} Q_0).
     Consequently a live phase needs rows(p) <= 2, i.e. a + p < 3M, and for a in (M, 2M] the doubly-read phases are p >= 2M - a.
 (c) [T] Verified on every certificate: (32,16,3) 55310 (patterns '76' 50305, '7D' 5005), (32,16,4) 4284 ('66'), (32,16,5) 613
     ('333D' 588, '3D3D' 25), (32,16,6) 38 ('33DD'), (32,16,7) 1 ('3DDD'), (32,16,8) 0, (32,16,9) 79 (M = 8, m' = 1).
     End-proportionality holds on all 50305 + 8568 doubly-read live phases.
 (d) [T] THE STAIRCASE within one hole period.  M = 4: rungs 5, 6, 7, 8 give 613, 38, 1, 0 certificates and strata
     (3 cosets, deg K) = (3,2), (3,1), (3,0), none: each new rung darkens one more phase of the defect.  M = 2: rungs 3, 4
     give 55310 and 4284 ((6,1) only: six pairs and one loose point, both phases of degree 6, doubly read).  At a = 2M every
     phase is doubly read and the line carries no certificate.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul

WANT = {3: (55310, {'76': 50305, '7D': 5005}), 4: (4284, {'66': 4284}), 5: (613, {'333D': 588, '3D3D': 25}), 6: (38, {'33DD': 38}),
        7: (1, {'3DDD': 1}), 8: (0, {}), 9: (79, {'1111111D': 78, '111D111D': 1})}
MROOTS = {3: (2, [0]), 4: (2, [0]), 5: (4, [0, 1, 2]), 6: (4, [0, 1, 2]), 7: (4, [0, 1, 2]), 8: (4, [0, 1, 2]), 9: (8, list(range(7)))}

if __name__ == "__main__":
    t0 = time.time(); n, N, e = 32, 16, 1
    for a, (M, roots) in MROOTS.items():
        g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, roots, e); D = n - N; ep = (M // 2) * e; x = pow(g, ep, Q); zm = pow(g, mp, Q)
        rows = lambda p: (a + p) // M
        assert all(rows(p) <= 2 for p in range(M))            # a in (M, 2M]
        c = poly_from_roots(list(roots), g); pat = Counter(); ep_n = ep_ok = 0
        for T, gm in C:
            P = polymul(c, poly_from_roots(sorted(T), g)); lab = ''
            for p in range(M):
                Qp = [P[p + M * i] for i in range((len(P) - p + M - 1) // M)]
                while Qp and Qp[-1] == 0: Qp = Qp[:-1]
                if not Qp: lab += 'D'; continue
                d = len(Qp) - 1; lab += str(d)
                assert d == mp + 1 - rows(p), (a, p, d)                     # (a),(b): live phases have degree m'+1-rows
                if rows(p) == 2:
                    ep_n += 1; ep_ok += (Qp[mp - 1] if len(Qp) > mp - 1 else 0) == (x * pow(zm, Q - 2, Q) * Qp[0]) % Q
            pat[lab] += 1
        assert ncert == WANT[a][0] and dict(pat) == WANT[a][1] and ep_ok == ep_n, (a, ncert, dict(pat), ep_ok, ep_n)
        print(f"(32,16,{a}) M={M} m'={mp}: rows read {[rows(p) for p in range(M)]}; {ncert} certificates, phase-degree patterns {dict(pat)}; end-proportionality {ep_ok}/{ep_n}  [{time.time()-t0:.0f}s]")
    print("(d) staircase M=4: 613 -> 38 -> 1 -> 0 at rungs 5..8; M=2: 55310 -> 4284 at rungs 3, 4")
    print("OK -- the prize is not proved")
