"""O026 §58 -- THE DIGIT-0 KILL IS A CARRY OF NEWTON: t_0 = kappa_A + kappa_B, and on the
shallow stratum the deep half carries 1.

Objects as in o026ax (§57).  The kill target t = (e3(U_+)/2) mod 2 (o026_radial_escape); its
digit 0 is the parity of the wrapping triples #{h <= s+s'+s'' < 2h}.  With g = e1(S), E = 1+e2(S)
lifted to R_{2h} = F2[w]/w^{2h} as polynomials of degree < h, Newton e3 = gE + (1+s3)g + g^3
holds in R_{2h} with e3 = W t', and t_0 = digit h of gE + g^3 + (1+s3) g.

WHAT THIS HARNESS ASSERTS (h = 32 census, h = 64 families, every mixed member)
 (1) t_0 = [e2 + e2*]_{h-v},  v = v(e1),  e2* := (1+w+w^2)^v u^{s3-1} + w^{2v} u^2,  u = e1/w^v:
     the digit-0 kill is the first digit at which e2 leaves the value Newton predicts from e1.
 (2) In pair coordinates (n = h/2, y-variable): t_0 = kappa_A + kappa_B with
     kappa_A = [a E~ + c(a)]_n,  kappa_B = [b E~ + y c(b)]_n  (level-n polynomials multiplied in
     F2[W]/W^{2n}); and t_1 = kappa_B.  Hence (t_e)_0 = kappa_A, (t_o)_0 = kappa_B.
 (3) kappa_A = [E~ + E~*_A]_{n-alpha}, kappa_B = [E~ + y E~*_B]_{n-beta} with
     E~*_X = W^{2v} u_X^2 + (1+W+W^2)^v u_X^{s3-1} the E~ predicted by the half X (shallow members).
 (4) SHALLOW STRATUM (min(alpha,beta) = 1, n - alpha - beta >= 3; at h = 32 the (1,4), (4,1)
     members): the valuation-1 half carries 0, the deep half carries 1, so t_0 = 1 and d* = 0;
     E~*_A and y E~*_B first differ at digit n - max(alpha, beta) exactly.  [M]
 (5) With argument 64: the same on the §48 pair + quarter family at h = 64 (o026as family(32)),
     whose shallow members are (1, 8): a pair of odd difference plus 2·(Z/16 minus a 4-set).  [M]
Run: python3 experiments/o026ay_winding_carry.py [64]       (~1 minute; with 64 about 2 minutes)
"""
import os, sys, itertools
from collections import Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from o026_radial_escape import phase_shadows, families64, dstar
from o026ai_kernel_census import pmul, sig, dig, c, digs, wpow

def ek(X, k, n):
    r = 0
    for cc in itertools.combinations(X, k): r ^= 1 << (sum(cc) % n)
    return r
def vw(u, n):
    if not u: return 99
    D = dig(u, n); return next(i for i in range(n) if D[i])
def inv(u, n):
    m = 1
    while (1 << m) < n: m += 1
    r = 1
    for _ in range((1 << m) - 1): r = pmul(r, u, n)
    assert pmul(r, u, n) == 1
    return r
def upow(b, k, n):
    r = 1
    for _ in range(k): r = pmul(r, b, n)
    return r
def unit_part(f, v, n, N, WP):
    d = dig(f, n); u = 0
    for j in range(n - v):
        if d[j + v]: u ^= WP[j]
    assert pmul(WP[v], u, N) == f
    return u
def mixed(S): return any(s % 2 for s in S) and any(s % 2 == 0 for s in S)

m32 = phase_shadows(32); fam = families64(m32); pool64 = sorted({tuple(S) for F in fam.values() for S in F})
pools = [(32, m32), (64, pool64)]
if '64' in sys.argv:
    _src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'o026as_pair_quarter_affine.py')).read()
    exec(_src.split('def predicted')[0].split('from collections import Counter, defaultdict')[-1], globals())
    fam64, _ = family(32)
    pools.append((64, sorted(fam64)))
