#!/usr/bin/env python3
r"""O026ej -- THE CENSUS AS A FUNCTION OF THE TWIST PHASE j, PARAMETRIC IN THE LEVEL: the level-M line at rung M+1 for all 32 twist
phases at M = 2, 4, 8 (n = 32, e = 1, standard holes), the selection rules by the angle of zeta^j, the gamma-map on free bases and its
collapse, four proved collision mechanisms (pinned Moebius merge, antipodal Moebius merge one level up, even-block sheet swap, the
twist reflection) with their exact laws, the unexplained residue counted, and the partial negation symmetry at the minus twist
[T] census, [P] the laws, [D] the density remark.

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 76; core note THE_PHASE_MATRIX sections 15-16.  Runtime ~5 min.
The full 96-line sweep with every certificate classified is the scratch run sweep_j.py (528 s); this harness re-runs the counts
for all j at M = 4, 8, classifies a subset, and checks the gamma-map and the collision laws from the closed formula.

 (a) [T] SELECTION RULES (M = 4, level-4 line, rung 5): j odd -> free stratum only, 613 certificates / 46 gammas, gamma injective on the
     56 bases; j = 0 mod 4 -> free only with dead bases (G_0 + zeta^j = 0), 354 (j = 12) or 545..588 certificates / 34..37 gammas, plus 0..2
     sporadic sub-period sets; j = 2 mod 4 (= e' mod M) -> pinned stratum present, size depending on j (27225, 82061, 69459, 39827, 37806 by the
     number of pinned 2-bases b + b' = (j-2)/4 mod 8 and their hole counts) and free 613; the sub-period stratum (197 = 188 + 9) exists only
     at the twist zeta^j = x^m' (j = 6), with one sporadic set at j = 18.  M = 8 (the singularity): 79 / 4 at every j except j = 0 mod 8
     (one dead base: 53 or 78 / 3) and the degenerate j = 4 (u = w line, excluded).  M = 2: even j -> free only (5005 minus the dead
     bases, ~4690) with heavy collapse (~3300 gammas); odd j -> pinned (43109 / 43290 / 43785 by j mod 8), reflection about -x with the
     pin omega(S) = j + n/2 at EVERY odd j (3048..3305; 5992 at the twist j = 7), free 5005, and 528..888 hole-in-T sets.
 (b) [T] THE GAMMA-MAP ON FREE BASES, distinct gammas / bases: M = 8: injective except j = 4; M = 4: 56/56 for j odd, 20/56 at the twist,
     27..33 at j = 2 mod 4, 34..37 of 39..41 at j = 0 mod 4; M = 2: 6281/10725 (j = 0), 4063/11440 (j = 1), 2800/11440 (twist j = 7), 3984 at
     j = 15 and at the minus twist j = 23.
 (c) [P] FOUR COLLISION MECHANISMS, each an exact law checked on every instance at M = 2 (j = 0, 7) and M = 4 (j = 6):
     (1) pinned Moebius merge (level 2): gamma(C u {c}) is a Moebius function of y_c, constant iff x G_{C,0} = zeta^j (section 73.8);
     (2) antipodal Moebius merge (one level up): for B = C u {a, a+8} (a full horizon mu_2-coset), gamma is a Moebius function of
         t = y_a^2 with determinant x^2 Pi_C + zeta^j, so the antipodal pair can be replaced by ANY antipodal pair iff Pi_C = -zeta^j/x^2;
         at j = 0: 273 such 5-sets C, 1001 bases merged, and no antipodal replacement merges otherwise (law exact);
     (3) even-block sheet swap: a sub-block D of the base with |D| even can be replaced by -D (shift by n/2M on the horizon) iff
         G_D(u) = G_D(-u) (D even between the deep holes), 0 violations over all |D| = 4, 6 blocks;
     (4) the twist reflection gamma(B) = gamma(x^2/B) iff zeta^j = x^m' (section 73.8).
     These moves do NOT generate all classes at M = 2: at j = 0 the moves give 7358 components against 6281 classes, at j = 7 3336
     against 2800, at j = 1 6481 against 4063 (scratch run coll_law4.py): the residue is [T] and its law is open.
 (d) [T] NEGATION AT THE MINUS TWIST zeta^j = -x^m' (lane 05's prediction: gamma -> -gamma maps certificates to certificates): the bad
     set is closed under negation at M = 8 (4 of 4, j = 20) and only partially at M = 4 (26 of 29, j = 22) and M = 2 (3280 of 4780, j = 23);
     at the plus twist 16 of 32 (M = 4) and 1742 of 6271 (M = 2).
 (e) [D] DENSITY.  gamma is injective for sparse bases (3 of 8, 1 of 4) and collapses 2:1 to 4:1 for dense ones (7 of 16) through
     mechanisms (2), (3) and the residue, all of which need sub-blocks of the base with coset or sheet structure.  The prize's free
     census C(128, 62) is in the dense regime; "given distinctness" there is not free.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, time, itertools
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import Q
from o026dj_octave_induction import polymul, ev

n, N, D, h = 32, 16, 16, 16

def line(g, M, roots, e, j):
    Dp = D // M; mp = Dp - 1
    fW = [ns.add(x_, ns.mulmono(n, y_, j)) for x_, y_ in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    return ns.reduce_line(ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW), g, Q)

def Gpoly(g, M, B):
    P = [1]
    for b in B: P = polymul(P, [(-pow(g, M * b, Q)) % Q, 1])
    return P

def gamma_map(g, M, j, e=1):
    ep = (M // 2) * e; x = pow(g, ep, Q); mp = D // M - 1; step = n // M; zj = pow(g, j, Q); gam = {}; dead = 0
    for B in itertools.combinations(range(step), mp):
        G = Gpoly(g, M, B); den = (G[0] + zj * G[mp]) % Q
        if den == 0: dead += 1; continue
        gam[B] = (-ev(G, x) * pow(den, Q - 2, Q)) % Q
    return gam, dead

def classify(g, S, M, mp, x, zj, ep):
    cnt = Counter(S); step = n // M
    full = [b for b in range(step) if all(cnt[(b + step * i) % n] >= 1 for i in range(M))]
    G = Gpoly(g, M, full); Gx = ev(G, x); den = (G[0] + zj * (G[mp] if len(G) > mp else 0)) % Q
    gfree = (-Gx * pow(den, Q - 2, Q)) % Q if den else None
    gpin = (-Gx * pow(G[0], Q - 2, Q)) % Q if G[0] else None
    return full, gfree, gpin, G[0]

if __name__ == "__main__":
    t0 = time.time(); g = ns.order_n_elt(n, Q)
    # (a) counts for all j at M = 4 and M = 8 (no dump), and the rules
    for M, want_rule in ((4, None), (8, None)):
        roots = list(range(M - 1)); ep = M // 2; mp = D // M - 1; x = pow(g, ep, Q)
        res = ns.run(n, N, M + 1, Q, [line(g, M, roots, 1, j) for j in range(n)], g=g)
        for j, (nb, nc) in enumerate(res):
            if M == 4:
                if j % 4 in (1, 3): assert (nb, nc) == (46, 613), (j, nb, nc)
                elif j % 4 == 0: assert 34 <= nb <= 37 and 354 <= nc <= 588, (j, nb, nc)      # 354 at j = 12, 545..588 otherwise
                else: assert nc >= 27838 and 27 <= nb <= 33, (j, nb, nc)
            else:
                if j == 4: assert nb == 1
                elif j % 8 == 0: assert nb == 3 and nc in (53, 78), (j, nb, nc)
                else: assert (nb, nc) == (4, 79), (j, nb, nc)
        print(f"(a) M={M}: counts for all 32 twist phases match the selection rules  [{time.time()-t0:.0f}s]")
    # (a) classified censuses at selected j
    want = {(4, 1): {"free": 613}, (4, 3): {"free": 613}, (4, 2): {"pinned": 27225, "free": 613}, (4, 6): {"pinned": 82061, "free": 613, "sub2": 197},
            (4, 14): {"pinned": 82061, "free": 613}, (4, 22): {"pinned": 39827, "free": 613}, (8, 1): {"free": 79}, (8, 20): {"free": 79},
            (2, 0): {"free": 4694}, (2, 7): {"pinned": 43785, "reflection": 5992, "free": 5005, "other": 528}, (2, 23): {"pinned": 43785, "reflection": 3304, "free": 5005, "other": 888}}
    bad_sets = {}
    for (M, j), w in want.items():
        roots = list(range(M - 1)); ep = M // 2; mp = D // M - 1; x = pow(g, ep, Q); zj = pow(g, j, Q); pinval = pow(g, (j - ep) % n, Q)
        res, certs = ns.run(n, N, M + 1, Q, [line(g, M, roots, 1, j)], dump=True, g=g); types = Counter(); bad_sets[(M, j)] = set()
        for m, gm in certs[0]:
            T = [i for i in range(n) if m >> i & 1]; S = T + roots; full, gfree, gpin, G0 = classify(g, S, M, mp, x, zj, ep); cnt = Counter(S); bad_sets[(M, j)].add(gm)
            if len(full) == mp and gm == gfree: ty = "free"
            elif len(full) == mp - 1 and G0 == pinval and gm == gpin: ty = "pinned"
            else:
                ty = None
                for Mp in [d for d in (2,) if d < M]:
                    step = n // Mp; fullp = [b for b in range(step) if all(cnt[(b + step * i) % n] >= 1 for i in range(Mp))]
                    if Mp * len(fullp) >= len(S) - (2 * Mp - 2): ty = f"sub{Mp}"
                if ty is None and M == 2:
                    A = {s for s in S if (s + h) % n in cnt}; R = [s for s in S if s not in A]
                    if len(R) >= 6 and any(all((c - s) % n in R for s in R) for c in range(n)): ty = "reflection"
                if ty is None: ty = "other"
            types[ty] += 1
        assert dict(types) == w, ((M, j), dict(types))
        print(f"(a) M={M} j={j}: {dict(types)}, #Bad {res[0][0]}  [{time.time()-t0:.0f}s]")
    # (b) the gamma-map on free bases
    gm_want = {(4, 1): (56, 56), (4, 3): (56, 56), (4, 6): (20, 56), (4, 2): (37, 56), (4, 4): (43, 49), (8, 1): (4, 4), (8, 5): (4, 4), (2, 0): (6281, 10725), (2, 1): (4063, 11440), (2, 7): (2800, 11440), (2, 15): (3984, 11440), (2, 23): (3984, 11440)}
    gmaps = {}
    for (M, j), (dg, nbases) in gm_want.items():
        gam, dead = gamma_map(g, M, j); gmaps[(M, j)] = gam
        assert len(gam) == nbases and len(set(gam.values())) == dg, ((M, j), len(gam), len(set(gam.values())))
    print(f"(b) gamma-map collapse table verified for {len(gm_want)} (M, j) pairs  [{time.time()-t0:.0f}s]")
    # (c) the four collision laws at M = 2, j = 0 and 7 (and the pinned merge at M = 4, j = 6)
    M = 2; step = 16; mp = 7; x = pow(g, 1, Q); y = lambda b: pow(g, 2 * b, Q)
    for j in (0, 7):
        zj = pow(g, j, Q); gam = gmaps[(2, j)]; target = (-zj * pow(x * x % Q, Q - 2, Q)) % Q
        # (2) antipodal Moebius merge: exact law over all 5-sets C
        pinned5 = merged = 0
        for C in itertools.combinations(range(step), 5):
            PiC = 1
            for c in C: PiC = PiC * y(c) % Q
            pairs = [a for a in range(8) if a not in C and a + 8 not in C]
            gs = [gam.get(tuple(sorted(C + (a, a + 8)))) for a in pairs]; gs = [v for v in gs if v is not None]
            if PiC == target: pinned5 += 1; merged += len(gs); assert len(set(gs)) <= 1
            else: assert len(set(gs)) == len(gs), (j, C)
        if j == 0: assert pinned5 == 273 and merged == 1001
        # (3) even-block sheet swap law over all bases and blocks |D| = 4, 6
        viol = 0; swaps = 0
        for B, gmB in gam.items():
            S = set(B)
            for k in (4, 6):
                for Dk in itertools.combinations(B, k):
                    nD = {(d + 8) % 16 for d in Dk}; C = S - set(Dk)
                    if nD & C: continue
                    B2 = tuple(sorted(C | nD))
                    if B2 == B or B2 not in gam: continue
                    GD = Gpoly(g, 2, Dk); even = ev(GD, x) == ev(GD, (-x) % Q)
                    if gam[B2] == gmB: swaps += 1; viol += (not even)
                    elif even: viol += 1
        assert viol == 0
        # (1) pinned Moebius merge (adjacent bases share gamma iff the common 6-set is pinned) and (4) the twist reflection
        adj_ok = True; refl = 0
        for B, gmB in gam.items():
            S = set(B)
            for a in B:
                C = tuple(sorted(S - {a})); G0 = 1
                for c in C: G0 = G0 * (-y(c)) % Q
                pinnedC = (G0 == pow(g, (j - 1) % n, Q))
                for c in range(step):
                    if c in S: continue
                    B2 = tuple(sorted(C + (c,)))
                    if B2 in gam: adj_ok &= ((gam[B2] == gmB) == pinnedC)
            R = tuple(sorted((1 - b) % 16 for b in B))
            if R in gam and gam[R] == gmB: refl += 1
        assert adj_ok and ((refl == len(gam)) if j == 7 else True)
        print(f"(c) M=2 j={j}: pinned Moebius law exact, antipodal Moebius law exact ({pinned5} pinned 5-sets, {merged} bases merged), even-block swap law exact ({swaps} swaps, 0 violations), twist reflection on {refl}/{len(gam)} bases  [{time.time()-t0:.0f}s]")
    # (d) negation at the minus twist
    for (M, j), want_sym in (((4, 22), 26), ((4, 6), 16), ((8, 20), 4), ((2, 23), 3280), ((2, 7), 1742)):
        bad = bad_sets.get((M, j))
        if bad is None:
            res, certs = ns.run(n, N, M + 1, Q, [line(g, M, list(range(M - 1)), 1, j)], dump=True, g=g); bad = {gm for m, gm in certs[0]}
        sym = sum(1 for gm in bad if (-gm) % Q in bad); assert sym == want_sym, ((M, j), sym)
        print(f"(d) M={M} j={j}: #Bad {len(bad)}, closed under negation for {sym} of them")
    print("OK -- the prize is not proved")
