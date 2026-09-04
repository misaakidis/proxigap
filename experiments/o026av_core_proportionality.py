"""O026av -- THE FOLD EQUATION IS NEWTON FOR THE CORE: the fibre representative is determined by the core (J = 1), and the
core's halves obey §39's proportionality.  What safety(3) still needs, in two statements.

For S = P u C (§42) the fold equation  F(pbar) c1-bar = c3-bar  is, by Newton's identity for the core C-bar = C mod n,
        sigma3(c1-bar) = c1-bar ( c1-bar^2 + e2(C-bar) + F(pbar) ),   c1-bar = w^v u  (u a unit),
so   sigma3(c1-bar)/u = w^v (c1-bar^2 + e2(C-bar) + F(pbar))   [P].   For v = 2 this SOLVES for the fibre representative:
        F(pbar) = e2(C-bar) + w^4 u^2 + (1 + w^2 + w^4) u^{sigma3 - 1}     [P]:  pbar is a function of the core, mod (w^{n/2-1}).
Taking the odd x-part (R_n = F(R_n) + x F(R_n), F(pbar) even) and pulling back through F : R_{n/2} -> F(R_n) with the core's
halves C-bar = 2C' u (2C''+1), c' = e1(C'), c'' = e1(C''):
        c'' c(c') = x c' c(c'')   in R_{n/2}, to n/2 - v/2 digits          [P]
-- §39's proportionality  b c(a) = y a c(b), now for the CORE of an antipodal member (exact for v = 2 up to the top digit).
Hence core-boundedness at J = 1 is §11's pincer problem for a set with e1 of valuation 2, and:
   SAFETY(3)  <==  (G1) every member with v(e1(S)) = 2 has the pair + quarter core of §50 (no new pair-host, §27)
              and  (G2) no member has both halves of odd size (the even-split law at the exceptional depths, §39/§49),
since §11's theorem proves the born bound whenever both halves are even with sum valuations >= 2, case (i) is v(e1) = 2,
and §27 + §50 prove d* = 0 on the pair + quarter family at every conductor.
Run: python3 experiments/o026av_core_proportionality.py   (~1 min)"""
import sys, os, itertools, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026ai_kernel_census import pmul, sig, c, dig, digs, wpow
from o026_radial_escape import phase_shadows
from collections import Counter
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'o026as_pair_quarter_affine.py')).read()
exec(_src.split('def predicted')[0].split('from collections import Counter, defaultdict')[-1])
def vw(u, n):
    D = dig(u, n); return next((i for i in range(n) if D[i]), n)
def inv(u, n):
    e = (1 << (n - 1)) - 1; r = 1; b = u
    while e:
        if e & 1: r = pmul(r, b, n)
        b = pmul(b, b, n); e >>= 1
    return r
def undig(D, n):
    r = 0; wk = 1
    for k in range(n):
        if D[k]: r ^= wk
        wk = pmul(wk, 0b11, n)
    return r
def analyse(S, h):
    n = h // 2; S = set(S); v = vw(ek(sorted(S), 1, h), h)
    if v >= n: return None
    fib = {t for t in S if (t + n) % h in S}; core = sorted(S - fib); P = sorted({t % n for t in fib}); pbar = ek(P, 1, n)
    Cb = sorted({t % n for t in core}); c1 = ek(Cb, 1, n); c2 = ek(Cb, 2, n); c3 = ek(Cb, 3, n)
    assert pmul(sig(pbar, 2, n), c1, n) == c3                                   # fold equation
    u = undig(dig(c1, n)[v:] + [0] * v, n); assert pmul(wpow(v, n), u, n) == c1 and dig(u, n)[0] == 1
    assert pmul(sig(c1, 3, n), inv(u, n), n) == pmul(wpow(v, n), pmul(c1, c1, n) ^ c2 ^ sig(pbar, 2, n), n)   # Newton form
    if v == 2:
        Fp = c2 ^ pmul(wpow(4, n), pmul(u, u, n), n) ^ pmul(1 ^ wpow(2, n) ^ wpow(4, n), pmul(sig(u, 3, n), inv(u, n), n), n)
        assert Fp == sig(pbar, 2, n)                                            # F(pbar) from the core alone
    # the core's halves: proportionality to n/2 - v/2 digits
    m = n // 2; Cp = [t // 2 for t in Cb if t % 2 == 0]; Cpp = [(t - 1) // 2 for t in Cb if t % 2]
    a, b = ek(Cp, 1, m), ek(Cpp, 1, m)
    lhs = pmul(b, c(a, m), m); rhs = pmul(1 << 1, pmul(a, c(b, m), m), m)
    assert vw(lhs ^ rhs, m) >= m - v // 2, (S, v)
    return (v.bit_length() - 1, len(core), vw(a, m) if a else 99, vw(b, m) if b else 99)
st = Counter()
for S in phase_shadows(32):
    r = analyse(S, 32)
    if r: st[r] += 1
print("h=32 (census): (J, |core|, v(c'), v(c'')) ->", dict(sorted(st.items())))
assert all(99 in (va, vb) or 1 in (va, vb) for (J, k, va, vb) in st)             # a bare pair has one empty half; a 4-core has a half of valuation 1
# the pair + quarter family of §48/§50 at h = 64, 128 and the bare-pair members of §47 at h = 64
def bare(h):
    n = h // 2; out = set()
    for J in range(2, n.bit_length() - 1):
        v = 1 << J; g = v // 2; orbs = orbits_of(g)
        for a in range(1, 1 << len(orbs)):
            U = sorted(j for i, O in enumerate(orbs) if a >> i & 1 for j in O)
            if 0 in U: continue
            pre = [t for t in range(h) if t % g in U]
            for d in range(v, h, 2 * v): out.add(tuple(sorted(pre + [0, d])))
    return out
for n in (32, 64):
    h = 2 * n; t0 = time.time(); st = Counter(); fam, orbs = family(n)
    for S in fam:
        r = analyse(S, h)
        if r: st[r] += 1
    print(f"h={h} (pair + quarter family, law pair at 0): (J, |core|, v(c'), v(c'')) -> {dict(sorted(st.items()))};  {time.time()-t0:.0f}s")
st = Counter()
for S in bare(64):
    r = analyse(S, 64)
    if r: st[r] += 1
print("h=64 (bare-pair family, law pair at 0): (J, |core|, v(c'), v(c'')) ->", dict(sorted(st.items())))
print("all assertions passed")