shallow = Counter(); total = 0
for h, pool in pools:
    n = h // 2; H = 2 * h; y = 0b10; W = 0b11
    WPh = [1]
    for i in range(H): WPh.append(pmul(WPh[-1], W, H))
    WPn = WPh[:h + 1]
    Qh = 1 ^ W ^ pmul(W, W, H)
    for S in pool:
        if not mixed(S): continue
        total += 1
        d, t, _ = dstar(S, h); t0, t1 = t & 1, (t >> 1) & 1
        wind = sum(1 for c in itertools.combinations(S, 3) if h <= sum(c) < 2 * h) % 2
        assert t0 == wind
        # (1) whole-S form in R_{2h}
        g, e2 = ek(S, 1, h), ek(S, 2, h); v = vw(g, h)
        u = unit_part(g, v, h, H, WPh)
        e2s = pmul(upow(Qh, v, H), pmul(sig(u, 3, H), inv(u, H), H), H) ^ pmul(WPh[2 * v], pmul(u, u, H), H)
        D = dig(e2 ^ e2s, H)
        assert not any(D[:h - v]) and D[h - v] == t0, (S, v)
        # (2) pair form in F2[W]/W^{2n} = R_h
        A = [s // 2 for s in S if s % 2 == 0]; B = [s // 2 for s in S if s % 2]
        a, b = ek(A, 1, n), ek(B, 1, n); al, be = vw(a, n), vw(b, n)
        Et = ek(A, 2, n) ^ pmul(y, ek(B, 2, n), n)
        ca = pmul(pmul(a, a, h), a, h) ^ sig(a, 3, h); cb = pmul(pmul(b, b, h), b, h) ^ sig(b, 3, h)
        kA = dig(pmul(a, Et, h) ^ ca, h); kB = dig(pmul(b, Et, h) ^ pmul(y, cb, h), h)
        assert not any(kA[:n]) and not any(kB[:n])
        assert t0 == (kA[n] + kB[n]) % 2 and t1 == kB[n]
        # (3)+(4) shallow stratum
        if n - al - be >= 3:
            assert min(al, be) == 1
            Wn = WPh[:h + 1]; Qn = 1 ^ W ^ pmul(W, W, h)
            ua = unit_part(a, al, n, h, Wn); vb = unit_part(b, be, n, h, Wn)
            EA = pmul(Wn[2 * al], pmul(ua, ua, h), h) ^ pmul(upow(Qn, al, h), pmul(sig(ua, 3, h), inv(ua, h), h), h)
            EB = pmul(Wn[2 * be], pmul(vb, vb, h), h) ^ pmul(upow(Qn, be, h), pmul(sig(vb, 3, h), inv(vb, h), h), h)
            dA = dig(Et ^ EA, h); dB = dig(Et ^ pmul(y, EB, h), h); dAB = dig(EA ^ pmul(y, EB, h), h)
            assert not any(dA[:n - al]) and not any(dB[:n - be])
            assert kA[n] == dA[n - al] and kB[n] == dB[n - be]
            first = next(j for j in range(h) if dAB[j])
            deep, shal = (kA[n], kB[n]) if al > be else (kB[n], kA[n])
            assert deep == 1 and shal == 0 and t0 == 1 and d == 0 and first == n - max(al, be)
            shallow[(h, (al, be))] += 1
print(f"(1) t_0 = [e2 + e2*]_(h - v) on all {total} mixed members;  (2) t_0 = kappa_A + kappa_B, t_1 = kappa_B on all")
print(f"(3)+(4) shallow stratum {dict(shallow)}: deep half carries 1, valuation-1 half carries 0, t_0 = 1, d* = 0; E~*_A vs yE~*_B first differ at n - max(alpha,beta)")
print("Safety(3) is not proved; the prize is not proved.")
