#!/usr/bin/env python3
r"""O026ee -- THE RUNG INDUCTION: one added point, the same gamma, exact in both directions on one line   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 72.  Runtime ~4 min (one line object run at rungs 2-5 at n = 32, and
at rungs 2-5 at n = 16; the 543512 rung-2 certificates at n = 32 dominate).

Fix a line (u, w) and gamma; H = H_u + gamma H_w (the Hankel operator of the syndromes).  Since V_{T u {s}} = (z - s) V_T,
    (SHIFT)   (H v_{T u {s}})_k = (H v_T)_{k+1} - s (H v_T)_k       for every k with k+1 inside the window.
 (a) [P] UP.  If T is a rung-a certificate for gamma (rows 0..a-1 of H v_T vanish) then for every s not in T, T u {s} has rows
     0..a-2 vanishing, hence is a rung-(a-1) certificate for the SAME gamma -- unless T u {s} is "both zero" (H_u v and H_w v both
     vanish on rows < a-1), which Def. 4.3 excludes; that needs the u-rows and the w-rows of T to be geometric with ratio s.
 (b) [P] DOWN.  If T u {s} and T u {s'} are rung-(a-1) certificates for gamma with s != s', subtracting the two shift identities gives
     (s - s') (H v_T)_k = 0 for k <= a-2, then (H v_T)_{k+1} = 0 from either: rows 0..a-1 vanish, T is a rung-a certificate for gamma
     (and not both zero, since T u {s} is not).  Hence
         Cert_a(gamma) = { T : T u {s} in Cert_{a-1}(gamma) for all s not in T } = { T : two distinct such s }
                       = intersections of pairs of rung-(a-1) certificates for gamma that differ in one point.
     The base is rung 1, where every t-set is a certificate for its own gamma_1(T) = -phi_u(V_T)/phi_w(V_T); rung 2 is the level sets
     of gamma_1 closed under one move; rung a is that closure iterated.  Same line, same gamma, no fold, no coupling, every hole period.
 (c) [T] On the structured rung-3 line of (32,16) (M = 2, hole 0, e = 1, j = 7), ONE line object run at rungs 2, 3, 4, 5:
     the certificate sets at rungs 3, 4, 5 are reconstructed EXACTLY from the previous rung by (b): 543512 rung-2 certificates
     (24956 bad gammas) -> 55310 -> 4284 -> 189 (167 bad gammas), and (a) holds for every certificate and every added point
     (including the hole, a multiset move): 1050890 + 85680 + 3969 (T, s) pairs, 0 both-zero exceptions.  Same at (16,8), rungs
     2-5: 796 -> 138 -> 16 -> 1, 0 exceptions.
 (d) [D] In section 66's terms: the collinearity of M+1 points at rung M+1 is the collinearity of M points at rung M for two locators
     one move apart; the strata of rung a are the move-closed pieces of rung a-1 (the defect is move-free: rotation; the block is
     not: pin and sine ratio).  What is open in (ii) becomes: which pairs of rung-M certificates for one gamma differ in one point.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, time
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ec_emergent_symmetry import poly_from_roots

def line(n, N, M, roots, e, j, q):
    D = n - N; Dp = D // M; mp = Dp - 1; g = ns.order_n_elt(n, q)
    fW = [ns.add(x, ns.mulmono(n, y, j)) for x, y in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    return g, ns.reduce_line(ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW), g, q)

def certs_at(n, N, a, q, red, g):
    res, certs = ns.run(n, N, a, q, [red], dump=True, g=g)
    d = {}
    for m, gm in certs[0]:
        T = frozenset(i for i in range(n) if m >> i & 1); assert T not in d; d[T] = gm
    return res[0], d

def rows(v, su, sw, a, q):
    U = [sum(v[k] * su[i + k] for k in range(len(v))) % q for i in range(a)]
    W = [sum(v[k] * sw[i + k] for k in range(len(v))) % q for i in range(a)]
    return U, W

if __name__ == "__main__":
    t0 = time.time(); q = 1179649
    for (n, N, rungs, want) in ((32, 16, (2, 3, 4, 5), {2: 543512, 3: 55310, 4: 4284, 5: 189}), (16, 8, (2, 3, 4, 5), {2: 796, 3: 138, 4: 16, 5: 1})):
        g, (su, sw) = line(n, N, 2, [0], 1, (n - N) // 2 - 1, q); C = {}
        for a in rungs:
            (nbad, ncert), C[a] = certs_at(n, N, a, q, (su, sw), g)
            assert ncert == len(C[a]) and want.get(a, ncert) == ncert, (a, ncert)
            print(f"({n},{N},{a}): #Bad {nbad}, {ncert} certificates  [{time.time()-t0:.0f}s]")
        pts = [pow(g, i, q) for i in range(n)]
        for a in rungs[1:]:
            lo, hi = C[a - 1], C[a]
            # (a) UP with the both-zero exceptions counted; (SHIFT) checked numerically on the way
            ups = exc = 0
            for T, gm in hi.items():
                v = poly_from_roots(sorted(T), g, q); U, W = rows(v, su, sw, a, q); assert all((U[k] + gm * W[k]) % q == 0 for k in range(a))
                for s in range(n):
                    if s in T: continue
                    Ts = T | {s}; v2 = poly_from_roots(sorted(Ts), g, q); U2, W2 = rows(v2, su, sw, a - 1, q)
                    assert all(U2[k] == (U[k + 1] - pts[s] * U[k]) % q and W2[k] == (W[k + 1] - pts[s] * W[k]) % q for k in range(a - 1)), "(SHIFT)"
                    if any(U2) or any(W2): assert lo.get(Ts) == gm, "(a) up"; ups += 1
                    else: assert Ts not in lo; exc += 1
            # (b) DOWN: rebuild rung a from rung a-1 by one-point moves
            key = defaultdict(set)
            for Tp, gm in lo.items():
                for s in Tp: key[(Tp - {s}, gm)].add(s)
            rebuilt = {T: gm for (T, gm), ss in key.items() if len(ss) >= 2}
            assert rebuilt == hi, (a, len(rebuilt), len(hi))
            print(f"  rung {a-1} -> {a}: DOWN rebuilds all {len(hi)} rung-{a} certificates from one-point moves ({sum(1 for v in key.values() if len(v) == 1)} single-move keys discarded); UP holds on {ups} (T, s) pairs, {exc} both-zero exceptions  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
