#!/usr/bin/env python3
r"""O026dj -- THE INDUCTION ACROSS OCTAVES ON THE STRUCTURED LINE: THE POLYPHASE CRITERION, THE PERIODIC-PLUS-DEFECT
FACTORISATION (gamma depends on the periodic part alone, the defect is census-free), THE RUNG-5 CENSUS IN CLOSED FORM,
AND THE PIN REAPPEARING ON THE CLIQUE BASE AT RUNG 3   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 50.  ns1011's engine; runtime ~60 s.

Setting as in o026di: rung a = M+1, P = c V_T the hole-completed locator, phases Q_p(y) = sum_i P_{p+Mi} y^i (p < M),
folded point x = zeta^{e'} (e' = (M/2) e), twist zeta^{m'} (m' = D/M - 1).  Write pt(Q) := [Q(x) : Q_0 + zeta^{m'} Q_{m'}]
in P^1 (the "base point" of a phase).

 (A) [P] POLYPHASE CRITERION.  (T, gamma) is a certificate iff every phase has pt(Q_p) = [-gamma : 1] or both coordinates
     zero (hidden), and the top phase p = M-1 additionally satisfies zeta^{e'} Q_{M-1}(x) = -gamma zeta^{m'} Q_{M-1, m'-1};
     when the top phase is live this is end-proportionality Q_{M-1,m'-1} = zeta^{e'-m'} Q_{M-1,0}.  The M phases mod M
     refine the M/2 phases mod M/2, so descending one octave splits the rows of P into the rows of its odd quadrature
     (all M/2+1) and the first M/2 rows of its even quadrature; the base condition and m' are invariant.  Verified on
     every certificate of three lines.
 (B) [P] PERIODIC PLUS DEFECT.  If P = G(z^M) K(z) with deg K < M (G = locator of the clique base, K = defect, with
     multiplicity), then Q_p = K_p G, so every live phase has pt = pt(G): the certificate condition is on G ALONE,
         gamma = -G(x) / (G_0 + zeta^{m'} G_{m'}),
     independent of K -- the defect is census-free and the certificate -> gamma collapse multiplicity is #K per G.  The
     only possible extra condition is the top row, active iff K_{M-1} != 0:  zeta^{e'}(G_0 + zeta^{m'}G_{m'}) = zeta^{m'} G_{m'-1}.
     In general Q_p = G . (p-th phase of K) for any K.  Verified on every certificate; gamma = gamma(G) on all 5005 + 613
     certificates with deg K < M.
 (C) [T] RUNG 5 IN CLOSED FORM.  (32,16,5), carrier {0,1,2}: every set S = (three full mu_4-cosets) u (<= 2 loose points)
     containing the three holes is a certificate (deg K <= 2 < M-1, no condition), and nothing else is:
         505 (|S| = 14) + 3 x 35 (|S| = 13, one hole inside T) + 3 x 1 (|S| = 12) = 613,
     the counts being 190 + 285 + 30 = 505 and 20 + 15 = 35 by the hole/coset case analysis in the code.
 (D) [T] RUNG 3: THE PIN ON THE CLIQUE BASE.  Six antipodal pairs plus a defect of degree 2 (two loose points, or one loose
     point and a hole inside T): a certificate iff the product of the six clique base points is pinned,
         G_0 = zeta^{m'-e'}      (from end-proportionality of the top phase, K_1 != 0),
     and then gamma = -G(x)/G_0 is independent of the defect: 39690 + 4095 certificates at (32,16,3), all pinned;
     90 + 15 at (16,8,3) (in every case the two loose points are not antipodal, so the top phase is live).  Seven pairs (K const, top phase dark): no condition, 5005 = C(15,6) certificates.
     The remaining certificates (the twist stratum and its layer-one companions, 5662 + 858 = 6520) have |rest| >= 6: they are
     NOT periodic plus a small defect -- they are the dihedral (mirror) stratum of section 48.3, Step B's layer two.

Nothing here bounds the prize census.  The prize is not proved.
"""
import sys, os
from math import comb
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026di_dark_phases import build, poly_from_roots, Q

def polymul(A, B):
    C = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a:
            for j, b in enumerate(B): C[i + j] = (C[i + j] + a * b) % Q
    return C

def polydiv(P, G):
    """exact division P / G over F_Q (G monic); asserts zero remainder"""
    P = list(P); out = [0] * (len(P) - len(G) + 1); inv = pow(G[-1], Q - 2, Q)
    for i in range(len(out) - 1, -1, -1):
        q = P[i + len(G) - 1] * inv % Q; out[i] = q
        for j, gj in enumerate(G): P[i + j] = (P[i + j] - q * gj) % Q
    assert not any(P), "non-exact division"
    return out

def ev(Qp, x): return sum(c * pow(x, i, Q) for i, c in enumerate(Qp)) % Q

def hole_completed(T, roots, g):
    c = poly_from_roots(list(roots), g); v = poly_from_roots(sorted(T), g)
    return polymul(c, v)

