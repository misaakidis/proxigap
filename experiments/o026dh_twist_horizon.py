#!/usr/bin/env python3
r"""O026dh -- THE ROW-PARITY TRICHOTOMY AND THE PINNED HORIZON OF THE TWIST STRATUM  [T] + [P].

Image note (notes/THE_IMAGE_AND_THE_INDUCTION_20260920.md) section 48.  Ground truth regenerated from ns1011's
exact engine (the structured one-hole line of ns1011 T2 / o026dg G32, and two variants).  Runtime ~40 s.

Setting (chain note section 0): n = 2^m, N = n/2, rung a = 3, t = N - 3, hole period M = 2, folded polygon n' = n/2,
m' = n' - N/2 - 1 = n/4 - 1.  Structured line: carrier x - zeta^r (one hole at r), folded syndromes
s^u_i = zeta^{e i} (evaluation at zeta^e) and s^w = e_0 + zeta^{m'} e_{m'}.  A certificate is a t-set T with
U_j + gamma W_j = 0 for the three window rows j = 0, 1, 2, where U_j = sum_k v_k sigma^u_{j+k}, W_j likewise,
v_k the locator coefficients (v_t = 1, v_0 = (-1)^t prod T).  gamma is a TWIST gamma iff none of its certificates
has T u {r} antipodally closed (G30 item 3 / section 40).

Claims (each an assert):
 (a) [T] ROW-PARITY TRICHOTOMY.  Every certificate has one of three row patterns: A = all rows live;
     B = only the odd row j = 1 lives (U_0 = U_2 = W_0 = W_2 = 0); C = only the even rows live (U_1 = W_1 = 0).
     (16,8,3): A 96, B 21, C 21.  (32,16,3): A 42324, B 5005, C 7981.
 (b) [T] B is exactly the antipodal family (T u {r} antipodally closed): 21 = C(7,2), 5005 = C(15,6) = C(h-1,(t+1)/2-1).
 (c) [P] THE HORIZON PIN.  sigma^w is supported on {0, 1, D-2, D-1} (D = n - N), so the odd row is
         W_1 = -zeta^r v_0 + zeta^{m'} v_t ;
     hence W_1 = 0  <=>  v_0 = zeta^{m'-r}  <=>  prod_{x in T} x = -zeta^{m'-r}  <=>  omega(T u {r}) = m' + n/2 = 3n/4 - 1,
     omega = sum of discrete logs mod n (the horizon / total position charge).  Checked: type C <=> pinned horizon,
     on both conductors, for evaluation exponents e = 1, 3 and holes r = 0, 1.
 (d) [T] EVERY TWIST CERTIFICATE IS OF TYPE C: 10/10 at (16,8,3), 5662/5662 at (32,16,3).  So the whole twist
     stratum sits on ONE horizon (11, resp. 23), while type-C certificates on layer-one gammas number 11 and 2319.
     The pinned value does not move with the evaluation point (e = 1, 3 both give 23 at n = 32) and moves with the
     hole exactly as m' - r + n/2 (r = 1 gives 22 and 10).
 (e) [T] The mirror family (T u {r} stable under i -> h+1-i, section 40.3) has horizon ((t+1)/2)(h+1) = 3n/4 - 1 too,
     but is a proper sub-stratum: all 10 twists at n = 16; 4340 of 5662 at n = 32.  The 1322 others all contain
     exactly four antipodal pairs; 910 of them have a residual mirror-symmetric about h+1, 412 do not.
 (f) [P]/[T] For t odd, the t-subsets of mu_n are exactly equidistributed over the horizon (section 201.3: only the
     trivial character survives): C(n,t)/n each, verified by enumeration at n = 16 and by a subset-sum DP at n = 32.
     So the pin costs the twist stratum a factor exactly 1/n against the plain count -- a linear constraint, not a census.
 (g) [X] The naive orbifold relation "twist-horizon vector = DFT of the antipodal-family horizon vector" is FALSE:
     the type-B horizon vector is supported on even horizons and nearly flat there (DFT at character orders > 2 at most
     3 and 35 against 21 and 5005), the type-C vector is a delta.  What survives of the orbifold reading is the sector decomposition (a) and the single charge (c).

Nothing here bounds the prize census; a = 3 and one structured line.  The prize is not proved.
"""
import sys, os, itertools, cmath, math
from math import comb
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ns1011_squeezed_window as ns

Q = 1179649

