"""O026 §57 -- THE ODD/EVEN SPLIT OF THE LIFT OPERATOR: the E-unit dichotomy, the pair
equations of the halves, the valuation-parity law, and the 8-local leads.

Objects (SAFETY.md 1.5, O026 §9/§20/§56).  S ⊆ Z/h a phase shadow (e3(S) = 0 in R_h),
halves A = S_even/2, B = (S_odd-1)/2 ⊆ Z/n, n = h/2, a = e1(A), b = e1(B) in R_n (variable
y = x^2, uniformiser W = 1+y), alpha = v'(a), beta = v'(b).  The sign-word (kill) operator is
    L(eps) = e2 eps + e1 eps^2 + s3(eps) = E eps + (1+s3) eps + e1 F(eps),   E := 1 + e2(S),
and Newton gives e3 = e1 E + (1+s3)e1 + e1^3, so L(e1) = e3 = 0.

WHAT THIS HARNESS ASSERTS
 (1) MASS LAW [P]: a nonempty phase member has |S| = 1 or 2 mod 4.  (|S| = 3: C(N,3) odd.
     |S| = 0: E is a unit, v((1+s3)e1 + e1^3) > v(e1), so v(e3) = v(e1) < inf unless e1 = 0,
     i.e. S empty.)  Checked on the full censuses h = 8, 16, 32 and on the 8-local multisets
     (there: |S| = 0 mod 4 forces e1 = 0 mod w^8).
 (2) THE PAIR EQUATIONS [P]: e3(S) = 0  <=>  (i) e3(A) = y a e2(B),  (ii) e2(A) b = y e3(B)
     in R_n; with Newton these read  c(a) = a E~,  y c(b) = b E~,  E~ := e2(A) + y e2(B),
     c(u) = u^3 + s3(u).  Consequences: b c(a) = y a c(b) (the proportionality of §39/§51);
     a mixed member has |A| = |B| mod 2 (one unit half is impossible by valuations), hence
     |S| = 2 mod 4 and v(E) >= 1; for even halves E~ is a unit, so exactly one half has mass
     2 mod 4.  Checked on every mixed member of the h = 32 census and the h = 64 families.
 (3) VALUATION-PARITY LAW [P]: even halves with n - alpha - beta >= 2 have alpha + beta odd
     (E~ = 1 + alpha W = 1 + (beta+1) W mod W^2 after cancelling W^{alpha+beta}).  Measured:
     alpha + beta is odd for every mixed member at h = 32, 64, the deep ones included.
     The cancelled identity to six digits (n = 16) admits unit solutions only for
     (alpha, beta) in {(1, even), (even, 1)}; its solution counts mod W^k grow x2, x4, x2, x4
     (a constraint at every even digit, none at odd digits); (6,1), (10,1), (1,6) die at
     digit 7 [finite].
 (4) THE LEADS LAW MOD w^6 ON THE SHALLOW STRATUM [P]: for even halves with min(alpha,beta)=1
     and n - alpha - beta >= 3:  E_1 = E_3 = 0, E_2 = [alpha = 1], a_2 = 1, a_3 = [beta = 1],
     E_4 + E_5 = E~_2, and E~ mod W^3 from the pair equations gives
       alpha = 1:  Im L mod w^6 = < w^2 + (E_4+1) w^5,  w^4 + w^5 >,
       beta  = 1:  Im L mod w^6 = < w^2 + w^3 + (E_4+1) w^5,  w^4 >,
     leads (2, 4) in both cases.  Asserted digit by digit on the census.
 (5) 8-LOCALITY [P] AND ITS LIMIT [finite]: Im L mod w^8 is a function of the multiset
     S mod 8 with multiplicities mod 4 (digit k of f is #{s : k subset s} mod 2).  Over all
     4^8 local vectors with e3 = 0 in R_8, mixed, |S| = 2 mod 4, v(e1) even: about half give
     leads (2,4,6) and half (2,4,6,7); every local vector realised by a member at h = 32, 64
     gives (2,4,6).  The leads law mod w^8 is therefore a tower property, not level-local.
Run: python3 experiments/o026ax_split_operator.py        (~1 minute)
"""
import os, sys, itertools
from collections import Counter, defaultdict
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, lead_basis, system, reduce_t
from o026ai_kernel_census import pmul, sig, dig, digs

def ek(X, k, n):
    r = 0
    for cc in itertools.combinations(X, k): r ^= 1 << (sum(cc) % n)
    return r
def vw(u, n):
    if not u: return 99
    D = dig(u, n); return next(i for i in range(n) if D[i])
def wpow(j, n):
    r = 1
    for _ in range(j): r = pmul(r, 0b11, n)
    return r