def analyse(n, N, a, M, roots, e):
    g, mp, (su, sw), (nbad, ncert), C = build(n, N, a, M, roots, e)
    D = n - N; ep = (M // 2) * e; x = pow(g, ep, Q); zm = pow(g, mp, Q); step = n // M
    inv = defaultdict(int); pin_ok = Counter(); gam_ok = Counter(); toprow_ok = Counter()
    for T, gm in C:
        P = hole_completed(T, roots, g)
        Qs = [[P[p + M * i] for i in range((len(P) - p + M - 1) // M)] for p in range(M)]
        # (A) the criterion, phase by phase
        for p, Qp in enumerate(Qs):
            e0 = Qp[0]; em = Qp[mp] if len(Qp) > mp else 0
            assert ev(Qp, x) == (-gm * (e0 + zm * em)) % Q, ("(A) phase", p)
        top = Qs[M - 1]; qt = top[mp - 1] if len(top) > mp - 1 else 0
        assert (x * ev(top, x)) % Q == (-gm * zm * qt) % Q, "(A) top row"
        if any(top): assert qt == (pow(g, ep - mp, Q) * top[0]) % Q, "(A) end-proportionality"
        # periodic part and defect (with multiplicity: P = G(z^M) K(z))
        S = T | set(roots)
        full = [b for b in range(step) if all((b + step * i) in S for i in range(M))]
        Gz = [1]
        for b in full: Gz = polymul(Gz, [(-pow(g, M * b, Q)) % Q] + [0] * (M - 1) + [1])   # (z^M - zeta^{Mb})
        K = polydiv(P, Gz)
        G = [Gz[M * i] for i in range(len(Gz) // M + 1)]   # G(y)
        degK = len(K) - 1; nholes_in_T = len(set(roots) & T)
        key = (len(full), degK, nholes_in_T)
        inv[key] += 1
        Kph = [[K[p + M * i] for i in range((len(K) - p + M - 1) // M)] for p in range(M)]
        for p in range(M):   # (B) Q_p = G . (p-th phase of K), exactly
            prod = polymul(G, Kph[p]) if any(Kph[p]) else [0]
            L = max(len(prod), len(Qs[p]))
            assert prod + [0] * (L - len(prod)) == Qs[p] + [0] * (L - len(Qs[p])), "(B) phases of a product"
        den = (G[0] + zm * (G[mp] if len(G) > mp else 0)) % Q
        if degK < M:
            assert den, "(B) denominator zero"
            gam_ok[(-ev(G, x) * pow(den, Q - 2, Q)) % Q == gm] += 1
            if len(K) > M - 1 and K[M - 1]:
                toprow_ok[(x * den) % Q == (zm * (G[mp - 1] if len(G) > mp - 1 else 0)) % Q] += 1
        elif degK == M and M == 2:
            if K[1]:   # (D) k_1 != 0: the clique-base pin and gamma = -G(x)/G_0
                pin_ok[(G[0] == pow(g, mp - ep, Q), (-ev(G, x) * pow(G[0], Q - 2, Q)) % Q == gm)] += 1
            else:
                pin_ok['antipodal loose pair'] += 1
    return dict(nbad=nbad, ncert=ncert, inv=dict(inv), gam_ok=dict(gam_ok), toprow_ok=dict(toprow_ok), pin_ok=dict(pin_ok))

if __name__ == "__main__":
    # rung 3
    R16 = analyse(16, 8, 3, 2, [0], 1)
    assert (R16['nbad'], R16['ncert']) == (26, 138) and R16['gam_ok'] == {True: 21}, R16
    assert R16['inv'] == {(0, 6, 0): 12, (2, 2, 0): 90, (2, 2, 1): 15, (3, 0, 0): 21}, R16['inv']
    assert R16['pin_ok'] == {(True, True): 105}, R16['pin_ok']
    R32 = analyse(32, 16, 3, 2, [0], 1)
    assert (R32['nbad'], R32['ncert']) == (6271, 55310) and R32['gam_ok'] == {True: 5005}, R32
    assert R32['inv'] == {(7, 0, 0): 5005, (6, 2, 0): 39690, (6, 2, 1): 4095, (4, 6, 0): 3192, (4, 6, 1): 528, (2, 10, 0): 2352, (0, 14, 0): 448}, R32['inv']
    assert R32['pin_ok'] == {(True, True): 39690 + 4095}, R32['pin_ok']
    print("(A) polyphase criterion verified on 138 + 55310 certificates at rung 3; (B) Q_p = G . K_p exactly on all of them")
    print("(D) rung 3, (32,16,3): 7 pairs: 5005 certificates, gamma = gamma(G), no condition; 6 pairs + degree-2 defect: 39690 + 4095,"
          " EVERY one has the clique-base pin G_0 = zeta^(m'-e') and gamma = -G(x)/G_0 independent of the defect;"
          f" non-periodic (0-4 pairs, rest 6-14): {3192 + 528 + 2352 + 448} = the dihedral stratum (5662 twist + 858 layer-one)")
    # rung 5
    R5 = analyse(32, 16, 5, 4, [0, 1, 2], 1)
    assert (R5['nbad'], R5['ncert']) == (46, 613) and R5['gam_ok'] == {True: 613} and R5['toprow_ok'] == {}, R5
    assert R5['inv'] == {(3, 2, 0): 505, (3, 2, 1): 105, (3, 2, 2): 3}, R5['inv']
    # (C) closed form: S = three full mu_4-cosets u loose points, S contains {0,1,2}
    n, M = 32, 4; step = n // M; others = step - 3                    # 5 cosets not through a hole
    S14 = comb(20, 2) + 3 * others * 19 + 3 * comb(others, 2)          # all 3 holes in cosets / 2 / 1
    S13 = 20 + 3 * others                                              # 3 holes in cosets + 1 loose / 2 in cosets + the third loose
    S12 = 1
    assert (S14, 3 * S13, 3 * S12) == (505, 105, 3) and S14 + 3 * S13 + 3 * S12 == 613
    print(f"(C) rung 5, (32,16,5) carrier {{0,1,2}}: census = {S14} + 3x{S13} + 3x{S12} = 613 = every (3 cosets + <= 2 loose) set containing the holes;"
          f" gamma = gamma(G) on all, top row never active (deg K <= 2)")
    print("OK -- the prize is not proved")