def line_and_certs(n, N, a, M, r, e):
    mp = n // M - N // M - 1; g = ns.order_n_elt(n, Q); Dp = mp + 1
    fW = [ns.add(x, ns.mulmono(n, y, mp)) for x, y in zip(ns.E(n, Dp, 0), ns.E(n, Dp, mp))]
    line = ns.exact_line(n, N, M, [r], ns.EV(n, M, Dp, e), fW)
    red = ns.reduce_line(line, g, Q)
    res, certs = ns.run(n, N, a, Q, [red], dump=True, g=g)
    return g, mp, red, res[0], [(frozenset(i for i in range(n) if mask >> i & 1), gm) for mask, gm in certs[0]]

def locator(T, g):
    v = [1]
    for i in T:
        x = pow(g, i, Q)
        v = [((v[k - 1] if k else 0) - x * (v[k] if k < len(v) else 0)) % Q for k in range(len(v) + 1)]
    return v

def analyse(n, N, a, r, e):
    M = 2; g, mp, (su, sw), (nbad, ncert), C = line_and_certs(n, N, a, M, r, e)
    h, t, D = n // 2, N - a, n - N
    # (c) support of sigma^w and the odd-row formula
    assert [l for l in range(D) if sw[l]] == [0, 1, D - 2, D - 1], "sigma^w support"
    assert sw[1] == (-pow(g, r, Q)) % Q and sw[D - 2] == pow(g, mp, Q), "sigma^w_1 = -zeta^r, sigma^w_{D-2} = zeta^{m'}"
    closed = lambda S: all((x + h) % n in S for x in S)
    byg = defaultdict(list)
    for T, gm in C: byg[gm].append(T)
    twg = {gm for gm, Ts in byg.items() if not any(closed(T | {r}) for T in Ts)}
    pinned = (mp - r + h) % n
    types = Counter(); tw_types = Counter(); hor_C = Counter(); hor_B = Counter(); hor_tw = Counter(); closedB = 0; C_on_L1 = 0
    for T, gm in C:
        v = locator(T, g)
        U = [sum(v[k] * su[j + k] for k in range(t + 1)) % Q for j in range(a)]
        W = [sum(v[k] * sw[j + k] for k in range(t + 1)) % Q for j in range(a)]
        assert all((U[j] + gm * W[j]) % Q == 0 for j in range(a))
        assert W[1] == (-pow(g, r, Q) * v[0] + pow(g, mp, Q)) % Q, "(c) W_1 = -zeta^r v_0 + zeta^{m'}"
        pat = (tuple(int(x != 0) for x in U), tuple(int(x != 0) for x in W))
        ty = {((1, 1, 1), (1, 1, 1)): 'A', ((0, 1, 0), (0, 1, 0)): 'B', ((1, 0, 1), (1, 0, 1)): 'C'}[pat]   # (a): KeyError = a fourth pattern
        types[ty] += 1
        om = sum(T) % n
        if ty == 'B': closedB += closed(T | {r}); hor_B[om] += 1
        if ty == 'C':
            assert om == pinned, "(c) type C has the pinned horizon"; hor_C[om] += 1
            if gm not in twg: C_on_L1 += 1
        else:
            assert om != pinned or ty == 'A', "(c) type B never sits on the pinned horizon (parity)"
        if gm in twg: tw_types[ty] += 1; hor_tw[om] += 1
    assert closedB == types['B'] == comb(h - 1, (t + 1) // 2 - 1), "(b) type B = antipodal family"
    assert set(tw_types) == {'C'}, "(d) every twist certificate is of type C"
    assert set(hor_tw) == {pinned} and len(hor_tw) == 1, "(d) one horizon"
    return dict(nbad=nbad, ncert=ncert, types=dict(types), n_tw=tw_types['C'], C_on_L1=C_on_L1, pinned=pinned,
                twist_gammas=len(twg), mp=mp, byg=byg, twg=twg, hor_B=hor_B, hor_C=hor_C, g=g)

def mirror_split(n, N, a, r, R):
    h = n // 2; c = h + 1
    closed = lambda S: all((x + h) % n in S for x in S)
    refl = lambda S, cc: all((cc - x) % n in S for x in S)
    tw = [T for gm in R['twg'] for T in R['byg'][gm]]
    mir = [T for T in tw if refl(T | {r}, c)]
    non = [T for T in tw if not refl(T | {r}, c)]
    ap = Counter(sum(1 for x in (T | {r}) if (x + h) % n in (T | {r})) // 2 for T in non)
    resid_mirror = sum(1 for T in non if refl((T | {r}) - frozenset(x for x in (T | {r}) if (x + h) % n in (T | {r})), c))
    return len(tw), len(mir), len(non), dict(ap), resid_mirror

def dft_orders(vec, n):
    out = defaultdict(float)
    for k in range(n):
        val = abs(sum(vec[w] * cmath.exp(-2j * math.pi * k * w / n) for w in range(n)))
        out[n // math.gcd(k, n)] = max(out[n // math.gcd(k, n)], val)
    return out

if __name__ == "__main__":
    R16 = analyse(16, 8, 3, 0, 1)
    assert (R16['nbad'], R16['ncert']) == (26, 138) and R16['types'] == {'A': 96, 'B': 21, 'C': 21}
    assert R16['twist_gammas'] == 10 and R16['n_tw'] == 10 and R16['C_on_L1'] == 11 and R16['pinned'] == 11
    print("(a,b,c,d) (16,8,3) hole 0 ev zeta^1: A 96, B 21 = C(7,2) antipodal, C 21 = 10 twist + 11; twist horizon 11 = m'+n/2 = 3+8")
    R32 = analyse(32, 16, 3, 0, 1)
    assert (R32['nbad'], R32['ncert']) == (6271, 55310) and R32['types'] == {'A': 42324, 'B': 5005, 'C': 7981}
    assert R32['twist_gammas'] == 4241 and R32['n_tw'] == 5662 and R32['C_on_L1'] == 2319 and R32['pinned'] == 23
    print("(a,b,c,d) (32,16,3) hole 0 ev zeta^1: A 42324, B 5005 = C(15,6) antipodal, C 7981 = 5662 twist + 2319; twist horizon 23 = 7+16")
    R32e = analyse(32, 16, 3, 0, 3)
    assert R32e['pinned'] == 23 and R32e['n_tw'] == 3209 and R32e['nbad'] == 4730
    R32r = analyse(32, 16, 3, 1, 1)
    assert R32r['pinned'] == 22 and R32r['n_tw'] == 5662 and (R32r['nbad'], R32r['ncert']) == (6271, 55310)
    print("(d) the pin ignores the evaluation point (ev zeta^3: still 23, 3209 twist certs) and follows the hole (hole 1: 22)")
    # (e) mirror sub-stratum
    assert mirror_split(16, 8, 3, 0, R16) == (10, 10, 0, {}, 0)
    m32 = mirror_split(32, 16, 3, 0, R32)
    assert m32 == (5662, 4340, 1322, {4: 1322}, 910), m32
    print("(e) mirror family about h+1: 10/10 at n=16; 4340/5662 at n=32, the other 1322 all carry four antipodal pairs (910 with a mirror residual)")
    # (f) horizon equidistribution of t-subsets, t odd
    n, t = 16, 5
    hist = Counter(sum(T) % n for T in itertools.combinations(range(n), t))
    assert set(hist.values()) == {comb(n, t) // n}, "(f) n=16"
    n, t = 32, 13
    dp = [defaultdict(int) for _ in range(t + 1)]; dp[0][0] = 1
    for i in range(n):
        for k in range(t - 1, -1, -1):
            for s, v in list(dp[k].items()): dp[k + 1][(s + i) % n] += v
    assert set(dp[t].values()) == {comb(n, t) // n}, "(f) n=32"
    print(f"(f) t odd: every horizon carries exactly C(n,t)/n subsets ({comb(16,5)//16} at n=16, {comb(32,13)//32} at n=32)")
    # (g) the naive orbifold S-relation fails
    for R, n in ((R16, 16), (R32, 32)):
        vB = [R['hor_B'].get(w, 0) for w in range(n)]; vC = [R['hor_C'].get(w, 0) for w in range(n)]
        oB = dft_orders(vB, n); oC = dft_orders(vC, n)
        hi = max(v for o, v in oB.items() if o > 2)
        assert all(w % 2 == 0 for w in R['hor_B']) and hi <= {16: 3.0, 32: 35.0}[n] + 1e-6, "(g) B: even horizons, nearly flat"
        assert all(abs(v - oC[1]) < 1e-6 for v in oC.values()), "(g) C: a delta, all orders equal"
    print("(g) [X] type-B horizon vector: even and nearly flat; type-C: a delta -- the twist sector is not the DFT of the antipodal sector")
    print("OK -- the prize is not proved")