def cmap(u, n): return pmul(pmul(u, u, n), u, n) ^ sig(u, 3, n)
def Lop(e1, e2, n): return lambda e: pmul(e2, e, n) ^ pmul(e1, pmul(e, e, n), n) ^ sig(e, 3, n)
def mixed(S): return any(s % 2 for s in S) and any(s % 2 == 0 for s in S)

# ------------------------------------------------------------------ (1) mass law
def poly_from_counts(nv):
    e1 = e2 = e3 = 0
    for r in range(8):
        if nv[r] % 2: e1 ^= 1 << r
        if comb(nv[r], 2) % 2: e2 ^= 1 << (2 * r % 8)
        if comb(nv[r], 3) % 2: e3 ^= 1 << (3 * r % 8)
    for r, s in itertools.combinations(range(8), 2):
        if nv[r] * nv[s] % 2: e2 ^= 1 << ((r + s) % 8)
        if (comb(nv[r], 2) * nv[s]) % 2: e3 ^= 1 << ((2 * r + s) % 8)
        if (comb(nv[s], 2) * nv[r]) % 2: e3 ^= 1 << ((2 * s + r) % 8)
    for r, s, u in itertools.combinations(range(8), 3):
        if nv[r] * nv[s] * nv[u] % 2: e3 ^= 1 << ((r + s + u) % 8)
    return e1, e2, e3

mass = Counter()
census = {h: phase_shadows(h) for h in (8, 16, 32)}
for h, pool in census.items():
    for S in pool: mass[(h, len(S) % 4)] += 1
assert all(m in (1, 2) for (_, m) in mass), mass
print("(1) mass law: |S| mod 4 on the censuses:", dict(sorted(mass.items())))
local = {}
for nv in itertools.product(range(4), repeat=8):
    e1, e2, e3 = poly_from_counts(nv)
    if e3 == 0: local[nv] = (e1, e2)
assert all(e1 == 0 for nv, (e1, e2) in local.items() if sum(nv) % 4 == 0)
assert not any(sum(nv) % 4 == 3 for nv in local)
print(f"    8-local: {len(local)} e3-vanishing multiplicity vectors; |S| = 0 mod 4 forces e1 = 0 mod w^8, |S| = 3 absent")

