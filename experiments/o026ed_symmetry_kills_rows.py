#!/usr/bin/env python3
r"""O026ed -- SYMMETRY KILLS ROWS, THE FIELD FILLS THE REST: the elementary object re-centred from the atom line to the pair
(pole divisor of the weights, circle symmetry preserving it).  Rotation is universal for every FOLDED word because a horizon
function multiplies harmonics within residue classes mod M; reflection closes a certificate only when the evaluation divisor is a
SINGLE ORBIT {u, -u} of the inversion (the antisymmetry P(u) = (-1)^p P(-u) lives on that orbit) -- two atoms give two orbits,
and so do the four lifts at M = 4 (section 63), the same reason twice; the rows a symmetry does not kill are the codimension, and
each remaining generic row costs 1/q   [P] + [T] + [D].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 69; core note THE_PHASE_MATRIX section 11 (addendum).  Runtime ~3 min.
Setting: (32,16,3), M = 2, hole 0, q = 1179649; ends word e_0 + zeta^j e_7 with the twist j varied.

 (a) [T] TUNING THE TWIST DOES NOT REVIVE REFLECTION FOR TWO ATOMS.  Pair zeta, zeta^3 (kappa^2 = x_0 x_1 = zeta^4, kappa = +-zeta^2,
     kappa^7 = +-zeta^14, so the naive twist condition zeta^j = kappa^m' gives j in {14, 30}) at j = 7, 14, 30, 15, 31, 6, 22 and pair
     zeta, zeta^5 at j = 7, 21, 5: every certificate is a clique.  Count 5005 for odd j and 5005 - #{cliques with 2 sum b = j mod 32}
     for even j (those cliques have G_0 + zeta^j = 0, W = 0, and are not certificates): 4690 = 5005 - 315 at j = 14, 30, 6, 22.
 (b) [P] ORBITS.  An inversion z -> kappa/z preserves the divisor {z^2 = x_0} u {z^2 = x_1} iff kappa^2 = x_0 x_1; on the four lifts its
     orbits are {u_0, kappa/u_0}, {-u_0, -kappa/u_0}: two orbits, and {u, -u} is an orbit iff x_1 = x_0 and kappa = -x_0 (one atom, the
     odd lift; kappa = +x_0 is the even lift, fixing both deep holes).  At M = 4 the
     inversions preserving {z^4 = x} have kappa in mu_4 u^2 and two or three orbits on the four lifts, never one.  Verified in F_q over all half-point pairs
     and all kappa.  One evaluation orbit <=> one atom at M = 2: reflection is atomic, and section 63 is the same statement.
 (c) [T] THE ROW COUNT.  Free rotation leaves 0 rows: EVERY folded evaluation word (5 random vectors s in F_q^8, and 3 lines with
     both words random folded) has exactly the 5005 cliques as certificates, gamma = -sum_i s_i G_i / (G_0 + zeta^j) (resp. the ratio
     of the two words' pairings with G); no other certificate (a pinned accident would cost 1/q per block, expected 0.004 per line).
     No symmetry leaves a - 1 = 2 rows: 3 random UNFOLDED evaluation words give 0 certificates (expected 2 x 10^8 / q^2 ~ 10^-4).
 (d) [D] Section 67.3's "the structured line is the atom of the theory and the general line its superposition" holds for the
     functional (linear) and not for the strata (a rank condition): qualified in place.  The inductive invariant across octaves
     is the phase (residue class of harmonics), not the atom.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, itertools, time
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import Q
from o026dj_octave_induction import polymul, ev
from o026dl_mirror_identity import canon

n, N, a, M = 32, 16, 3, 2; D = n - N; Dp = D // M; mp = Dp - 1; h = 16; g = ns.order_n_elt(n, Q)

def fW(j): return [ns.add(x_, ns.mulmono(n, y_, j)) for x_, y_ in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
def atoms(exps):
    s = [ns.zero(h) for _ in range(Dp)]
    for e in exps:
        for i in range(Dp): s[i] = ns.add(s[i], ns.mono(n, e * i))
    return s
def census(line):
    res, certs = ns.run(n, N, a, Q, [line], dump=True, g=g); st = Counter(); C = []
    for m, gm in certs[0]:
        S = {i for i in range(n) if m >> i & 1} | {0}; A, R = canon(S, n); st[(len(A) // 2, len(R))] += 1; C.append((S, gm))
    return res[0], dict(st), C
def Gpoly(block):
    G = [1]
    for b in block: G = polymul(G, [(-pow(g, 2 * b, Q)) % Q, 1])
    return G

if __name__ == "__main__":
    t0 = time.time()
    # (a) tuned twists on two-atom lines
    cliques = [(0,) + blk for blk in itertools.combinations(range(1, h), 6)]; assert len(cliques) == 5005
    for exps, js in (([1, 3], (7, 14, 30, 15, 31, 6, 22)), ([1, 5], (7, 21, 5))):
        for j in js:
            (nb, nc), st, C = census(ns.reduce_line(ns.exact_line(n, N, M, [0], atoms(exps), fW(j)), g, Q))
            dead = [B for B in cliques if (2 * sum(B) - j) % n == 0]
            assert set(st) == {(7, 0)} and nc == 5005 - len(dead), (exps, j, nc, st)
            assert all((Gpoly(B)[0] + pow(g, j, Q)) % Q == 0 for B in dead)
            print(f"(a) atoms zeta^{exps}, twist j = {j}: certs {nc} = 5005 - {len(dead)}, strata {st}, #Bad {nb}  [{time.time()-t0:.0f}s]")
    # (b) orbits of inversions on the evaluation divisor (F_q, lifts in mu_64 via a primitive 64th root)
    def root_of(gg, k):                                  # r with r^k = gg, r a primitive (k*32)-th root of unity
        base = ns.order_n_elt(32 * k, Q)
        return next(pow(base, t, Q) for t in range(32 * k) if pow(pow(base, t, Q), k, Q) == gg)
    g64 = root_of(g, 2); z64 = lambda k: pow(g64, k % 64, Q); x = lambda e: pow(g, e, Q)
    one_orbit = 0; other = Counter()
    for e0 in range(1, n, 2):
        for e1 in range(1, n, 2):
            lifts = {z64(e0), z64(e0 + 32), z64(e1), z64(e1 + 32)}
            for kk in range(64):                              # every inversion z -> kappa/z, kappa in mu_64, preserving the divisor
                kap = z64(kk); inv = lambda u: kap * pow(u, Q - 2, Q) % Q
                if {inv(u) for u in lifts} != lifts: continue
                orbits = {frozenset({u, inv(u)}) for u in lifts}
                single = (orbits == {frozenset(lifts)})     # the whole divisor is one orbit
                assert single == (e0 == e1 and kap == (-x(e0)) % Q), (e0, e1, kk)
                if single: one_orbit += 1
                else: other[(e0 == e1, (e1 - e0) % n == h, len(orbits))] += 1
                if e0 != e1: assert pow(kap, 2, Q) == x(e0 + e1) or (e1 - e0) % n == h   # kappa^2 = x_0 x_1, except the antipodal pair (a mu_4-symmetric divisor)
    assert one_orbit == 16
    print(f"(b) M=2: the evaluation divisor is a single orbit of an inversion in exactly {one_orbit} cases = one atom with the odd lift kappa = -x; all other (divisor, inversion) pairs by (same atom, antipodal atoms, #orbits): {dict(other)}")
    # M = 4: lifts z^4 = x, x = zeta^{e0} with e0 odd, in mu_128
    g128 = root_of(g, 4); assert pow(g128, 4, Q) == g
    z128 = lambda k: pow(g128, k % 128, Q); m4 = 0
    for e0 in range(1, n, 2):
        lifts = {z128(e0 + 32 * t) for t in range(4)}; assert all(pow(u, 4, Q) == x(e0) for u in lifts)
        for kk in range(128):
            kap = z128(kk)
            if {kap * pow(u, Q - 2, Q) % Q for u in lifts} != lifts: continue
            assert pow(kap, 4, Q) == pow(x(e0), 2, Q)
            orbits = {frozenset({u, kap * pow(u, Q - 2, Q) % Q}) for u in lifts}; assert len(orbits) in (2, 3); m4 += 1
    assert m4 == 64
    print(f"(b) M=4: {m4} (divisor, inversion) pairs, two or three orbits each, never one  [{time.time()-t0:.0f}s]")
    # (c) the row count: random folded words -> exactly the free stratum; random unfolded words -> nothing
    rnd = random.Random(11)
    def rand_folded(): return [[rnd.randrange(Q)] + [0] * (h - 1) for _ in range(Dp)]
    for k in range(5):
        s = rand_folded(); line = ns.reduce_line(ns.exact_line(n, N, M, [0], s, fW(mp)), g, Q)
        (nb, nc), st, C = census(line); assert nc == 5005 and st == {(7, 0): 5005}, (k, nc, st)
        sv = [c[0] % Q for c in s]
        for S, gm in C:
            G = Gpoly(sorted(b for b in S if b < h)); assert (gm * (G[0] + pow(g, mp, Q)) + sum(sv[i] * G[i] for i in range(Dp))) % Q == 0
        print(f"(c) random folded evaluation word {k}: certs {nc}, all cliques, gamma = -sum s_i G_i/(G_0 + zeta^j) on all  [{time.time()-t0:.0f}s]")
    for k in range(3):
        s, t = rand_folded(), rand_folded(); line = ns.reduce_line(ns.exact_line(n, N, M, [0], s, t), g, Q)
        (nb, nc), st, C = census(line); assert nc == 5005 and st == {(7, 0): 5005}, (k, nc, st)
        sv = [c[0] % Q for c in s]; tv = [c[0] % Q for c in t]
        for S, gm in C:
            G = Gpoly(sorted(b for b in S if b < h)); assert (gm * sum(tv[i] * G[i] for i in range(Dp)) + sum(sv[i] * G[i] for i in range(Dp))) % Q == 0
        print(f"(c) both words random folded {k}: certs {nc}, all cliques, gamma = -<s,G>/<t,G>  [{time.time()-t0:.0f}s]")
    for k in range(3):
        su = [rnd.randrange(Q) for _ in range(D)]; sw = [v % Q for v in ns.reduce_line(ns.exact_line(n, N, M, [0], atoms([1]), fW(mp)), g, Q)[1]]
        res = ns.run(n, N, a, Q, [(su, sw)], g=g); assert res[0] == (0, 0), (k, res)
        print(f"(c) random unfolded evaluation word {k} with the standard ends: certs 0  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
