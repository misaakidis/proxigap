#!/usr/bin/env python3
r"""O026ec -- THE EMERGENT-SYMMETRY THEOREM FOR THE REMAINDER FORM, stated precisely, its proved sides checked directly and its
open side (the necessity = (O2Z) on the line) reduced to an exact stratum census with the defect bound read off   [P] + [T] + [C].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 69; core note THE_PHASE_MATRIX section 12.  Runtime ~2 min
(nine engine runs at n = 16, 32; two of them at a second prime).

SETTING.  n = 2^m, F any field containing mu_{2n}, level M = 2^k, folded point x = zeta^{e'}, e' = (M/2) e with e odd -- a HALF-POINT of the
horizon (x^2 in mu_{n/M}, x not in mu_{n/M}) -- twist zeta^j, deep-hole fibre Lambda = {u : u^M = x} (one mu_M-coset in mu_{2n}, disjoint
from the polygon: the deep holes are off the domain), and the stabiliser of Lambda in the dihedral group of the polygon
    Gamma_M(x) = {s -> omega s : omega in mu_M}  u  {s -> c/s : c^M = x^2}          (order 2M: deck group + the M lifts of the horizon reflection).
D = M(m'+1), S a multiset on mu_n with |S| = D - 2 (the hole-completed set T u R), P_S = prod (z - s) = sum_{i < D-1} P_i z^i, P_{D-1} := 0,
phases Q_q(y) = sum_i P_{q+Mi} y^i.  Two vectors in F^M and one scalar each:
    remainder  rho_x(S) = P_S mod (z^M - x) = (Q_q(x))_q,        rho'_x(S) = x Q_{M-1}(x);
    ends       eps_j(S) = (P_q + zeta^j P_{Mm'+q})_q,             eps'_j(S) = zeta^j P_{Mm'-1}.
DEFINITION.  (S, gamma), gamma in F^x, is a certificate of the line (x, j) at rung M+1 iff rho = -gamma eps and rho' = -gamma eps', not both
sides zero; i.e. the 2 x (M+1) matrix [rho, rho'; eps, eps'] has rank one.  Its M minors are elements of Z[zeta] (signed sums of
products of points of S).
STRATA.  Rot_M(S):  S = pi^{-1}(B) u K, B a subset of the horizon mu_{n/M} (so P_S = P_B(z^M) P_K(z)), with |K| = M-2 (FREE) or
|K| = 2M-2 and (P_B)_0 = zeta^{j-e'} (PINNED).   Ref_2(S), only at M = 2:  S = A u R, A = -A, R = -x/R setwise, R n -R = {},
|R| = 2 mod 4, and the pin omega(S) = m' + n/2.   Rot_{M'} for 2 <= M' | M: the same with M' in place of M (sub-period).

THEOREM (emergent symmetry for the remainder form).
 (i)  [P] Sufficiency.  S in Rot_M with G := P_B:  rho = G(x) P_K, eps = (G_0 + zeta^j G_{m'}) P_K, so (S, gamma) is a certificate with
        gamma = -G(x) / (G_0 + zeta^j G_{m'})   independent of K,   IFF G_0 + zeta^j G_{m'} != 0   (G(x) != 0 always: G has horizon
      roots and x is a half-point); when the denominator vanishes the ends side is zero, the remainder side is not, and S is a
      certificate for no gamma.  SELECTION RULES: G_0 = (-1)^{|B|} zeta^{M sum B} is a horizon point up to sign, so on the free stratum
      (G monic of degree m') the denominator can vanish only if j = 0 (mod M), and the pinned stratum exists only if j = e' = M/2 (mod M)
      (section 57.1): the two rules are exclusive, a line has an unconditional free stratum or a pinned one, never both obstructed.
      S in Ref_2: certificate with the sine-ratio gamma.
 (ii) [C] Necessity -- (O2Z) on the line.  If (S, gamma) is a certificate of (x, j) at rung M+1 then S in Rot_{M'} for some 2 <= M' | M,
      or M = 2 and S in Ref_2.  In words: the certificate equation, a rank condition invariant under Gamma_M(x), is satisfied by a
      locator of a subset of the polygon only if a nontrivial element of Gamma_M(x) stabilises the part of S that carries it.
 (iii)[P given ii] Field-freeness.  The certificate pairs (S, gamma) are the same over every F containing mu_n.
WHY THIS IS THE 281-A SHAPE.  A signed sum of 2-power roots of unity vanishes iff its coefficient function is antipodal (the
half-polygon is a Z-basis); applied to the M minors this is proved: each minor vanishes iff its signed multiset of products cancels
diameter by diameter.  The open content of (ii) is the lift from a symmetry of the PRODUCTS to a symmetry of the SET.  At an empty
defect the lift is section 99 (octave by octave); at the singularity M = n/4 it is section 62.  (ii) interpolates between the two.

CHECKS.
 (a) [T] (i) directly: sampled S in Rot_M free / pinned on three lines (M = 2, 4, 8) and all of Ref_2 on the rung-3 line are certificates
     with the closed-form gamma, read off Def. 4.3's rows; sampled sets with G_0 + zeta^j = 0 are absent from the engine's list.
 (b) [T] (ii) as an exact census at rung M+1 on seven lines: every certificate is Rot_M free, Rot_M pinned (pin holding), Rot_{M'}
     sub-period with |K_{M'}| <= 2M'-2, or Ref_2 -- nothing else:
       (32,16,3) M=2 j=7: 5005 free + 43785 pinned + 6520 Ref_2 = 55310;   (16,8,3): 21 + 105 + 12 = 138;
       (32,16,5) M=4 j=3: 613 free;  j=6: 613 free + 82061 pinned + 188 + 9 sub-period Rot_2 (|K_2| = 2, 0) = 82871;
       (32,16,9) M=8: 79 free;  (16,8,5) M=4 j=1: 3 free;  j=2: 3 free + 557 pinned;  (32,16,5) j=4 (j = 0 mod M): 565 free + 2
       sub-period Rot_2 (|K_2| = 0) = 567 -- the 613 free-stratum sets minus the 48 whose denominator G_0 + zeta^4 vanishes,
       enumerated exhaustively (the 'iff' of (i)).
     So the defect bound in clause (ii) is |K_{M'}| <= 2M'-2 at the sub-period level too.  The sub-period strata appear at j = 4, 6
     and not at j = 2, 3 (j = 2 from o026dq: 27225 + 613 exactly); their selection rule involves the period-2 base and is not written.
 (c) [T] Rung M+2 (|S| = D-3, one row more of z P mod (z^M - x)): pure rotation at some level M' | M, with the defect law shifted
     by one, |K_{M'}| = M'-3 mod M' and |K_{M'}| <= 2M'-3 (i.e. {1, 3} at M' = 2, {1, 5} at M' = 4):
       (32,16,4) M=2: 4284 with |K_2| = 1;  (32,16,6) M=4 j=3: 38 with |K_4| = 1;  j=6: 17818 = 38 (|K_4| = 1) + 17772 (|K_4| = 5)
       + 8 sub-period Rot_2 (six antipodal pairs and one point, |K_2| = 1);  (16,8,4) M=2: 16 with |K_2| = 1.
     No reflection stratum at rung M+2 (its residual would be a single point).  So the reflection mechanism is a rung-(M+1),
     M = 2 object and the rotation mechanism is the whole census one rung up, with the defect one point smaller.
 (d) [T] (iii): the inventories of (b) are identical at q = 1179649 and q = 268435649 for (32,16,3) and (32,16,5) j = 6.

Nothing here bounds anything at the prize parameters.  The prize is not proved.
"""
import sys, os, random, time, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns

