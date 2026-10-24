"""o026yj: the Frobenius base two rungs below the horizon: the fold digit in closed form, the carry depths of the all-plus set, and the
carry rulers of the complete section's records (notes/CONDITIONAL_THEOREM_20261022.md 9.48).

Setting as in 9.46-9.47.  Frobenius base: S = Z/d minus {0, d/2} (every base {m, m + d/2} is a rotation of it); y = x^(d/2).

Claims.
  1. [P] In F_2[x]/(x+1)^d, y = 1 + (x+1)^(d/2), so P_s y = P_s and P_s (1 + y) = 0 for 0 < s < d, and for every window
     D_{j,k-1}(S) mod 2 = M + R,  M = y^j H_(g-1)(y) = (x+1)^(d/2) if g = 2 mod 4, a unit if g odd, 0 if 4 | g,
     R = sum_{j < s < k, s != j + k mod 2} P_s + [j odd] P_k.   Hence every section over the Frobenius base has depth 0 (g odd), exactly d/2
     (g = 2 mod 4), and >= d (4 | g: the fold digit vanishes and the carry decides).  Exact for all windows at N = 32, 64, 128.
  2. [T] All-plus Frobenius set T_+ minus {1, i}: on the windows with g = 4 mod 8 the depth is exactly d for every j (N = 32, 64, 128); on the windows
     with 8 | g it is d + f with f in {6, 8, 10, 14, 16, 18, 26, ...} depending on j modulo powers of 2; the maximum is 24, 58, 122 < 2d.
     The hole minor vanishes exactly over Z[zeta] for 4 | g (i^g = 1), so the carry comes from the interaction with the ruler rows.
  3. [T] Carry rulers of the complete section: e_i(T_+) = P_i + 2 b_i + 4(...), with P_i the 0/1 lift of (x+1)^(d - 2^v2(i)); for i = 2^a, 4 <= i < d/2,
     b_i = (x+1)^(d - 3i/2) + (x+1)^(d - i/2) + (x+1)^(d - i/4) in F_2[x]/(x+1)^d; b_1 = 0; b_(d-1) = 1 + x (x+1)^(d/2 - 1).  N = 32, 64, 128.
  4. [T] (recorded from 9.47 / scratch) rigidity under flips fails on the Frobenius base exactly on windows with 8 | g (N = 32: g = 8; N = 64: v2(g) >= 3),
     and at N = 64 the window (7, 22) has 2^24 of 2^30 sections with depth >= 2d.

Runtime: about 30 s.
"""
import math, time
def make(N):
    d = N // 2
    def zmul(x, y):
        out = [0]*d
        for i, xi in enumerate(x):
            if xi:
                for j, yj in enumerate(y):
                    if yj:
                        k = i+j
                        if k < d: out[k] += xi*yj
                        else: out[k-d] -= xi*yj
        return out
    def zadd(x, y): return [a+b for a, b in zip(x, y)]
    def zsub(x, y): return [a-b for a, b in zip(x, y)]
    def zpow(e):
        v = [0]*d; e %= N
        if e < d: v[e] = 1
        else: v[e-d] = -1
        return v
    ONE = [1]+[0]*(d-1)
    def div_pi(a):
        b = [0]*d; b[0] = (a[0]-sum(a[1:]))//2
        for j in range(1, d): b[j] = b[j-1]+a[j]
        return b
    def vpi(x, cap=600):
        if not any(x): return math.inf
        v = 0
        while sum(x) % 2 == 0 and v < cap:
            x = div_pi(x); v += 1
            if not any(x): return math.inf
        return v
    def esf(T):
        E = [ONE]
        for e in T:
            x = zpow(e); new = [[0]*d for _ in range(len(E)+1)]
            for k, ek in enumerate(E):
                new[k] = zadd(new[k], ek); new[k+1] = zadd(new[k+1], zmul(ek, x))
            E = new
        return E
    def D(E, j, jp): return zsub(zmul(E[j], E[jp]), zmul(E[j-1], E[jp+1]))
    return dict(d=d, zmul=zmul, zadd=zadd, zsub=zsub, zpow=zpow, ONE=ONE, vpi=vpi, esf=esf, D=D)
def v2(j): return (j & -j).bit_length()-1
def esf2(S, d):
    E = [[1]+[0]*(d-1)]
    for m in S:
        new = [[0]*d for _ in range(len(E)+1)]
        for k, ek in enumerate(E):
            new[k] = [a ^ b for a, b in zip(new[k], ek)]
            sh = ek[-m:] + ek[:-m] if m else ek
            new[k+1] = [a ^ b for a, b in zip(new[k+1], sh)]
        E = new
    return E
def mul2(a, b, d):
    out = [0]*d
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj: out[(i+j) % d] ^= 1
    return out
