#!/usr/bin/env python3
r"""O026do -- THE EQUATIONS ON THE MATRIX AND ITS DIAGONAL: the certificate is a kernel vector of the line's Hankel matrix;
on a carrier line that Hankel matrix is the FOLDED Hankel matrix (the horizon's) placed on the diagonal cells of a
checkerboard, one copy per phase; the folded Hankel of the evaluation word is rank one, of the two-term word a corner plus
an anti-diagonal; the rungs fill its rows phase by phase; and the set's own Hankel matrix has the locator in its kernel
(Newton) with the folded power sums on its diagonal   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 55.  Runtime ~1 min.

Notation.  Syndrome sequences sigma^u, sigma^w of length D = n - N; locator coefficient vector v = (v_0..v_t) of V_T;
Hankel matrices H_u[j,k] = sigma^u_{j+k}, H_w likewise (a x (t+1), j + k <= D - 1 always).  Folded sequences s^u_i = zeta^{e' i},
s^w = e_0 + zeta^{m'} e_{m'} on the horizon (length Dp = D/M, m' = Dp - 1); folded Hankel H_s[al,k] = s_{al+k} on its window
al + k < Dp.  P = c . V_T, phases Q_p.

 (a) [P] KERNEL FORM (Def. 4.3).  gamma is bad iff some locator vector v_T lies in ker(H_u + gamma H_w):
         (H_u + gamma H_w) v_T = 0.
 (b) [P] CHECKERBOARD = ONE FOLDED HANKEL PER PHASE.  On the carrier line sigma_{M i + l} = c_{M-1-l} s_i, and
         (H_sigma v_T)_j = (H_s Q_p)_alpha      with  j = M alpha + (M - 1 - p):
     row j of the line's Hankel matrix acting on the locator equals row alpha of the FOLDED Hankel matrix acting on phase p
     of the hole-completed locator.  At M = 2 (even/odd coordinates) H_sigma = [[H_s, -zeta^r H_s], [-zeta^r H_s, H_s^+]]
     with H_s^+ the shift by one, i.e. section 1.5's checkerboard with the folded Hankel on the diagonal cells; in phase
     coordinates it is block-diagonal.  Verified on 300 certificates of each of (32,16,3), (32,16,4), (32,16,5).
 (c) [P] THE TWO FOLDED HANKELS.  H_{s^u} = xi xi^T on its window (xi_i = zeta^{e' i}): rank one, so H_{s^u} Q = xi . Q(x)
     -- the evaluation at the folded point.  H_{s^w} = e_0 e_0^T + zeta^{m'} J (corner plus the anti-diagonal alpha + k = m'):
     (H_{s^w} Q)_0 = Q_0 + zeta^{m'} Q_{m'} (the ends), (H_{s^w} Q)_alpha = zeta^{m'} Q_{m'-alpha} for alpha >= 1.
     So the base point pt(Q) of section 50.1 is row 0 of the folded Hankel pencil xi xi^T + gamma (e_0 e_0^T + zeta^{m'} J).
 (d) [P] THE RUNG LADDER FILLS THE ROWS.  Rung a imposes the rows (p, alpha) with M alpha + M - 1 - p < a: rung M + 1 is
     row 0 of every phase plus row 1 of the top phase; rungs M + 2 .. 2M add row 1 phase by phase; etc.  Checked at a = 4,
     M = 2: row 3 is (phase 0, alpha = 1): zeta^{e'} Q_0(x) + gamma zeta^{m'} Q_{0,m'-1} = 0 on every certificate.
 (e) [P] THE SET'S OWN MATRIX.  H_T[i,j] = p_{i+j}(T) (power sums) satisfies H_T v_T = 0 (Newton's identities) and its
     diagonal is p_{2i}(T) = the power sums of the FOLDED set (section 11.2: "the diagonal is the fold").  A certificate is a
     common kernel vector of H_T and H_u + gamma H_w: the syndrome sequence of u + gamma w obeys the recurrence of T, i.e.
     it is the syndrome sequence of an error supported on T.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q
from o026dj_octave_induction import polymul

def hankel(seq, rows, cols): return [[seq[j + k] if j + k < len(seq) else None for k in range(cols)] for j in range(rows)]
def matvec(H, v): return [sum(H[j][k] * v[k] for k in range(len(v)) if H[j][k] is not None) % Q for j in range(len(H))]

if __name__ == "__main__":
    t0 = time.time()
    for (n, N, a, M, roots, e) in ((32, 16, 3, 2, [0], 1), (32, 16, 4, 2, [0], 1), (32, 16, 5, 4, [0, 1, 2], 1)):
        g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, roots, e); D = n - N; t = N - a; Dp = D // M; ep = (M // 2) * e
        x = pow(g, ep, Q); zm = pow(g, mp, Q)
        s_u = [pow(g, ep * i, Q) for i in range(Dp)]; s_w = [0] * Dp; s_w[0] = 1; s_w[mp] = zm
        Hu, Hw = hankel(su, a, t + 1), hankel(sw, a, t + 1); Hs_u, Hs_w = hankel(s_u, Dp, Dp), hankel(s_w, Dp, Dp)
        assert all(su[M * i + l] == poly_from_roots(list(roots), g)[M - 1 - l] * s_u[i] % Q for i in range(Dp) for l in range(M) if M - 1 - l < len(roots) + 1)
        xi = [pow(x, i, Q) for i in range(Dp)]
        assert all(Hs_u[al][k] == xi[al] * xi[k] % Q for al in range(Dp) for k in range(Dp) if al + k < Dp), "(c) rank one"
        assert all(Hs_w[al][k] == ((1 if al + k == 0 else 0) + (zm if al + k == mp else 0)) % Q for al in range(Dp) for k in range(Dp) if al + k < Dp), "(c) corner + anti-diagonal"
        c = poly_from_roots(list(roots), g)
        for T, gm in random.Random(1).sample(C, min(300, len(C))):
            v = poly_from_roots(sorted(T), g); P = polymul(c, v)
            Qs = [[P[p + M * i] for i in range((len(P) - p + M - 1) // M)] for p in range(M)]
            Uv, Wv = matvec(Hu, v), matvec(Hw, v)
            assert all((Uv[j] + gm * Wv[j]) % Q == 0 for j in range(a)), "(a) kernel form"
            for j in range(a):
                p, al = (M - 1 - (j % M)) % M, j // M; Qp = Qs[p] + [0] * (Dp - len(Qs[p]))
                assert matvec(Hs_u, Qp)[al] == Uv[j] and matvec(Hs_w, Qp)[al] == Wv[j], "(b) block form"
                if a == 4 and j == 3:   # (d) rung 4 adds row 1 of phase 0
                    assert (x * sum(Qp[k] * pow(x, k, Q) for k in range(Dp)) + gm * zm * Qp[mp - 1]) % Q == 0, "(d) ladder row"
            pw = [sum(pow(g, k * i, Q) for i in T) % Q for k in range(2 * t + 1)]; HT = hankel(pw, t + 1, t + 1)
            assert all(z == 0 for z in matvec(HT, v)) and all(HT[i][i] == sum(pow(g, 2 * i * s, Q) for s in T) % Q for i in range(t + 1)), "(e) Newton / diagonal"
        print(f"({n},{N},{a}) M={M}: kernel form, checkerboard = one folded Hankel per phase, rank-one / corner+anti-diagonal folded Hankels, ladder row, Newton with folded diagonal -- all verified  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
