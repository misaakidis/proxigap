#!/usr/bin/env python3
r"""O026ei -- EVERY NUMBER OF THE DAY AGAINST ITS FORMULA, AND THE DENSE MECHANISM AT LEVEL 2: the rotation censuses at rungs
M-1..M+2 on the level-2, level-4 and level-8 lines are one pool formula; the pinned gamma-collapse is the horizon reflection alone;
the dihedral counts are the family; the beta = 0 pencil's collapse is the pair-free part (generic z) and the cyclotomic units (z = x);
the rung-2 census of the level-2 line is (one-point extensions of rung 3) + (isolated sets), every rung-2 certificate obeys the
residual rule omega(A) X(R) = zeta^j Y(R), and the isolated sets are mirror pairs about -x plus a core, the core of size one being
free and the cores of size >= 3 open   [P] + [T].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 77.  Runtime ~4 min (engine runs: rungs 2, 3 of the level-2 line;
rung 3 of the level-4 line; the exact Z[zeta] minors on 55212 sets dominate).

POOL FORMULA (rotation strata, level-M line, carrier R of M-1 holes, rung a, t = N - a).  A base B (full cosets) covers h_B holes.
S = cosets(B) ⊔ K with K drawing |K| - |R| + h_B points from a pool of n - M|B| + h_B (the outside points, the outside holes a second
time, the inside holes a second time), minus the draws completing an extra coset.  Free: |B| = m', |K| = M-2 (rung M+1), M-1 (rung M),
M (rung M-1), M-3 (rung M+2).  Pinned: |B| = m'-1 with (P_B)_0 = zeta^{j-e'}, |K| = 2M-2 / 2M-1 / 2M-3.  N(m,k,r) = #k-subsets of Z/m
with sum r = (C(m,k) ± phi(2) C(m/2,k/2))/m (sign by the parity of r).
 (a) [P]+[T] level 2, (32,16,3): free C(15,6) = 5005; pinned 200*189 + 19*315 = 43785 with 504 = N(16,6,3) pinned 6-bases, 189
     containing pair 0; (16,8,3): 21 and 72 + 33 = 105 with N(8,2,1) = 4; rung 4: 21*189 + 315 = 4284, 13 + 3 = 16; rung 5 of the
     level-2 line: 189.  Level 4: 613, 5876, 38 (free, rungs 5, 4, 6); 82061, 301008, 17772 (pinned at j = 6, rungs 5, 4, 6, over the
     four pinned 2-bases = the reflection orbits {0,1},{2,7},{3,6},{4,5}); 48 dead free sets at j = 4 (7 bases with sum = 1 mod 8).
     Singularity: 8100, 1000, 79.  (16,8,5): 3 free; at j = 2 = e' (the degenerate line) C(16,3) - 3 = 557.  Level-4 line at rung 3:
     free-type |K| = 4: 38455 - 20 = 38435 = 190 + 9000 + 29245; mu_2-periodic sets with 0/1/2 full cosets: 32, 400, 660 (phase 0 is
     unread at rung M-1, so a periodic set needs only its one live phase in the hyperplane).
 (b) [P]+[T] pinned gamma collapse at (32,16,3): 504 bases -> 280 gammas = 224 mirror pairs (b -> 1-b, the horizon reflection) + 56
     self-mirror bases; 189 -> 167.  No other collision.
 (c) [T] dihedral family at (32,16,3): 3192 + 2352 + 448 (p' = 3, 5, 7) = 5992 with the hole single, 528 with the hole doubled
     (block pair {0,16} and orbit {0,17}); 6520 in all.
 (d) [P]+[T] beta = 0 pencil at n = 32: 8008 antipodal sets give 3025 = sum_k C(8,6-2k) 2^(6-2k) gammas at generic z (horizon-
     antipodal pairs are transparent) and 562 at z = x (chord ratios are ±u_k^{±1} for the four independent cyclotomic units
     u_k = (1 - zeta^k)/(1 + zeta^k), k = 1,3,5,7; 562 = distinct sign-and-exponent vectors); 504 = N(16,6,11) dead at j = 6.
 (e) [T] the analogue's 21 random hits on pencil A (|T''| = 12, j = 7): 3 free + 16 pinned + 1 dihedral (p' = 3) + 1 admissible
     non-mirror residual.
 (f) [P]+[T] rung 2 of the level-2 line: 543512 = 488300 one-point extensions of rung-3 certificates with the same gamma + 55212
     isolated; 55021 isolated are structural (exact minors), 191 accidents; the isolated sets carry 18685 gammas absent at rung 3.
     RESIDUAL RULE: for S = A ⊔ R (A the antipodal block), with X(R) = Fe(x) Fo_0 - Fo(x) Fe_0 and Y(R) = Fo(x) Fe_d - Fe(x) Fo_d
     (F = P_R, d = floor(|R|/2)), the certificate is  omega(A) X(R) = zeta^j Y(R):  holds on all 543512.  |Y/X| = 1 over C for every
     residual, so R is admissible iff Y/X is a root of unity (a Galois-symmetric condition; hence structural).  Core census: after
     removing all mirror pairs about -x from the residual, the isolated sets have cores of size 1: 46376 (12320 with the hole
     unpaired), 3: 5675, 5: 2277, 7: 819, 9: 58, 11: 7.  The size-1 core is free (any point; the identity closes through
     zeta^{23} + zeta^7 = 0, i.e. the twist condition); cores of size >= 3 are the open part of the dense regime.
 (g) [T] the 128 pair-free isolated sets are the hole plus seven mirror pairs about -x with diameter 1 empty (2^7); the 448 with the
     pair {1,16} are also certificates (they carry the block pair {0,16}).

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, itertools, time, random
from math import comb
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026ee_rung_induction import line, certs_at
from o026ec_emergent_symmetry import defects, poly_from_roots

q = 1179649

def N(m, k, r): return sum(1 for c in itertools.combinations(range(m), k) if sum(c) % m == r)

def count_stratum(n, M, R, bases, K_size):
    step = n // M; total = 0
    for B in bases:
        cos = {(b + step * i) % n for b in B for i in range(M)}; inside = [r for r in R if r in cos]; outside_h = [r for r in R if r not in cos]
        pool = [p for p in range(n) if p not in cos and p not in outside_h] + outside_h + inside
        for ch in itertools.combinations(range(len(pool)), K_size - len(outside_h)):
            K = Counter(outside_h); K.update(pool[i] for i in ch)
            if any(all(K[(b + step * i) % n] >= 1 for i in range(M)) for b in range(step) if b not in B): continue
            total += 1
    return total

if __name__ == "__main__":
    t0 = time.time(); n = 32; h = 16; g = ns.order_n_elt(n, q); z = lambda k: pow(g, k % n, q); inv = lambda v: pow(v, q - 2, q)
    # (a) the pool formula
    pairs16 = range(16)
    assert count_stratum(32, 2, [0], [B for B in itertools.combinations(pairs16, 7) if 0 in B], 0) == 5005
    pinned = [B for B in itertools.combinations(pairs16, 6) if sum(B) % 16 == 3]; a = sum(1 for B in pinned if 0 in B); b = len(pinned) - a
    assert (len(pinned), a, b) == (504, 189, 315) and (comb(16, 6) + comb(8, 3)) // 16 == 504 and N(16, 6, 11) == 504
    assert count_stratum(32, 2, [0], pinned, 2) == 43785 == 200 * a + 19 * b and 21 * a + b == 4284 and a == 189
    assert count_stratum(16, 2, [0], [B for B in itertools.combinations(range(8), 2) if sum(B) % 8 == 1], 2) == 105 and N(8, 2, 1) == 4 and comb(7, 2) == 21
    bases3 = list(itertools.combinations(range(8), 3)); hB = lambda B: sum(1 for r in (0, 1, 2) if r in B)
    assert sum(comb(20 + hB(B), hB(B) - 1) for B in bases3 if hB(B) >= 1) == 613 and sum(comb(20 + hB(B), hB(B)) for B in bases3) == 5876
    assert sum(comb(20 + hB(B), hB(B) - 2) for B in bases3 if hB(B) >= 2) == 38 and sum(comb(20 + hB(B), hB(B) + 1) for B in bases3) - 20 == 38435
    pin2 = [B for B in itertools.combinations(range(8), 2) if sum(B) % 8 == 1]; assert pin2 == [(0, 1), (2, 7), (3, 6), (4, 5)]
    assert count_stratum(32, 4, [0, 1, 2], pin2, 6) == 82061 and count_stratum(32, 4, [0, 1, 2], pin2, 7) == 301008 and count_stratum(32, 4, [0, 1, 2], pin2, 5) == 17772
    dead4 = [B for B in bases3 if sum(B) % 8 == 1]; assert len(dead4) == 7 and sum(comb(20 + hB(B), hB(B) - 1) for B in dead4 if hB(B) >= 1) == 48
    assert [sum(comb(24 + hh, t - 8 + hh) for hh in (2, 2, 2, 1)) for t in (9, 8, 7)] == [8100, 1000, 79] and comb(16, 3) - 3 == 557
    def count_B(npairs, nfree):
        c = 0
        for P in itertools.combinations(range(8), npairs):
            base = set(P) | {p + 8 for p in P}; rest = [x_ for x_ in range(16) if x_ not in base and (x_ + 8) % 16 not in base]
            for F in itertools.combinations(rest, nfree):
                if any((x_ + 8) % 16 in F for x_ in F): continue
                if {0, 1, 2} <= base | set(F): c += 1
        return c
    assert [count_B(k, 8 - 2 * k) for k in (0, 1, 2, 3)] == [32, 400, 660, 190]
    print(f"(a) pool formula: 5005, 43785, 105, 4284, 16, 189, 613, 5876, 38, 82061, 301008, 17772, 48, 8100, 1000, 79, 557, 38435, 32, 400, 660, 190 all reproduced  [{time.time()-t0:.0f}s]")
    # (b) pinned gamma collapse
    x = z(1); zj = z(7)
    def gamma_pin(B):
        G = poly_from_roots([2 * bb for bb in B], g, q); Gx = sum(c * pow(x, i, q) for i, c in enumerate(G)) % q
        return (-Gx * x % q) * inv(zj) % q
    cls = defaultdict(list)
    for B in pinned: cls[gamma_pin(B)].append(B)
    refl = lambda B: tuple(sorted((1 - bb) % 16 for bb in B))
    assert len(cls) == 280 and len({gamma_pin(B) for B in pinned if 0 in B}) == 167
    assert Counter(len(v) for v in cls.values()) == {2: 224, 1: 56} and all(refl(v[0]) == tuple(v[1]) for v in cls.values() if len(v) == 2) and all(refl(v[0]) == tuple(v[0]) for v in cls.values() if len(v) == 1)
    print(f"(b) pinned collapse 504 -> 280 = 224 mirror pairs + 56 self-mirror; 189 -> 167  [{time.time()-t0:.0f}s]")
    # (c) dihedral family
    orbits = list({frozenset({s, (17 - s) % n}) for s in range(n)}); apairs = [frozenset({bb, bb + h}) for bb in range(h)]
    def fam(double):
        cnt = Counter()
        for p in (3, 5, 7):
            for ch in itertools.combinations(orbits, p):
                R = set().union(*ch)
                if any((s + h) % n in R for s in R): continue
                for blk in itertools.combinations([A for A in apairs if not (A & R) or (double and A == frozenset({0, h}) and 0 in R and 16 not in R)], 7 - p):
                    S = Counter(R)
                    for A in blk: S.update(A)
                    if S[0] == 0 or sum(s * k for s, k in S.items()) % n != 23: continue
                    if (max(S.values()) > 1) != double: continue
                    cnt[p] += 1
        return cnt
    single, dbl = fam(False), fam(True)
    assert dict(single) == {3: 3192, 5: 2352, 7: 448} and dict(dbl) == {3: 528}
    print(f"(c) dihedral family 5992 = 3192 + 2352 + 448, plus 528 doubled-hole = 6520  [{time.time()-t0:.0f}s]")
    # (d) beta = 0 pencil
    vals = {}
    for S6 in itertools.combinations(range(16), 6):
        gm = 1
        for bb in S6: gm = gm * (x - z(2 * bb)) % q * inv((q - x - z(2 * bb)) % q) % q
        vals[S6] = gm
    zg = 5; valg = set()
    for S6 in itertools.combinations(range(16), 6):
        gm = 1
        for bb in S6: gm = gm * (zg - z(2 * bb)) % q * inv((q - zg - z(2 * bb)) % q) % q
        valg.add(gm)
    assert len(valg) == 3025 == sum(comb(8, 6 - 2 * k) * 2 ** (6 - 2 * k) for k in range(4)) and len(set(vals.values())) == 562
    def unit_class(bb):
        k = (2 * bb - 1) % 32; sgn = 1; e = 1
        if k > 16: k = 32 - k; sgn = -1
        if k > 8: k = 16 - k; e = -1; sgn = -sgn
        return k, e, sgn
    vecs = set()
    for S6 in itertools.combinations(range(16), 6):
        v = Counter(); sgn = 1
        for bb in S6: k, e, s_ = unit_class(bb); v[k] += e; sgn *= s_
        vecs.add((sgn, tuple(v[k] for k in (1, 3, 5, 7))))
    assert len(vecs) == 562
    print(f"(d) beta = 0 pencil: 3025 pair-free parts at generic z, 562 cyclotomic-unit classes at z = x  [{time.time()-t0:.0f}s]")
    # (e) the analogue's 21 hits
    mp, size = 6, 12; rng = random.Random(3); rnd = [sorted(rng.sample(range(n), size)) for _ in range(60000)]
    ev = lambda c, y: sum(v * pow(y, i, q) for i, v in enumerate(c)) % q
    def cert(rows):
        (aa, bb), (cc, dd) = rows
        if (aa * dd - bb * cc) % q: return None
        return (-aa * inv(bb)) % q if bb else ((-cc * inv(dd)) % q if dd else None)
    def split(S):
        R = Counter({s: k - min(k, S[(s + h) % n]) for s, k in S.items() if k - min(k, S[(s + h) % n])}); A = Counter(S); A.subtract(R); return +A, R
    axes = lambda R: [c for c in range(n) if all(R[(c - s) % n] == k for s, k in R.items())]
    hits = Counter()
    for S in rnd:
        P = poly_from_roots(S, g, q); E, O = P[0::2], P[1::2]
        if cert([(ev(E, x), (E[0] + zj * E[mp]) % q), (ev(O, x), O[0])]) is None: continue
        A, R = split(Counter(S)); r = sum(R.values()); hits['free' if r == 0 else 'pinned' if r == 2 else ('dihedral' if axes(R) == [17] else 'other')] += 1
    assert dict(hits) == {'free': 3, 'pinned': 16, 'dihedral': 1, 'other': 1}, dict(hits)
    print(f"(e) analogue: 21 random hits = 3 free + 16 pinned + 1 dihedral + 1 admissible non-mirror residual  [{time.time()-t0:.0f}s]")
    # (f) rung 2 of the level-2 line
    gl, red = line(32, 16, 2, [0], 1, 7, q); (nb2, nc2), C2 = certs_at(32, 16, 2, q, red, gl); (nb3, nc3), C3 = certs_at(32, 16, 3, q, red, gl)
    assert (nc2, nb2, nc3) == (543512, 24956, 55310)
    ext = set()
    for T, gm in C3.items():
        for s in range(n):
            if s not in T and C2.get(T | {s}) == gm: ext.add(T | {s})
    iso = [T for T in C2 if T not in ext]; assert (len(ext), len(iso)) == (488300, 55212)
    assert len({C2[T] for T in iso} - {C2[T] for T in ext}) == 18685
    def XY(R):
        F = poly_from_roots(sorted(R.elements()), g, q); Fe, Fo = F[0::2], F[1::2]; d = sum(R.values()) // 2
        Fe = Fe + [0] * (d + 1 - len(Fe)); Fo = Fo + [0] * (d + 1 - len(Fo))
        return (ev(Fe, x) * Fo[0] - ev(Fo, x) * Fe[0]) % q, (ev(Fo, x) * Fe[d] - ev(Fe, x) * Fo[d]) % q
    def omega(A):
        w = 1
        for s, k in A.items(): w = w * pow(z(s), k, q) % q
        return w
    def core(R):
        R = Counter(R)
        for s in list(R):
            while R[s] and R[(17 - s) % n]: R[s] -= 1; R[(17 - s) % n] -= 1
        return +R
    ok = 0; cores = Counter()
    for T in C2:
        S = Counter(T) + Counter([0]); A, R = split(S); X, Y = XY(R); ok += (omega(A) * X - zj * Y) % q == 0
        if T not in ext: c = core(R); cores[(sum(c.values()), 0 in c)] += 1
    assert ok == 543512, ok
    assert dict(cores) == {(1, False): 34056, (1, True): 12320, (3, False): 4034, (3, True): 1641, (5, False): 1317, (5, True): 960, (7, False): 326, (7, True): 493, (9, False): 8, (9, True): 50, (11, False): 2, (11, True): 5}, dict(cores)
    fW = [ns.add(a_, ns.mulmono(n, b_, 7)) for a_, b_ in zip(ns.E(n, 8, 0), ns.E(n, 8, 7))]
    su_ex, sw_ex = ns.exact_line(n, 16, 2, [0], ns.EV(n, 2, 8, 1), fW)
    kinds = Counter(ns.classify(n, 2, su_ex, sw_ex, sum(1 << s for s in T))[0] for T in iso); assert dict(kinds) == {'S': 55021, 'A': 191}, dict(kinds)
    print(f"(f) rung 2: 543512 = 488300 extensions + 55212 isolated (55021 structural, 191 accidents, 18685 new gammas); residual rule on all; core census as stated  [{time.time()-t0:.0f}s]")
    # (g) the 128 and the 448
    orb15 = [o for o in orbits if not (o & {0, 17})]; cnt = Counter()
    for ch in itertools.combinations(orb15, 7):
        R = set().union(*ch)
        if any((s + h) % n in R for s in R): continue
        cnt[(1 in R, frozenset(R) in C2, frozenset(R) in ext)] += 1
    assert dict(cnt) == {(False, True, False): 128, (True, True, False): 448}, dict(cnt)
    print(f"(g) hole + seven mirror pairs about -x: 128 with diameter 1 empty + 448 with the pair {{1,16}}, all isolated certificates  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