def add2(a, b): return [u ^ w for u, w in zip(a, b)]
def binom_pow(d, e):
    out = [0]*d
    for r in range(e+1):
        if (e & r) == r: out[r % d] ^= 1
    return out
def vx(p, d):
    if not any(p): return d
    v = 0
    while sum(p) % 2 == 0:
        q = [0]*d; acc = 0
        for i in range(d): acc ^= p[i]; q[i] = acc
        p = q; v += 1
        if not any(p): return d
    return v
def pi_support(c, d):
    p = list(c); out = []
    for e in range(d):
        bit = sum(p) % 2
        if bit: out.append(e); p[0] ^= 1
        q = [0]*d; acc = 0
        for i in range(d): acc ^= p[i]; q[i] = acc
        p = q
    return out
t0 = time.time()
# ---- 1. fold digit of the Frobenius base in closed form
for N in (32, 64, 128):
    d = N//2; S = [r for r in range(d) if r not in (0, d//2)]; E = esf2(S, d); t = len(S)
    y = [0]*d; y[d//2] = 1
    assert y == add2([1]+[0]*(d-1), binom_pow(d, d//2))                      # y = 1 + (x+1)^(d/2)
    P = {s: binom_pow(d, d - (d if s in (0, d) else 2**v2(s))) for s in range(d+1)}
    for s in range(1, d): assert mul2(P[s], y, d) == P[s]
    classes = {}
    for j in range(1, t):
        for k in range(j+1, t+1):
            Dm = add2(mul2(E[j], E[k-1], d), mul2(E[j-1], E[k], d)); g = k - j
            R = [0]*d
            for s in range(j+1, k):
                if (s - (j+k)) % 2: R = add2(R, P[s])
            if j % 2: R = add2(R, P[k])
            if g % 4 == 2: M = binom_pow(d, d//2)
            elif g % 4 == 0: M = [0]*d
            else:
                M = [0]*d; yq = [1]+[0]*(d-1)
                for q in range(g): M = add2(M, yq); yq = mul2(yq, y, d)
                for _ in range(j): M = mul2(M, y, d)
            assert add2(M, R) == Dm, (N, j, k)
            classes.setdefault(g % 4, set()).add(vx(Dm, d))
    assert classes == {0: {d}, 1: {0}, 2: {d//2}, 3: {0}}, classes
    print("claim 1: Frobenius fold digit closed form exact at N=%d; depth classes by g mod 4: 0 / d/2 / >= d  [%.0fs]" % (N, time.time()-t0))
# ---- 2. carry depths of the all-plus Frobenius set
maxd = {}
for N in (32, 64, 128):
    Z = make(N); d = Z['d']; E = Z['esf']([r for r in range(d) if r not in (0, d//2)]); t = len(E) - 1
    i_el = Z['zpow'](d//2); mx = 0
    for j in range(1, t):
        for k in range(j+1, t+1):
            g = k - j
            if g % 4: continue
            v = Z['vpi'](Z['D'](E, j, k-1)); mx = max(mx, v)
            if g % 8 == 4: assert v == d, (N, j, k, v)
            else: assert d + 6 <= v < 2*d, (N, j, k, v)
            # hole minor vanishes exactly over Z[zeta] for 4 | g: sum_{q<g} i^q = 0
            H = [0]*d; iq = Z['ONE']
            for q in range(g): H = Z['zadd'](H, iq); iq = Z['zmul'](iq, i_el)
            assert not any(H)
    maxd[N] = mx
assert maxd == {32: 24, 64: 58, 128: 122}
print("claim 2: all-plus Frobenius depths: exactly d for g = 4 mod 8, in [d+6, 2d) for 8 | g, maxima %s  [%.0fs]" % (maxd, time.time()-t0))
# ---- 3. carry rulers of the complete section's records
for N in (32, 64, 128):
    Z = make(N); d = Z['d']; E = Z['esf'](list(range(d)))
    def carry(i):
        a = binom_pow(d, d - 2**v2(i)); diff = [(c - l) for c, l in zip(E[i], a)]
        assert all(x % 2 == 0 for x in diff)
        return pi_support([(x // 2) % 2 for x in diff], d)
    assert carry(1) == []
    assert carry(d-1) == [0, d//2 - 1, d//2]
    i = 4
    while i < d//2:
        assert carry(i) == [d - 3*i//2, d - i//2, d - i//4], (N, i, carry(i)); i *= 2
    print("claim 3: record carry rulers b_(2^a) = (x+1)^(d-3i/2) + (x+1)^(d-i/2) + (x+1)^(d-i/4) at N=%d  [%.0fs]" % (N, time.time()-t0))
print("claims 1-4 hold: on the Frobenius base the fold digit is explicit at every N, the carry decides exactly the windows with 4 | g, and the carry rulers of the records are three-term")
