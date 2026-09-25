#!/usr/bin/env python3
r"""O026eh -- THE LEVEL-M LINE READ AT LEVEL M/2 IS A TWO-ANTIPODAL-ATOM SUPERPOSITION, AND THE SUB-PERIOD STRATA ARE THE RANK
DROP OF THE LOWER BASE: the reshape law between the phase matrices of one line at two levels, the fibre-sum / twisted-difference
form of the evaluation functional, the non-standard ends spike of the lower reading, and on every sub-period certificate of the
j = 6 level-4 line the collinearity of the two or three base vectors (rank 2 or 3 of the phase matrix) carried by the horizon set
B alone   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 74; core note THE_PHASE_MATRIX section 15 (E4, retraction).
Runtime ~2 min.  Line: level 4, (32,16,5), holes {0,1,2}, x = zeta^2, j = 6 (the line with sub-period strata); q = 1179649.

 (a) [P] RESHAPE.  P = sum_q z^q Q_q(z^M) = sum_{q<M/2} z^q R_q(z^{M/2}) with R_q(w) = Q_q(w^2) + w Q_{q+M/2}(w^2).  Hence
         Q_q(x) = (R_q(u) + R_q(-u))/2,   Q_{q+M/2}(x) = (R_q(u) - R_q(-u))/(2u),   u^2 = x:
     the level-M evaluation functional on the phase pair (q, q+M/2) is the fibre sum and the twisted fibre difference (section
     67.2) of the level-M/2 evaluation at the two antipodal half-point atoms +-u.  In word terms: the horizon word U(y) = sum x^i y^i
     of the level-M line, read at level M/2, is U(w^2), with syndromes s'_{2i} = x^i, s'_{2i+1} = 0 = ((u)^k + (-u)^k)/2: two atoms at
     +-u with equal weights.  The level-M ends functionals on the pair (q, q+M/2) read R_{q,0} + zeta^j R_{q,2m'} and
     R_{q,1} + zeta^j R_{q,2m'+1} (lane 05): TWO spike pairs per level-M/2 phase, (0, 2m') and (1, 2m'+1) -- the lower reading is a
     two-atom line with a NON-standard ends word, two conditions per phase, so section 68's centroid formula (one end-to-end
     spike pair) does not apply verbatim.  Checked on 2000 random locators.
 (b) [P]/[T] THE SUB-PERIOD SHAPE.  P = G(z^2) K(z) with G the locator of the antipodal-pair base B (in w = z^2), G = G^e(y^2) + y G^o(y^2):
     deg K < 2 gives level-4 phases (k_0 G^e, k_1 G^e, k_0 G^o, k_1 G^o), dim V_S = 2, and the certificate condition is
     v_e || v_o with v_e = (G^e(x), l'(G^e)), v_o = (G^o(x), l'(G^o)), l'(Q) = Q_0 + zeta^j Q_3;   2 <= deg K < 4 gives
     (k_0 G^e + k_2 y G^o, k_1 G^e + k_3 y G^o, k_2 G^e + k_0 G^o, k_3 G^e + k_1 G^o), dim V_S = 3, and the condition is
     v_e || v_o || v_yo with v_yo = (x G^o(x), zeta^j G^o_2).  The degeneracy is carried by B alone.  On the j = 6 line: rung 4, the
     48 seven-pair sets (rank 2) and 257 one-coset sets (rank 2) satisfy v_e || v_o, the 1992 six-pair sets (rank 3) satisfy
     v_e || v_o || v_yo; rung 5 likewise (188 six-pair rank 3, 9 one-coset rank 2); 0 exceptions; the distinct bases B are counted.
 (c) [D] One fact, three appearances: reflection closes only at M = 2 (section 63), reflection dies under superposition of two
     atoms (section 68, 71.3), and the sub-period strata of section 69.6 -- the level-M/2 reading of a level-M line is a two-atom
     superposition, so it can carry rotation (the sub-period Rot_2) but no reflection, and its "pin" is a rank condition on the lower
     base rather than a root-of-unity equality.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, time, random
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import Q
from o026dj_octave_induction import polymul, ev
from o026ef_rung_M_census import census, base_data, n, D

M, roots, e, j = 4, [0, 1, 2], 1, 6; mp = 3; h = 16

def phases(P, Mlev, deg):
    return [[P[q + Mlev * i] if q + Mlev * i < len(P) else 0 for i in range(deg + 1)] for q in range(Mlev)]

def rank_mod(rows):
    A = [r[:] for r in rows]; rk = 0
    for c in range(len(A[0])):
        piv = next((i for i in range(rk, len(A)) if A[i][c] % Q), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]; inv = pow(A[rk][c], Q - 2, Q); A[rk] = [v * inv % Q for v in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c]: A[i] = [(vi - A[i][c] * vr) % Q for vi, vr in zip(A[i], A[rk])]
        rk += 1
    return rk

if __name__ == "__main__":
    t0 = time.time(); g = ns.order_n_elt(n, Q); x = pow(g, 2, Q); zj = pow(g, j, Q); pinval = pow(g, 4, Q)
    g64 = next(pow(ns.order_n_elt(64, Q), t, Q) for t in range(64) if pow(pow(ns.order_n_elt(64, Q), t, Q), 2, Q) == g)
    u = pow(g64, 2, Q); assert pow(u, 2, Q) == x                       # u = zeta_64^2 = zeta_32^1: a square root of x = zeta^2
    inv2 = pow(2, Q - 2, Q); inv2u = pow(2 * u, Q - 2, Q)
    # (a) reshape law on random locators
    rnd = random.Random(4)
    for _ in range(2000):
        S = rnd.sample(range(n), 15); P = [1]
        for s in S: P = polymul(P, [(-pow(g, s, Q)) % Q, 1])
        P = P + [0] * (D - len(P)); Qs = phases(P, 4, mp); Rs = phases(P, 2, 2 * mp + 1)
        for q in range(2):
            Ru, Rmu = ev(Rs[q], u), ev(Rs[q], (-u) % Q)
            assert ev(Qs[q], x) == (Ru + Rmu) * inv2 % Q and ev(Qs[q + 2], x) == ((Ru - Rmu) * inv2u) % Q
            assert (Qs[q][0] + zj * Qs[q][mp]) % Q == (Rs[q][0] + zj * Rs[q][2 * mp]) % Q          # eps_q: spikes at (0, 2m')
            assert (Qs[q + 2][0] + zj * Qs[q + 2][mp]) % Q == (Rs[q][1] + zj * Rs[q][2 * mp + 1]) % Q   # eps_{q+M/2}: spikes at (1, 2m'+1)
    Uw2 = [pow(x, i // 2, Q) if i % 2 == 0 else 0 for i in range(2 * (mp + 1))]
    assert all(Uw2[k] == (pow(u, k, Q) + pow((-u) % Q, k, Q)) * inv2 % Q for k in range(len(Uw2)))
    print(f"(a) reshape law and fibre-sum / twisted-difference form verified on 2000 locators; horizon word U(w^2) = two atoms at +-u; ends spike at 2m' = {2*mp}  [{time.time()-t0:.0f}s]")
    # (b) sub-period certificates: rank and the base vectors
    def lprime(Qp): return (Qp[0] + zj * (Qp[mp] if len(Qp) > mp else 0)) % Q
    def par(v, w): return (v[0] * w[1] - v[1] * w[0]) % Q == 0
    want = {4: {("six-pair", 3): 1992, ("seven-pair", 2): 48, ("one-coset", 2): 257}, 5: {("six-pair", 3): 188, ("one-coset", 2): 9}}
    for a in (4, 5):
        (nb, nc), C = census(M, roots, e, j, a); found = Counter(); bases = set(); fails = 0
        for T, gm in C:
            S = list(T) + roots; full, pairs, gfree, gpin, G0 = base_data(S, M, g, x, zj, mp)
            if len(full) == mp or (len(full) == mp - 1 and G0 == pinval): continue
            kind = "one-coset" if len(full) == 1 else ("seven-pair" if pairs == 7 else "six-pair")
            cnt = Counter(S); B = sorted(b for b in range(h) if cnt[b] >= 1 and cnt[b + h] >= 1)   # antipodal pairs incl. those inside the coset
            G = [1]
            for b in B: G = polymul(G, [(-pow(g, 2 * b, Q)) % Q, 1])                              # G(w), w = z^2, roots zeta^{2b}
            Ge = [G[2 * i] for i in range((len(G) + 1) // 2)]; Go = [G[2 * i + 1] for i in range(len(G) // 2)]
            ve = (ev(Ge, x), lprime(Ge)); vo = (ev(Go, x), lprime(Go)); vyo = (x * ev(Go, x) % Q, zj * (Go[2] if len(Go) > 2 else 0) % Q)
            P = [1]
            for s in S: P = polymul(P, [(-pow(g, s, Q)) % Q, 1])
            P = P + [0] * (D - len(P)); rk = rank_mod(phases(P, 4, mp))
            ok = par(ve, vo) and (rk == 2 or par(vo, vyo)) and ((kind == "six-pair") == (rk == 3))
            fails += not ok; found[(kind, rk)] += 1; bases.add(tuple(B))
        assert fails == 0 and dict(found) == want[a], (a, fails, dict(found))
        print(f"(b) rung {a}: sub-period certificates by (kind, rank) {dict(found)}; base vectors collinear on all; {len(bases)} distinct bases B  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
