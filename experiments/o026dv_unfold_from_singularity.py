#!/usr/bin/env python3
r"""O026dv -- THE UNFOLD, WITH INDUCTION FROM THE SINGULARITY: at the top rung (M = n/4, the horizon is the square mu_4) the
census is solved exactly -- a certificate is ONE full coset plus M-2 free points, the bad gammas are one per horizon point
meeting the holes, gamma_omega = -(x - omega)/(zeta^j - omega); each unfold doubles the horizon and the free stratum's base
grows from one point to almost half the horizon, its gamma-census being C_1 = C(n'-1, m'-1) at every level; a line unfolds
only if its carrier is self-similar   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 62.  Runtime ~1 min.

 (a) [P] THE SINGULARITY END.  At M = n/4, m' = D/M - 1 = 1: every phase is linear or constant.  The top phase (degree 0,
     read twice) is a constant c_0: if live its two rows give gamma = -1 and x = zeta^j, i.e. u = w (degenerate); so on a
     genuine line the top phase is DARK, P_{M-1} = 0, and each live phase Q_q = a_q + b_q y must have the same base point:
     a_q/b_q = rho := -(gamma zeta^j + x)/(1 + gamma) for all q.  Hence P = (z^M + rho) B(z), deg B = M - 2: the
     hole-completed set is ONE full mu_M-coset (z^M = -rho, so -rho is a horizon point omega) plus M - 2 free points, and
         gamma_omega = -(x - omega)/(zeta^j - omega),   one bad gamma per horizon point omega whose coset meets the holes.
 (b) [T] (32,16,9), M = 8, holes {0..6}: #Bad 4 = |mu_4|, 79 certificates all one-coset with gamma_omega (58 with the holes
     outside T, exactly the closed-form count); holes {0,5,9,12,20,21,26}: #Bad 3 (one coset misses the holes), 703 certs;
     (16,8,5), M = 4: #Bad 3, 3 certificates, as predicted.
 (c) [P]/[T] THE UNFOLD STEP.  Level M -> M/2: the horizon doubles, m' -> 2m' + 1, phases re-interleave in pairs
     Q'_q(y') = Q_q(y'^2) + y' Q_{q+M/2}(y'^2), the folded point is replaced by its square root, and the free stratum's base G
     grows from |G| = 1 (the singularity) to |G| = m' = n'/2 - 1 (almost half the horizon).  Its BASE census with one hole is
         C_1 = C(n' - 1, m' - 1)   at every level (5005 seven-pair sets at (32,16,3); 21 at (16,8,3)); its gamma-census is
     C_1 divided by the collapse of gamma(G) = -G(x)/(G_0 + zeta^{m'}): 5005 -> 2030 (x2.47) at n' = 16, 21 -> 16 (x1.31) at
     n' = 8 -- the corpus's layer-one counts -- while at (32,16,5) the 46 realisable bases (those meeting the three holes)
     give 46 distinct gammas, no collapse.  So the leading exponent doubles per unfold (section 45's crossing) from an
     explicit base case of 4 gammas at the singularity, up to the layer-one collapse.
 (d) [P]/[T] THE UNFOLD OF A LINE.  A level-M carrier line is the unfold of a level-M/2 carrier line iff its carrier is
     self-similar, c(x) = c_low(x)(1 + lambda x^{M/2}); the padded one-root carrier unfolds (lambda = 0, with the level-M/2
     folded sequence (0, s_0, 0, s_1, ...)), a full carrier {0,1,2} does not.  So the tower of structured lines is not a tower of
     unfolds: each level's line is its own object, and only the strata (not the lines) are related across octaves.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, math, time
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul

if __name__ == "__main__":
    t0 = time.time()
    # (a),(b)
    want = {(32, tuple(range(7)), 1): (4, 79, 58), (32, (0, 5, 9, 12, 20, 21, 26), 1): (3, 703, 381), (16, (10, 11, 12), 1): (3, 3, 3), (16, (0, 1, 2), 3): (3, 3, 3)}
    for (n, roots, e), (wb, wc, wo) in want.items():
        N = n // 2; M = n // 4; a = M + 1; D = n - N; step = n // M
        g, mp, red, (nbad, ncert), C = build(n, N, a, M, list(roots), e); assert mp == 1
        x = pow(g, (M // 2) * e, Q); zj = pow(g, mp, Q); cos = [frozenset(b + step * i for i in range(M)) for b in range(step)]
        pred_g = {b: (-(x - pow(g, M * b, Q)) * pow((zj - pow(g, M * b, Q)) % Q, Q - 2, Q)) % Q for b in range(step)}
        R = set(roots)
        assert all(sum(1 for b in range(step) if cos[b] <= (T | R)) == 1 and gm == pred_g[[b for b in range(step) if cos[b] <= (T | R)][0]] for T, gm in C)
        pred = sum(math.comb(n - M - len(R - cos[b]), M - 2 - len(R - cos[b])) for b in range(step) if len(R - cos[b]) <= M - 2)
        assert (nbad, ncert, pred) == (wb, wc, wo) and pred == sum(1 for T, gm in C if not (R & T)) and nbad == sum(1 for b in range(step) if len(R - cos[b]) <= M - 2)
        print(f"(a,b) top rung ({n},{N},{a}) M={M} holes {list(roots)} e={e}: #Bad {nbad} = cosets meeting the holes; {ncert} certificates, all one coset + {M-2} free with gamma_omega  [{time.time()-t0:.0f}s]")
    # (c) the free stratum: its base census, and its gamma-census (collapse at rung 3, none at rung 5)
    for (n, N, a, M, roots, e, want_sets, want_g) in ((32, 16, 3, 2, [0], 1, 5005, 2030), (32, 16, 5, 4, [0, 1, 2], 1, 613, 46), (16, 8, 3, 2, [0], 1, 21, 16)):
        g, mp, red, (nbad, ncert), C = build(n, N, a, M, roots, e); step = n // M; free = set(); sets = 0
        for T, gm in C:
            S = T | set(roots); full = sum(1 for b in range(step) if all((b + step * i) in S for i in range(M)))
            if len(S) + len(set(roots) & T) - M * full == M - 2: free.add(gm); sets += 1
        assert (sets, len(free)) == (want_sets, want_g), (a, sets, len(free))
        npr = n // M; mp_ = (n - N) // M - 1
        base_count = math.comb(npr - 1, mp_ - 1) if len(roots) == 1 else math.comb(npr, mp_) - math.comb(npr - len(roots), mp_)   # bases meeting the holes
        print(f"(c) ({n},{N},{a}): free stratum {sets} certificates on {len(free)} gammas; bases meeting the holes {base_count} (= C_1 = {math.comb(npr-1, mp_-1)} for one hole); collapse {sets/len(free):.2f}  [{time.time()-t0:.0f}s]")
    # (d) unfold of a line
    n, N = 32, 16; g = ns.order_n_elt(n, Q)
    for e in (1, 3):
        g4, mp4, (su4, sw4), _, _ = build(n, N, 5, 4, [0], e)
        s4 = [pow(g, 2 * e * i, Q) for i in range(4)]; sp = [0, s4[0], 0, s4[1], 0, s4[2], 0, s4[3]]; cp = [(-1) % Q, 1]
        assert [cp[1 - l] * sp[i] % Q for i in range(8) for l in range(2)] == list(su4)
        c = poly_from_roots([0, 1, 2], g); assert c[2] * c[1] % Q != c[3] * c[0] % Q
    print("(d) the padded one-root M=4 line is the unfold of an M=2 line (folded sequence (0,s_0,0,s_1,...)); the full carrier {0,1,2} is not self-similar and does not unfold")
    print("OK -- the prize is not proved")
