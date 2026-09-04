"""O026ar -- THE BARE-PAIR ANTIPODAL BRANCH IN CLOSED FORM: a linear kernel, preimages of circles, and the same carry as the deep branch.

SETTING.  h = 2n, v = v(e1(S)) = 2^J < n, g = v/2, M = h/g.  Under the decomposition of §42 (core = law pair {r, r+d},
v2(d) = J, fibres P = Pbar u (Pbar + n) with v(pbar) >= n - v) write pbar = w^{n-v} q, q in R_v = R_n/(w^v).
LINEAR KERNEL [P].  sigma3(w^{n-v}) = w^{n-v} (since (1+w+w^2)^{n-v} = 1 mod w^v) and pbar^3 = 0, so the carry equation
c(pbar) = x^{2r+d} pbar + x^r F(pbar)/w^{n-v} of §42 reads, with r = 0 and x^d = 1 in R_v,
        sigma3(q) = q + q^2      in R_v,   i.e.  q in Q_v := ker(sigma3 + 1 + F)  -- an F2-SUBSPACE of R_v.
STRUCTURE [P for the inclusion; M for equality, v <= 128; the equality reduces to Lemma L of §46 with the extra term W'delta^3].
        Q_v = W_v . R_{v/2}^{sigma3},   W_v = 1 + x^{v/2},   dim Q_v = #orbits(Z/(v/2)) (= 2 log2 v - 3 for v >= 8),
so pbar = w^{n-v} W_v delta = e1(vZ/n) e1(D u (D + v/2)) and  Pbar = the FULL PREIMAGE in Z/n of a <3>-invariant U c Z/g:
        S = pi^{-1}(U) u {r, r+d},   pi : Z/h -> Z/g,   0 not in U.
This reproduces the census pair-core members at h = 32 (160) and §42's enumeration at 64 (256 + 384 + 960).
THE ESCAPE [P, h >= 64].  For the base lift, the escape digits are m_k/2 + eta_k (§38) with m_k from the 16-fold multiset
(m = 0 here: multiplicities h/16 = 0 mod 4 kill every binomial) and eta = W-component of e3(s(S)) in R_2h.  With q = x^g,
E_k = e_k({0, g, ..., (M-1)g}) = q^{C(k,2)} [M,k]_q = w^{g(M - 2^{v2 k})} . unit  (q-binomial, cyclotomic factors are units),
        e3(s(S)) = E3 sigma3(u) + (1 + x^d)(E2 F(u) + E1^2 e2(U)) + x^d E1 u + E1 E2 (u F(u) + sigma3 u) + E1^3 e3(U),   u = e1(U),
and modulo (w^{h+8}) only E3 sigma3(u), (1+x^d) E2 F(u), x^d E1 u survive.  The wrap functional lambda(a) = #{monomials of a
in [M, 2M)} on F2[q]/(q^{2M}-1) gives  lambda(q^c E1) = c,  lambda(q^c E3) = [c even]  (E3 = q^3 E1 R, R = 1 + q + q^3 mod 1+q^4),
and for g >= 8 the fold to R_8 sends q to 1, so
        eta = fold8(F(u)) + sum_{u in U} x^{3u mod 8} [floor(3u/g) != 1] = u8^2 + sigma3(u8) + beta1   =  GAMMA(U)  of §46,
THE SAME LINEAR MAP AS THE DEEP-BRANCH CARRY; for g = 4, 2 the refined parities (even/odd wrapped exponent) give the finite
corrections written below.  Im L mod w^6 c V6 = <w^2+w^3, w^4> for J >= 3 (e2(S) = x^d = 1 mod w^v, e1(S) = 0 mod w^v).
BORN BOUND [P, h >= 64]: every mixed bare-pair member has d* <= 5 (mixed <=> U has an odd element <=> (a+, a-) != 0, and
(eta_1, eta_5) = (a+ + a-, a-) for g >= 16 by §46; finite tables for g = 8, 4, 2).
Run: python3 experiments/o026ar_bare_pair_branch.py [256]   (~3 min; with 256 about 10 min)"""
import sys, os, itertools, time, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, c, dig, digs, wpow
from o026_radial_escape import dstar, lead_basis, reduce_t, phase_shadows
from collections import Counter
from math import comb
random.seed(47)
def orbits_of(n):
    seen = set(); out = []
    for j in range(n):
        if j in seen: continue
        O = []; k = j
        while k not in seen: seen.add(k); O.append(k); k = 3 * k % n
        out.append(tuple(sorted(O)))
    return out
def ek(S, k, n):
    r = 0
    for cc in itertools.combinations(S, k): r ^= 1 << (sum(cc) % n)
    return r
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n)
def esym(S, R):
    E = [1, 0, 0, 0]
    for t in S:
        xt = 1 << (t % R)
        E = [E[0], E[1] ^ pmul(xt, E[0], R), E[2] ^ pmul(xt, E[1], R), E[3] ^ pmul(xt, E[2], R)]
    return E[1], E[2], E[3]