def build_q(n, N, a, M, roots, e, j, q):
    D = n - N; Dp = D // M; mp = Dp - 1; g = ns.order_n_elt(n, q)
    fW = [ns.add(x, ns.mulmono(n, y, j)) for x, y in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    red = ns.reduce_line(ns.exact_line(n, N, M, roots, ns.EV(n, M, Dp, e), fW), g, q)
    res, certs = ns.run(n, N, a, q, [red], dump=True, g=g)
    return g, mp, red, res[0], [(frozenset(i for i in range(n) if m >> i & 1), gm) for m, gm in certs[0]]

def defects(S, n, M):
    """for each M' | M: (|K_{M'}| with multiplicity, the full-coset multiplicities)"""
    out = {}; Mp = M
    while Mp >= 2:
        step = n // Mp; full = {b: min(S[(b + step * i) % n] for i in range(Mp)) for b in range(step)}
        out[Mp] = (sum(S.values()) - Mp * sum(full.values()), full); Mp //= 2
    return out

def classify(S, n, M, ep, j, mp, g, q):
    d = defects(S, n, M); K, full = d[M]
    if K == M - 2: return 'free'
    if K == 2 * M - 2:
        G0 = 1
        for b, k in full.items():
            for _ in range(k): G0 = G0 * (-pow(g, M * b, q)) % q
        return 'pinned' if G0 == pow(g, (j - ep) % n, q) else 'pinned-NOPIN'
    Mp = M // 2
    while Mp >= 2:
        if d[Mp][0] <= 2 * Mp - 2: return f'sub{Mp}_{d[Mp][0]}'
        Mp //= 2
    if M == 2:
        h = n // 2; R = Counter()
        for s, k in S.items():
            m = min(k, S[(s + h) % n])
            if k - m: R[s] = k - m
        c = (ep + h) % n
        if all(R[(c - s) % n] == k for s, k in R.items()) and (sum(R.values()) // 2) % 2 == 1 and sum(s * k for s, k in S.items()) % n == (mp + h) % n: return 'ref'
    return 'OTHER'

def rows(v, su, sw, a, q):
    U = [sum(v[k] * su[i + k] for k in range(len(v))) % q for i in range(a)]
    W = [sum(v[k] * sw[i + k] for k in range(len(v))) % q for i in range(a)]
    return U, W

def poly_from_roots(idx, g, q):
    v = [1]
    for i in idx:
        x = pow(g, i, q); v = [((v[k - 1] if k else 0) - x * (v[k] if k < len(v) else 0)) % q for k in range(len(v) + 1)]
    return v

if __name__ == "__main__":
    t0 = time.time(); q = 1179649; rng = random.Random(69)
    # (b) + (d): the census at rung M+1
    want = {(32, 16, 3, 2, 1, 7): {'free': 5005, 'pinned': 43785, 'ref': 6520}, (16, 8, 3, 2, 1, 3): {'free': 21, 'pinned': 105, 'ref': 12},
            (32, 16, 5, 4, 1, 3): {'free': 613}, (32, 16, 5, 4, 1, 6): {'free': 613, 'pinned': 82061, 'sub2_2': 188, 'sub2_0': 9},
            (32, 16, 9, 8, 1, 1): {'free': 79}, (16, 8, 5, 4, 1, 1): {'free': 3}, (16, 8, 5, 4, 1, 2): {'free': 3, 'pinned': 557},
            (32, 16, 5, 4, 1, 4): {'free': 565, 'sub2_0': 2}}
    lines = {}
    for (n, N, a, M, e, j), w in want.items():
        roots = list(range(M - 1)); g, mp, red, (nbad, ncert), C = build_q(n, N, a, M, roots, e, j, q); ep = (M // 2) * e
        inv = Counter(classify(Counter(T) + Counter(roots), n, M, ep, j, mp, g, q) for T, gm in C)
        assert dict(inv) == w and sum(w.values()) == ncert and all(gm for T, gm in C), (n, N, a, M, j, dict(inv), ncert)
        lines[(n, N, a, M, e, j)] = (g, mp, red, C)
        print(f"(b) ({n},{N},{a}) M={M} e'={ep} j={j}: #Bad {nbad}, {ncert} certificates = {dict(inv)}; nothing outside the strata  [{time.time()-t0:.0f}s]")
    for (n, N, a, M, e, j) in ((32, 16, 3, 2, 1, 7), (32, 16, 5, 4, 1, 6)):
        roots = list(range(M - 1)); g2, mp, red, res2, C2 = build_q(n, N, a, M, roots, e, j, 268435649)
        inv2 = Counter(classify(Counter(T) + Counter(roots), n, M, (M // 2) * e, j, mp, g2, 268435649) for T, gm in C2)
        assert dict(inv2) == want[(n, N, a, M, e, j)] and {T for T, _ in C2} == {T for T, _ in lines[(n, N, a, M, e, j)][3]}
        print(f"(d) ({n},{N},{a}) j={j} at q = 268435649: identical certificate sets and inventory  [{time.time()-t0:.0f}s]")
    # (c) rung M+2
    def rot2(S, n, M):   # rung M+2: the level M' | M at which the defect obeys |K| = M'-3 (mod M'), |K| <= 2M'-3
        d = defects(S, n, M); Mp = M
        while Mp >= 2:
            if d[Mp][0] % Mp == (Mp - 3) % Mp and d[Mp][0] <= 2 * Mp - 3: return (Mp, d[Mp][0])
            Mp //= 2
        return 'OTHER'
    for (n, N, a, M, e, j, wK) in ((32, 16, 4, 2, 1, 7, {(2, 1): 4284}), (32, 16, 6, 4, 1, 3, {(4, 1): 38}), (32, 16, 6, 4, 1, 6, {(4, 1): 38, (4, 5): 17772, (2, 1): 8}), (16, 8, 4, 2, 1, 3, {(2, 1): 16})):
        roots = list(range(M - 1)); g, mp, red, (nbad, ncert), C = build_q(n, N, a, M, roots, e, j, q)
        inv = Counter(rot2(Counter(T) + Counter(roots), n, M) for T, gm in C)
        assert dict(inv) == wK and sum(wK.values()) == ncert, (n, N, a, M, j, dict(inv), ncert)
        print(f"(c) ({n},{N},{a}) M={M} j={j}: {ncert} certificates, (level, |K|) inventory {dict(inv)} -- pure rotation, defect = -3 mod level  [{time.time()-t0:.0f}s]")
    # (a) sufficiency, directly from Def. 4.3 on sampled sets: modes free / pinned / free with G_0 + zeta^j = 0 (denominator 0);
    #     every sampled set is built around the carrier holes.  x is a half-point of the horizon, so G(x) = 0 never occurs.
    for (n, N, a, M, e, j) in ((32, 16, 3, 2, 1, 7), (32, 16, 5, 4, 1, 6), (32, 16, 9, 8, 1, 1)):
        g, mp, (su, sw), C = lines[(n, N, a, M, e, j)]; roots = set(range(M - 1)); D = n - N; step = n // M; ep = (M // 2) * e
        x = pow(g, ep, q); zj = pow(g, j, q); certs = dict(C); t = N - a; cnt = Counter()
        for trial in range(4000):
            mode = ('free', 'pinned', 'deg_den')[trial % 3]; sizeB = mp - (mode == 'pinned'); sizeK = 2 * M - 2 if mode == 'pinned' else M - 2
            if mode == 'deg_den' and j % M: continue      # denominator zero needs zeta^j = -+ horizon point, i.e. j = 0 (mod M)
            hb = rng.sample(sorted({r % step for r in roots}), rng.randint(0, min(sizeB, len({r % step for r in roots}))))   # holes covered by cosets
            B = set(hb)
            while len(B) < sizeB: B.add(rng.randrange(step))
            if len(B) > sizeB: continue
            cos = {(b + step * i) % n for b in B for i in range(M)}; rest = roots - cos
            if len(rest) > sizeK: continue
            K = set(rest); pool = sorted(set(range(n)) - cos - K)
            K |= set(rng.sample(pool, sizeK - len(K))); S = cos | K
            G = poly_from_roots([M * b for b in B], g, q)          # P_B(y), y = z^M: roots b^M = zeta^{M b}
            Gx = sum(c * pow(x, i, q) for i, c in enumerate(G)) % q; den = (G[0] + zj * (G[mp] if len(G) > mp else 0)) % q
            if mode == 'pinned' and G[0] != pow(g, (j - ep) % n, q): continue
            if mode == 'deg_den' and den: continue
            T = sorted(S - roots); assert len(T) == t and roots <= S
            U, W = rows(poly_from_roots(T, g, q), su, sw, a, q)
            assert Gx, "x is a half-point of the horizon: G(x) != 0"
            if den:
                gm = (-Gx * pow(den, q - 2, q)) % q
                assert all((U[i] + gm * W[i]) % q == 0 for i in range(a)) and certs.get(frozenset(T)) == gm, "(a) closed-form gamma"
            else:
                assert not any(W) and any(U) and frozenset(T) not in certs, "(a) degenerate denominator"
            cnt[mode] += 1
        assert cnt['free'] >= 100 and (cnt['pinned'] >= 20 or (j - ep) % M) and not cnt['deg_den'], (n, M, dict(cnt))
        print(f"(a) ({n},{N},{a}) M={M}: sampled Rot_M sets by mode {dict(cnt)} -- free/pinned are certificates with gamma = -G(x)/(G_0 + zeta^j G_m'), the degenerate-denominator ones are not  [{time.time()-t0:.0f}s]")
    # (a) the 'iff' of (i) exhaustively on (32,16,5) with j = 4 = 0 (mod M): every free-stratum set, its denominator, and its membership
    n, N, a, M, e, j = 32, 16, 5, 4, 1, 4; g, mp, (su, sw), C = lines[(n, N, a, M, e, j)]; roots = {0, 1, 2}; step = 8; ep = 2
    x = pow(g, ep, q); zj = pow(g, j, q); certs = dict(C); nz = z = 0; seen = set()
    for B in itertools.combinations(range(step), mp):
        cos = {(b + step * i) % n for b in B for i in range(M)}; rest = roots - cos
        if len(rest) > M - 2: continue
        pool = sorted((set(range(n)) - cos - rest) | roots)          # a hole may appear a second time (then it lies in T)
        for K2 in itertools.combinations(pool, M - 2 - len(rest)):
            S = Counter(cos) + Counter(rest) + Counter(K2); T = S - Counter(roots)
            if max(T.values()) > 1: continue
            T = frozenset(T)
            if T in seen: continue
            seen.add(T); G = poly_from_roots([M * b for b in B], g, q)
            Gx = sum(c * pow(x, i, q) for i, c in enumerate(G)) % q; den = (G[0] + zj) % q; U, W = rows(poly_from_roots(sorted(T), g, q), su, sw, a, q)
            if den: nz += 1; assert certs.get(T) == (-Gx * pow(den, q - 2, q)) % q
            else: z += 1; assert not any(W) and any(U) and T not in certs
    assert (nz, z) == (565, 48) and nz == len(certs) - 2, (nz, z)
    print(f"(a) (32,16,5) j=4: {nz + z} free-stratum sets = {nz} certificates (denominator nonzero, closed-form gamma) + {z} with G_0 + zeta^4 = 0, none a certificate  [{time.time()-t0:.0f}s]")
    # (a) Ref_2 on the rung-3 line: build the family and check every member against Def. 4.3
    n, N, a, M, e, j = 32, 16, 3, 2, 1, 7; g, mp, (su, sw), C = lines[(n, N, a, M, e, j)]; h = 16; c = (e + h) % n; certs = dict(C); t = N - a
    pairs_c = list({frozenset({i, (c - i) % n}) for i in range(n)}); anti = [frozenset({b, b + h}) for b in range(h)]; n_ref = 0
    for p in (3, 5, 7):
        for ch in itertools.combinations(pairs_c, p):
            R = frozenset().union(*ch)
            if any((s + h) % n in R for s in R): continue
            for blk in itertools.combinations([A for A in anti if not (A & R)], 7 - p):
                S = R.union(*blk)
                if 0 not in S or sum(S) % n != (mp + h) % n: continue
                T = sorted(S - {0}); U, W = rows(poly_from_roots(T, g, q), su, sw, a, q); gm = certs.get(frozenset(T))
                assert gm and all((U[i] + gm * W[i]) % q == 0 for i in range(a)), "(a) Ref_2"
                n_ref += 1
    assert n_ref == 5992
    print(f"(a) Ref_2 on (32,16,3): all {n_ref} sets of the dihedral stratum are certificates (Def. 4.3 directly)  [{time.time()-t0:.0f}s]")
    print("OK -- the prize is not proved")
