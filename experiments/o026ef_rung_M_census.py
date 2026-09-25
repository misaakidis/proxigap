#!/usr/bin/env python3
r"""O026ef -- THE RUNG-M CENSUS OF THE LEVEL-M LINE, THE CLOSED FORM, AND THE TRANSFER TO RUNG M+1: at rung M every phase is read
once and there is no extra row, so the certificate is the pure rank-one condition on the 2 x M phase-point matrix (M-1 minors).
On the level-M lines at M = 4 (j = 3) and M = 8 every rung-M certificate is a free-stratum set (m' full cosets plus a defect) with
gamma = gamma(B) injective in the base, the counts obey one closed form, and then the rung induction (section 72) makes clause (ii)
at rung M+1 a two-line consequence.  On the j = 6 level-4 line rung 4 already carries the four base types that rung 5 has (free,
pinned, two sub-period), with the same bad set (32 = 32).  The field enters at rung M exactly when M - 1 = 1: rung 2 of the
level-2 line differs between two primes, rung 4 of the level-4 line does not   [T] census (lane 19), [P] closed form and transfer
(lane 05), [T] field.

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 73; core note THE_PHASE_MATRIX section 14 step 5.  Runtime ~4 min.
Lines: level-4 line (32,16,5): carrier holes {0,1,2}, e = 1 (x = zeta^2), twist j = 3 or 6; level-8 line (32,16,9): holes 0..6, e = 1
(x = zeta^4), j = 1; level-2 line (32,16,3): hole 0, e = 1, j = 7.  q = 1179649 and q' = 786433.

 (a) [T] RUNG-M CENSUS (lane 19).  Level 4, j = 3: rung 5 = 613 / 46 (known), rung 4 = 5876 / 56, rung 3 = 39529 / 1034.  Level 8:
     rung 9 = 79 / 4, rung 8 = 1000 / 4, rung 7 = 8100 / 4.  Level 4, j = 6: rung 5 = 82871 / 32 (= 82061 + 613 + 188 + 9, section 69.6),
     rung 4 = 309181 / 32.
 (b) [P] CLOSED FORM (lane 05), free stratum on the level-M line with carrier R (|R| = M - 1) at rung a, t = N - a, B over the
     m'-subsets of the horizon, h_B = |cosets(B) ∩ R|:
         #Cert(a) = sum_B C(n - M m' + h_B, t - M m' + h_B),     #Bad(a) = #{B : t - M m' + h_B >= 0}.
     Reproduces every number of (a) for j = 3 at rungs 4, 5 and for level 8 at rungs 7, 8, 9 exactly.  At rung M - 1 (a phase unread)
     the census exceeds the formula at level 4 (39529 > 38465) but not at the singularity (8100 = 8100).
 (c) [T] CLASSIFICATION.  j = 3 rung 4: all 5876 have exactly m' = 3 full mu_4-cosets, gamma = -G(x)/(G_0 + zeta^j G_m'), and the 56
     bases give 56 distinct gammas (injective).  Level 8 rungs 7, 8: all certificates have one full mu_8-coset, 4 bases, 4 gammas.
     j = 6 rungs 4 and 5: exhaustively four types -- free (m' cosets, 5876 -> 613), pinned (m'-1 cosets with G_0 = zeta^(j-e'),
     gamma = -G(x)/G_0, 301008 -> 82061), sub-period Rot_2 with no full mu_4-coset (six or seven antipodal pairs, 2040 -> 188) and
     with one coset (five pairs, 257 -> 9); nothing else; the bad set is the same 32 gammas at both rungs.
 (d) [P] TRANSFER (lane 05).  Section 72: rung-(M+1) certificates for gamma are intersections of pairs of rung-M certificates for gamma
     one move apart.  If every rung-M certificate for gamma contains the cosets of one base B(gamma), then so does every rung-(M+1)
     certificate for gamma, hence (ii) at rung M+1 = the free stratum, given (c).  Checked directly: every one-point extension of
     every rung-(M+1) certificate on the j = 3 and level-8 lines is a rung-M certificate (rank one on the M phase points) with the
     same gamma and the same base -- 613 x 20 and 79 x 24 extensions, 0 failures.
 (f) [T]+[P] GAMMA COLLISIONS ON THE j = 6 LINE ARE THE PIN OR THE TWIST REFLECTION (section 73.8).  The 56 free bases give 20 gammas:
     4 shared by the six completions B ∪ {c} of a pinned 2-coset base B (gamma(B ∪ {c}) is a Moebius function of y_c, constant iff
     x G_0 = zeta^j), 16 shared by a base and its reflection 1 - B through the folded point (gamma(B) = gamma(x^2/B) for all B iff
     zeta^j = x^m', the twist condition of section 60, which holds on this line and not on j = 3).  Every one-point extension of a
     rung-5 certificate is a rung-4 certificate for the same gamma; 11988 pinned rung-5 sets have extensions of both free and pinned
     type, 184 sub-period sets of both sub-period types; every rung-5 certificate contains the common coset core of its gamma at
     rung 4.  Disjoint bases are never one move apart, so the transfer runs per base within each reflection pair.
 (e) [T] THE FIELD ENTERS AT ONE MINOR.  Rung 2 of the level-2 line (one minor, codimension 1): 543512 certificates / 24956 gammas at q,
     543592 / 24976 at q' -- 80 certificates and 20 gammas apart, the accidental solutions of one equation; the free stratum there is 101530 by (b).
     Rung 4 of the level-4 line (three minors): 5876 / 56 at both primes.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, time, itertools
from math import comb
from collections import Counter, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns
from o026di_dark_phases import Q
from o026dj_octave_induction import polymul, ev

n, N = 32, 16; D = n - N; h = n // 2

def line(M, roots, e, j, q, gg):
    Dp = D // M; mp = Dp - 1
    fW = [ns.add(x_, ns.mulmono(n, y_, j)) for x_, y_ in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    return ns.reduce_line(ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW), gg, q)

def census(M, roots, e, j, a, q=Q, gg=None, dump=True):
    gg = gg or ns.order_n_elt(n, q); out = ns.run(n, N, a, q, [line(M, roots, e, j, q, gg)], dump=dump, g=gg)
    if not dump: return out[0], None
    res, certs = out
    return res[0], [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]]

def closed_form(M, roots, a):
    mp = D // M - 1; step = n // M; t = N - a; cert = bad = 0
    for B in itertools.combinations(range(step), mp):
        hB = sum(1 for r in roots if r % step in B); k = t - M * mp + hB
        if k >= 0: cert += comb(n - M * mp + hB, k); bad += 1
    return cert, bad

def base_data(S, M, g, x, zj, mp):
    """full mu_M-cosets of the multiset S, antipodal pairs outside them, G(y), the free and pinned gammas, the pin."""
    step = n // M; cnt = Counter(S)
    full = [b for b in range(step) if all(cnt[(b + step * i) % n] >= 1 for i in range(M))]
    rest = Counter(cnt)
    for b in full:
        for i in range(M): rest[(b + step * i) % n] -= 1
    pairs = sum(1 for b in range(h) if rest[b] >= 1 and rest[b + h] >= 1)
    G = [1]
    for b in full: G = polymul(G, [(-pow(g, M * b, Q)) % Q, 1])
    Gx = ev(G, x); den = (G[0] + zj * (G[mp] if len(G) > mp else 0)) % Q
    gfree = (-Gx * pow(den, Q - 2, Q)) % Q if den else None
    gpin = (-Gx * pow(G[0], Q - 2, Q)) % Q
    return tuple(full), pairs, gfree, gpin, G[0]

def phase_points(S, M, g, x, zj, mp):
    P = [1]
    for s in S: P = polymul(P, [(-pow(g, s, Q)) % Q, 1])
    P = P + [0] * (D - len(P))
    Qs = [[P[q + M * i] for i in range(mp + 1)] for q in range(M)]
    return [(ev(Qq, x), (Qq[0] + zj * Qq[mp]) % Q) for Qq in Qs]

def rank_one(pts):
    nz = [p for p in pts if p != (0, 0)]
    if not nz: return False
    p0 = nz[0]
    return all((p[0] * p0[1] - p[1] * p0[0]) % Q == 0 for p in nz)

if __name__ == "__main__":
    t0 = time.time(); g = ns.order_n_elt(n, Q)
    # (a)+(b)+(c)+(d) on the j = 3 level-4 line and the level-8 line
    for (M, roots, e, j, rungs, want) in (
            (4, [0, 1, 2], 1, 3, (5, 4, 3), {5: (46, 613), 4: (56, 5876), 3: (1034, 39529)}),
            (8, list(range(7)), 1, 1, (9, 8, 7), {9: (4, 79), 8: (4, 1000), 7: (4, 8100)})):
        mp = D // M - 1; x = pow(g, (M // 2) * e, Q); zj = pow(g, j, Q); step = n // M
        cens = {}
        for a in rungs:
            (nb, nc), C = census(M, roots, e, j, a); assert (nb, nc) == want[a], (M, a, nb, nc); cens[a] = C
            cf = closed_form(M, roots, a)
            if a >= M or M == 8: assert cf == (nc, nb), (M, a, cf, nc, nb)      # at the singularity rung M-1 is still pure free stratum
            else: assert cf[0] < nc, (M, a, cf, nc)                              # level 4, rung 3: a phase unread, census exceeds the formula
            print(f"level {M} j={j} rung {a}: #Bad {nb} certs {nc}; free-stratum closed form {cf}  [{time.time()-t0:.0f}s]")
        # (c) classification at rung M and M-1 (level 8: rungs 8, 7; level 4: rung 4 only, rung 3 has an unread phase)
        for a in ([M] if M == 4 else [M, M - 1]):
            bases = {}
            for T, gm in cens[a]:
                full, pairs, gfree, gpin, _ = base_data(list(T) + roots, M, g, x, zj, mp)
                assert len(full) == mp and gm == gfree, (M, a, sorted(T), full)
                bases.setdefault(full, set()).add(gm)
            gam = [next(iter(v)) for v in bases.values()]
            assert all(len(v) == 1 for v in bases.values()) and len(set(gam)) == len(bases) == (comb(step, mp) if M == 4 else 4), (M, a, len(bases), len(set(gam)))
            print(f"   rung {a}: every certificate has m' = {mp} full cosets with gamma = gamma(B); {len(bases)} bases, gamma injective")
        # (d) transfer: one-point extensions of rung-(M+1) certificates are rung-M certificates, same gamma, same base
        fails = 0; tested = 0; certM = {T: gm for T, gm in cens[M]}
        for T, gm in cens[M + 1]:
            fullT = base_data(list(T) + roots, M, g, x, zj, mp)[0]
            for s in range(n):
                if s in T: continue
                T2 = T | {s}; tested += 1
                ok = certM.get(T2) == gm and rank_one(phase_points(list(T2) + roots, M, g, x, zj, mp)) and base_data(list(T2) + roots, M, g, x, zj, mp)[0] == fullT
                fails += not ok
        assert fails == 0, fails
        print(f"   transfer: all {tested} one-point extensions of the {len(cens[M+1])} rung-{M+1} certificates are rung-{M} certificates with the same gamma and base  [{time.time()-t0:.0f}s]")
    # (c) the j = 6 level-4 line: four types at rungs 4 and 5, same bad set
    M, roots, e, j = 4, [0, 1, 2], 1, 6; mp = 3; x = pow(g, 2, Q); zj = pow(g, 6, Q); pinval = pow(g, (j - 2) % n, Q)
    want = {4: (32, 309181, {"free": 5876, "pinned": 301008, "rot2 no coset": 2040, "rot2 one coset": 257}),
            5: (32, 82871, {"free": 613, "pinned": 82061, "rot2 no coset": 188, "rot2 one coset": 9})}
    bad = {}
    for a in (4, 5):
        (nb, nc), C = census(M, roots, e, j, a); types = Counter(); bad[a] = set()
        for T, gm in C:
            S = list(T) + roots; full, pairs, gfree, gpin, G0 = base_data(S, M, g, x, zj, mp); bad[a].add(gm)
            pin = (G0 == pinval)
            if len(full) == mp and gm == gfree: types["free"] += 1
            elif len(full) == mp - 1 and pin and gm == gpin: types["pinned"] += 1
            elif len(full) == 0 and pairs >= 6: types["rot2 no coset"] += 1
            elif len(full) == 1 and pairs == 5: types["rot2 one coset"] += 1
            else: types["other"] += 1
        assert (nb, nc) == want[a][:2] and dict(types) == want[a][2], (a, nb, nc, dict(types))
        print(f"level 4 j=6 rung {a}: #Bad {nb} certs {nc}; types {dict(types)}  [{time.time()-t0:.0f}s]")
    assert bad[4] == bad[5] and len(bad[4]) == 32
    print("   the bad set is the same 32 gammas at rungs 4 and 5")
    # (f) the gamma-collision structure on the j = 6 line (section 73.8): every collision is the pin or the twist reflection
    (nb4, nc4), C4 = census(M, roots, e, j, 4); (nb5, nc5), C5 = census(M, roots, e, j, 5); cert4 = {T: gm for T, gm in C4}
    def cp(S):
        cnt = Counter(S); full = frozenset(b for b in range(8) if all(cnt[(b + 8 * i) % n] >= 1 for i in range(M))); rest = Counter(cnt)
        for b in full:
            for i in range(M): rest[(b + 8 * i) % n] -= 1
        return full, frozenset(b for b in range(h) if rest[b] >= 1 and rest[b + h] >= 1)
    def ty(S):
        full, pairs = cp(S); G0 = 1
        for b in full: G0 = G0 * (-pow(g, M * b, Q)) % Q
        if len(full) == mp: return "free"
        if len(full) == mp - 1 and G0 == pinval: return "pinned"
        if len(full) == 0 and len(pairs) >= 6: return "rot2-0"
        if len(full) == 1 and len(pairs) == 5: return "rot2-1"
        return "other"
    def gamma_free(B):
        G = [1]
        for b in B: G = polymul(G, [(-pow(g, M * b, Q)) % Q, 1])
        return (-ev(G, x) * pow((G[0] + zj) % Q, Q - 2, Q)) % Q
    assert zj == pow(x, mp, Q), "the twist condition zeta^j = x^m' holds on the j = 6 line"
    assert all(gamma_free(B) == gamma_free(tuple((1 - b) % 8 for b in B)) for B in itertools.combinations(range(8), mp)), "gamma(B) = gamma(1 - B)"
    bases_by_gamma = defaultdict(set)
    for T, gm in C4:
        full, pairs = cp(list(T) + roots)
        if len(full) == mp: bases_by_gamma[gm].add(tuple(sorted(full)))
    six = [Bs for Bs in bases_by_gamma.values() if len(Bs) == 6]; two = [Bs for Bs in bases_by_gamma.values() if len(Bs) == 2]
    assert len(bases_by_gamma) == 20 and len(six) == 4 and len(two) == 16
    for Bs in six:
        core = frozenset.intersection(*[frozenset(B) for B in Bs]); G0 = 1
        for b in core: G0 = G0 * (-pow(g, M * b, Q)) % Q
        assert len(core) == 2 and G0 == pinval and {tuple(sorted(core | {c})) for c in range(8) if c not in core} == Bs
    for Bs in two:
        B1, B2 = sorted(Bs); assert tuple(sorted((1 - b) % 8 for b in B1)) == B2 and not (set(B1) & set(B2))
    print("   (f) 20 free gammas: 4 shared by the 6 completions of a pinned 2-coset base, 16 shared by a base and its reflection 1 - B through the folded point; zeta^j = x^m'")
    mixed = Counter(); badext = 0; core_miss = 0
    core4 = {}
    for T, gm in C4:
        full, pairs = cp(list(T) + roots); core4[gm] = core4[gm] & full if gm in core4 else full
    for T, gm in C5:
        exts = Counter()
        for s_ in range(n):
            if s_ in T: continue
            T2 = T | {s_}
            if cert4.get(T2) != gm: badext += 1; continue
            exts[ty(list(T2) + roots)] += 1
        if len(exts) > 1: mixed[(ty(list(T) + roots), tuple(sorted(exts)))] += 1
        if not core4[gm] <= cp(list(T) + roots)[0]: core_miss += 1
    assert badext == 0 and core_miss == 0 and dict(mixed) == {("pinned", ("free", "pinned")): 11988, ("rot2-0", ("rot2-0", "rot2-1")): 184}, (badext, core_miss, dict(mixed))
    assert Counter(len(v) for v in core4.values()) == {0: 28, 2: 4}
    print(f"   (f) every one-point extension of a rung-5 certificate is a rung-4 certificate for the same gamma; mixed-type extensions {dict(mixed)}; every rung-5 certificate contains its gamma's rung-4 coset core (4 pinned cores, 28 empty)  [{time.time()-t0:.0f}s]")
    # (e) the field: rung 2 of the level-2 line at two primes vs rung 4 of the level-4 line at two primes
    Q2 = 786433; g2 = ns.order_n_elt(n, Q2)
    r2 = census(2, [0], 1, 7, 2, dump=False)[0]; r2b = census(2, [0], 1, 7, 2, q=Q2, gg=g2, dump=False)[0]
    r4 = census(4, [0, 1, 2], 1, 3, 4, dump=False)[0]; r4b = census(4, [0, 1, 2], 1, 3, 4, q=Q2, gg=g2, dump=False)[0]
    cf2 = closed_form(2, [0], 2)
    assert r2[1] == 543512 and r2 != r2b and cf2 == (101530, 11440) and r4 == r4b == (56, 5876), (r2, r2b, cf2, r4, r4b)
    print(f"(e) level-2 line rung 2 (one minor): {r2} at q, {r2b} at q' -- differ by {abs(r2[1]-r2b[1])} certificates, {abs(r2[0]-r2b[0])} gammas; free stratum {cf2}")
    print(f"    level-4 line rung 4 (three minors): {r4} at q, {r4b} at q' -- identical  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