def kernel_lin(cols, v):
    basis = {}; ker = []
    for j in range(v):
        x = cols[j]; comb_ = 1 << j
        while x:
            d = (x & -x).bit_length() - 1
            if d in basis: x ^= basis[d][0]; comb_ ^= basis[d][1]
            else: basis[d] = (x, comb_); break
        if x == 0: ker.append(comb_)
    return ker
def span(B):
    S = {0}
    for b in B: S |= {s ^ b for s in S}
    return S
# ================================================================ A. the linear kernel Q_v and its structure
Q = {}
for v in (4, 8, 16, 32, 64, 128):
    cols = [(1 << (3 * j % v)) ^ (1 << j) ^ (1 << (2 * j % v)) for j in range(v)]
    K = kernel_lin(cols, v); Q[v] = span(K)
    half = v // 2; Wv = 1 ^ (1 << half); orbs = orbits_of(half)
    pred = span([pmul(Wv, sum(1 << j for j in O), v) for O in orbs])
    assert Q[v] == pred and len(K) == len(orbs), (v, len(K), len(orbs))
    # the fold Q_v -> Q_{v/2} is zero (the reduction of the equality to Lemma L of §46)
    assert all((q & ((1 << half) - 1)) ^ (q >> half) == 0 for q in Q[v])
print("Q_v = ker(sigma3 + 1 + F) on R_v equals W_v . R_{v/2}^{sigma3}, dim = #orbits(Z/(v/2)), fold to R_{v/2} zero: v = 4..128")
# sigma3(w^{n-v}) = w^{n-v}
for n in (16, 32, 64, 128):
    for J in range(2, n.bit_length() - 1):
        v = 1 << J; assert sig(wpow(n - v, n), 3, n) == wpow(n - v, n)
print("sigma3(w^(n-v)) = w^(n-v) in R_n for every v = 2^J < n/2 (n = 16..128)")
# ================================================================ B. the members: preimages of circles plus a law pair
def members(h):
    n = h // 2; out = {}
    for J in range(2, n.bit_length() - 1):
        v = 1 << J; g = v // 2; orbs = orbits_of(g)
        for a in range(1, 1 << len(orbs)):
            U = sorted(j for i, O in enumerate(orbs) if a >> i & 1 for j in O)
            if 0 in U: continue
            pre = [t for t in range(h) if t % g in U]
            for d in range(v, h, 2 * v):
                S0 = pre + [0, d]
                for r in range(h):
                    out[tuple(sorted((t + r) % h for t in S0))] = (J, tuple(orbs[i] for i in range(len(orbs)) if a >> i & 1))
    return out