# ------------------------------------------------------------------ (2)+(3)+(4) the halves
m32 = census[32]; fam = families64(m32); pool64 = sorted({tuple(S) for F in fam.values() for S in F})
val = Counter(); leads6 = Counter(); parity_ok = 0; shallow = 0
for h, pool in ((32, m32), (64, pool64)):
    n = h // 2; y = 0b10
    for S in pool:
        if not mixed(S): continue
        A = [s // 2 for s in S if s % 2 == 0]; B = [s // 2 for s in S if s % 2]
        a, b = ek(A, 1, n), ek(B, 1, n); al, be = vw(a, n), vw(b, n)
        assert len(A) % 2 == len(B) % 2 and len(S) % 4 == 2
        Et = ek(A, 2, n) ^ pmul(y, ek(B, 2, n), n)
        assert ek(A, 3, n) == pmul(pmul(y, a, n), ek(B, 2, n), n)          # (i)
        assert pmul(ek(A, 2, n), b, n) == pmul(y, ek(B, 3, n), n)          # (ii)
        assert cmap(a, n) == pmul(a, Et, n) and pmul(y, cmap(b, n), n) == pmul(b, Et, n)
        dE = dig(Et, n)
        assert dE[0] == 1 and (len(A) % 4 == 2) != (len(B) % 4 == 2)
        assert (al + be) % 2 == 1; parity_ok += 1
        val[(h, al, be)] += 1
        e1, e2 = ek(S, 1, h), ek(S, 2, h); E = dig(e2 ^ 1, h); ad = dig(e1, h); L = Lop(e1, e2, h)
        B6 = lead_basis([digs(L(1 << j), h, 6) for j in range(h)])
        leads6[tuple(sorted(B6))] += 1
        if n - al - be >= 3:
            shallow += 1
            assert min(al, be) == 1 and dE[1] == al % 2 == (be + 1) % 2
            assert E[1] == 0 and E[3] == 0 and E[2] == (al == 1) and ad[2] == 1 and ad[3] == (be == 1)
            assert (E[4] + E[5]) % 2 == dE[2]
            Lw, Lw2 = digs(L(wpow(1, h)), h, 6), digs(L(wpow(2, h)), h, 6)
            E4 = E[4]
            if al == 1:
                pred = {sum(c << i for i, c in enumerate([0, 0, 1, 0, 0, (E4 + 1) % 2])), 0b110000}
                da = dig(a, n); assert dE[2] == da[2]
            else:
                pred = {sum(c << i for i, c in enumerate([0, 0, 1, 1, 0, (E4 + 1) % 2])), 0b10000}
                db = dig(b, n); assert dE[2] == (1 + db[2]) % 2
            span = {0}
            for v in B6.values(): span |= {s ^ v for s in span}
            assert span == {0} | pred | {p ^ q for p in pred for q in pred if p != q}, (S, B6, pred)
assert set(leads6) == {(2, 4)}
print(f"(2) pair equations, E~ unit, halves of equal parity, |S| = 2 mod 4: {parity_ok} mixed members (32 census + 64 families)")
print(f"(3) alpha + beta odd on all {parity_ok}; (h, alpha, beta) spectrum:", dict(sorted(val.items())))
print(f"(4) leads mod w^6 = (2,4) on all; explicit 2-dim image verified on {shallow} shallow members (min(alpha,beta) = 1)")

# cancelled identity  v (W^{2a} u^3 + (1+W+W^2)^a s3(u)) = y u (W^{2b} v^3 + (1+W+W^2)^b s3(v))  mod W^k
def identity_counts(n, a, b, kmax):
    WP = [wpow(j, n) for j in range(n + 1)]; Q = 1 ^ 0b11 ^ pmul(0b11, 0b11, n); y = 0b10
    def upow(x, k):
        r = 1
        for _ in range(k): r = pmul(r, x, n)
        return r
    def ctil(u, a): return pmul(WP[2 * a], upow(u, 3), n) ^ pmul(upow(Q, a), sig(u, 3, n), n)
    sols = [(1, 1)]; k = 1; hist = []
    while k < kmax and sols:
        new = []
        for (u, v) in sols:
            for du in (0, 1):
                for dv in (0, 1):
                    uu = u ^ (WP[k] if du else 0); vv = v ^ (WP[k] if dv else 0)
                    d = dig(pmul(vv, ctil(uu, a), n) ^ pmul(pmul(y, uu, n), ctil(vv, b), n), n)
                    if not any(d[:k + 1]): new.append((uu, vv))
        sols = new; k += 1; hist.append(len(sols))
    return hist
tab = {}
for a in range(1, 6):
    for b in range(1, 6):
        if 16 - a - b >= 6: tab[(a, b)] = identity_counts(16, a, b, 6)[-1]
assert {ab for ab, c in tab.items() if c} == {(1, 2), (1, 4), (2, 1), (4, 1)}
seq = identity_counts(32, 1, 2, 9); assert seq == [4, 8, 32, 64, 256, 512, 2048, 4096], seq
assert identity_counts(32, 4, 1, 9) == seq
assert identity_counts(32, 6, 1, 9)[-1] == 0 and identity_counts(32, 1, 6, 9)[-1] == 0 and identity_counts(32, 10, 1, 9)[-1] == 0
print(f"    identity to 6 digits (n=16), surviving (alpha,beta): {sorted(ab for ab, c in tab.items() if c)}; counts mod W^k, (1,2) at n=32: {seq}; (6,1),(1,6),(10,1) die at digit 7")

# ------------------------------------------------------------------ (5) 8-locality
loc_stats = Counter(); realised = {}
for h, pool in ((32, m32), (64, pool64)):
    for S in pool:
        if not mixed(S): continue
        nv = tuple(sum(1 for s in S if s % 8 == r) % 4 for r in range(8))
        e1, e2 = ek(S, 1, h), ek(S, 2, h); L = Lop(e1, e2, h)
        leads = tuple(sorted(lead_basis([digs(L(1 << j), h, 8) for j in range(h)])))
        l1, l2 = local[nv]; L8 = Lop(l1, l2, 8)
        leads_loc = tuple(sorted(lead_basis([digs(L8(1 << j), 8, 8) for j in range(8)])))
        assert leads == leads_loc == (2, 4, 6), (S, leads, leads_loc)
        realised[nv] = leads
for nv, (e1, e2) in local.items():
    if sum(nv) % 4 != 2 or vw(e1, 8) % 2: continue
    if not (any(nv[r] for r in range(1, 8, 2)) and any(nv[r] for r in range(0, 8, 2))): continue
    L8 = Lop(e1, e2, 8)
    loc_stats[tuple(sorted(lead_basis([digs(L8(1 << j), 8, 8) for j in range(8)])))] += 1
assert set(loc_stats) == {(2, 4, 6), (2, 4, 6, 7)}
print(f"(5) Im L mod w^8 is 8-local: leads from S mod 8 agree with leads from S on every mixed member; {len(realised)} realised local vectors, all (2,4,6)")
print(f"    all mixed e3-vanishing local vectors with |S| = 2 mod 4, v(e1) even: {dict(loc_stats)} -- the leads law mod w^8 is not level-local")
print("Safety(3) is not proved; the prize is not proved.")