m32 = set(phase_shadows(32)); mem32 = members(32)
pair32 = {S for S in m32 if vw(ek(S, 1, 32), 32) < 16 and len([t for t in S if (t + 16) % 32 not in S]) == 2}
assert set(mem32) == pair32 and all(ek(S, 3, 32) == 0 for S in mem32)
mem64 = members(64); byJ = Counter(J for J, U in mem64.values())
assert all(ek(S, 3, 64) == 0 for S in mem64) and byJ == {2: 256, 3: 384, 4: 960}, byJ
print(f"h=32: the {len(mem32)} preimage-plus-pair sets are exactly the census pair-core members; h=64: {len(mem64)} members, by J {dict(byJ)} (= §42's enumeration), all phase")
# ================================================================ C. q-binomial valuations and the wrap functional
def lam(a, M): return sum(a >> j & 1 for j in range(M, 2 * M)) % 2
def lam_par(a, M, par): return sum(a >> j & 1 for j in range(M, 2 * M) if j % 2 == par) % 2
for M in (8, 16, 32, 64):
    R2 = 2 * M; H = list(range(M))
    E1, E2, E3 = esym(H, R2)                                     # e_k of {0..M-1} in F2[q]/(q^2M - 1)
    for k, E in ((1, E1), (2, E2), (3, E3)):
        assert vw(E, R2) == M - (1 << ((k & -k).bit_length() - 1)), (M, k)
    for cc in range(0, 2 * M):
        assert lam(pmul(1 << cc, E1, R2), M) == cc % 2
        if cc <= 5: assert lam(pmul(1 << cc, E3, R2), M) == (1 - cc % 2), (M, cc)
    assert [lam_par(pmul(1 << cc, E3, R2), M, 0) for cc in range(3)] == [1, 1, 0]
    assert [lam_par(pmul(1 << cc, E3, R2), M, 1) for cc in range(3)] == [0, 1, 1]
    # E3 = q^3 E1 R with R = 1 + q + q^3 mod (1 + q^4)
    Rm = 0
    for j in range(M - 1): Rm ^= 1 << j
    S2 = 0
    for j in range(M // 2 - 1): S2 ^= 1 << (2 * j)
    inv3 = 1 ^ (1 << 2) ^ (1 << 3)                                # (1+q+q^2)^{-1} mod (1+q^4)
    Rfull = pmul(pmul(Rm, S2, R2), pmul(1 << 3, E1, R2), R2)      # q^3 E1 (sum) (sum)^2 ; then E3 (1+q+q^2) should equal this
    assert pmul(E3, 1 ^ (1 << 1) ^ (1 << 2), R2) == Rfull, M
print("E_k = w^(g(M - 2^v2(k))) . unit; lambda(q^c E1) = c, lambda(q^c E3) = [c even], even/odd wrap parities (1,1,0)/(0,1,1); E3 (1+q+q^2) = q^3 E1 (sum_{j<M-1} q^j)(sum_{j<M/2-1} q^j)^2: M = 8..64")
# ================================================================ D. the escape: m = 0, eta in closed form, born bound
def fold8(u, n):
    r = 0
    for j in range(n):
        if u >> j & 1: r ^= 1 << (j % 8)
    return r
def M_digits(S):
    mult = Counter(t % 16 for t in S); coef = [0] * 16; keys = sorted(mult)
    for j, k, l in itertools.combinations(keys, 3): coef[(j + k + l) % 16] += mult[j] * mult[k] * mult[l]
    for j in keys:
        for k in keys:
            if j != k: coef[(2 * j + k) % 16] += comb(mult[j], 2) * mult[k]
        coef[(3 * j) % 16] += comb(mult[j], 3)
    D = []
    for k in range(8):
        m = sum(coef[e] * comb(e, k) for e in range(16)) % 4; assert m % 2 == 0; D.append((m // 2) % 2)
    return sum(b << k for k, b in enumerate(D))
def eta_closed(U, g):
    """eta mod w^8 in closed form: fold8(F(u)) + sum_u x^{3u mod 8} phi_g(floor(3u/g)) + [g <= 4] w^4 u8"""
    u8 = 0
    for u in U: u8 ^= 1 << (u % 8)
    r = pmul(u8, u8, 8)
    x4 = 1 << 4; w4 = 1 ^ x4
    if g >= 8: phi = {0: 1, 1: 0, 2: 1}
    elif g == 4: phi = {0: 1, 1: w4, 2: x4}
    else: phi = None
    for u in U:
        cc, i = divmod(3 * u, g)
        if phi is not None: r ^= pmul(1 << ((3 * u) % 8), phi[cc], 8)
    if g <= 4: r ^= pmul(w4, u8, 8)
    return r
V6 = {0, 0b1100, 0b10000, 0b11100}
hs = [64, 128] + ([256] if '256' in sys.argv else [])
for h in hs:
    n = h // 2; t0 = time.time(); spec = Counter(); checked = 0
    for J in range(2, n.bit_length() - 1):
        v = 1 << J; g = v // 2; orbs = orbits_of(g)
        plus = [i for i, O in enumerate(orbs) if O[0] % 8 in (1, 3)]; minus = [i for i, O in enumerate(orbs) if O[0] % 8 in (5, 7)]
        for a in range(1, 1 << len(orbs)):
            U = sorted(j for i, O in enumerate(orbs) if a >> i & 1 for j in O)
            if 0 in U: continue
            pre = [t for t in range(h) if t % g in U]; d = v; S = sorted(pre + [0, d])
            assert M_digits(S) == 0
            e1, e2, e3 = esym(S, 2 * h); eta = e3 >> h; eta8 = digs(eta, h, 8)
            if g >= 4: assert eta8 == digs(eta_closed(U, g), 8, 8), (h, J, U, eta8)
            e1h, e2h, e3h = esym(S, h)
            assert vw(e1h, h) == v and vw(e2h ^ (1 << d), h) >= v
            cols = [digs(pmul(e2h, 1 << t, h) ^ pmul(e1h, 1 << (2 * t % h), h) ^ (1 << (3 * t % h)), h, 8) for t in S]
            if J >= 3: assert span(lead_basis([cc & 63 for cc in cols]).values()) <= V6
            B = lead_basis(cols); dd = reduce_t(eta8, B); d3 = 8 if dd is None else dd
            if h <= 128:
                ds = dstar(S, h)[0]; assert min(ds, 8) == d3, (h, J, U, ds, d3)
            mixed = any(u % 2 for u in U)
            ap, am = any(a >> i & 1 for i in plus), any(a >> i & 1 for i in minus)
            assert mixed == (ap or am)
            if mixed:
                assert (eta8 & 63) not in V6 and d3 <= 5, (h, J, U, eta8, d3)
                if g >= 16: assert (eta8 >> 1 & 1, eta8 >> 5 & 1) == ((ap + am) % 2, int(am))
                spec[(J, d3)] += 1
            checked += 1
    print(f"h={h}: {checked} (J, U) classes: m = 0, eta mod w^8 = closed form (g >= 4), three-term d* = dstar (h <= 128), Im L mod w^6 in V6 (J >= 3), "
          f"every mixed class has eta mod w^6 outside V6; mixed spectrum by (J, d*): {dict(sorted(spec.items()))};  {time.time()-t0:.0f}s")
print("all assertions passed")
