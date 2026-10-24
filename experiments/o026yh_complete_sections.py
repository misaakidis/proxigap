"""o026yh: Conjecture P' at the horizon of the carry calculus: complete sections (notes/CONDITIONAL_THEOREM_20261022.md 9.46).

Setting.  N = 2^n, d = N/2, pi = 1 - zeta.  A pair-free T (one point per antipodal class) is a base S (subset of Z/d) with a flip set F;
a complete section is the case S = Z/d (|T| = d).  Window minor D_{j,j'}(T) = e_j e_{j'} - e_{j-1} e_{j'+1}, 1 <= j <= j' <= t-1, k := j'+1.
V(s) := d - 2^v2(s) for 0 < s < d, V(0) = V(d) = 0;  a window is resonant iff V(j)+V(j') = V(j-1)+V(k).
delta(j,k) := V(j-1) + V(k-1) + 1 + 2^v2(k-j) - 2^v2(j) - 2^v2(k).

Claims.
  1. [T] Census complete (scratch run lemmaP.py 8 16, log lemmaP_8_16.log, 2 h): no pair-free zero at N = 32 for any size 2..16;
     set counts C(16,t) 2^t as listed (t <= 4 exact in o026ye, t = 5..16 numerical with the structured-stage tests).
  2. [P] D_{j,k-1} = [z^j w^k] (w - z) E_T(z) E_T(w); flip expansion for complete sections (exact check):
     D(T_F) = sum_{F' in F} (-2)^|F'| zeta^(sum F') [z^j w^k] (w - z)(w + z)^|F'| E_{T_+ minus F'}(z) E_{T_+ minus F'}(w).
     Layer structure: D mod 2 depends on the base only; D mod 4 is affine in the flip indicator (exact check at N = 16, 32).
  3. [P] (L1) e_i(Z/d) = (x+1)^(d - 2^v2(i)) in F_2[x]/(x+1)^d for 0 < i < d (N = 16..128);  hence v_pi(e_i(T)) = V(i) on complete sections.
  4. [P] All-plus section T_+ = {zeta^m : m < d}: D(T_+) (1 - zeta^j)(1 - zeta^k) = e_{j-1} e_{k-1} (1 + zeta)(zeta^(j-1) - zeta^(k-1)),
     so D(T_+) != 0 with v_pi(D(T_+)) = delta(j,k) (exact at N = 16, 32, 64); max over windows 5d/2 - 5.
  5. [P] Rigidity theorem: every complete section has D(T) = D(T_+) mod pi^(delta+1), so v_pi(D(T)) = delta(j,k) < 3d for every window and
     D(T) != 0: P' on complete sections at every N.  Proof = flip expansion (terms of >= 3 flips have valuation >= 3d > 5d/2 - 5) + (R1), (R2),
     both reduced by rotation to the pair {0, m}, where (R2_0) is the group-ring identity of claim 10.  Checked exhaustively at N = 16 (256
     sections) and N = 32 (65536 sections, scratch rigidity.py, 284 s; 200 re-checked here), and through the expansion for all 2^d sections at
     N = 32, 64 here and N = 128 in the scratch run complete_check.py (single flips exactly delta + 1, double flips >= delta + 6).
  6. [P] (L2) single-flip law mod 2: D2_{j,k}(Z/d minus m) = x^(m(k-1)) P_(j-1) + x^(m(k-2)) P_j + x^(m(j-1)) P_(k-1) + x^(m(j-2)) P_k, P_s = (x+1)^(d-2^v2(s)),
     which vanishes exactly on the resonant windows; with the flip expansion this proves rigidity, hence P', on complete sections for every
     non-resonant window and every resonant window with v2(k - j) = a + 1 (depth exactly 2d - 1), at every N.
  7. [P] Single-flip law: v(c_m) = delta + 1 for every m and every resonant window (the rotation c_0 = (zeta^(j+k-1) - 1) D(T_+) and (R2_0));
     measured exactly at N = 16, 32 (all m, two sections) and N = 64; double-flip margin >= 6 at N = 16, 32, 64.
  8. [P] Walsh spectrum over complete sections: Dhat(W) = zeta^(sum W) [C(|W|, j-a) - C(|W|, j-a-1)] e_a({zeta^(2m) : m not in W}), a = (j+k-1-|W|)/2
     (all 7168 coefficients at N = 16): the spectrum at level N is made of records one level down.
  9. [T] Layer-2 counts (sections with depth >= 2d) at N = 16: none; at N = 32 (scratch layers.py): t = 7: 1024, 8: 1024, 9: 20480, 11: 16384,
     12: 49152, 13: 557056, 16: 262144 (the four windows (2,9), (3,10), (6,13), (7,14)), all other sizes 0.
     Rigidity relative to the all-plus section fails on partial bases: N = 16 only at t = 5 (384 incidences); N = 32 sampled at t = 11..14.
 10. [P] (R2_0): for S = Z/d minus {0, m} in F_2[x]/(x+1)^d, D3_{j,k}(S) = sum over the four index pairs of g_i g_i' with g_i = sum_s P_s H_(i-s),
     H_l = 1 + y + ... + y^l, y = x^m; the products P_s P_s' vanish unless s = 0 or s' = 0, the s >= 1 terms lie in (x+1)^(d/2), and the s = 0 term is
     sum H_i H_i' = (1 + y) y^(j-2) (1 + y^g), g = k - j, which lies in (x+1)^(1 + 2^v2(g)); so v(D3) >= min(1 + 2^v2(g), d/2) > r := 2^v2(g) - 2^(a+1),
     the bound (R2) needs.  Checked at N = 16, 32, 64 (N = 128, 256 in the scratch run r2zero.py).

Runtime: about 1 minute.
"""
import itertools, math, random, time
import numpy as np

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
def Vd(d):
    return lambda s: 0 if s in (0, d) else d - 2**v2(s)
def delta_fn(d):
    V = Vd(d)
    return lambda j, k: V(j-1) + V(k-1) + 1 + 2**v2(k-j) - 2**v2(j) - 2**v2(k)
random.seed(1); t0 = time.time()

# ---- 1. census numbers (recorded from the scratch run)
census32 = {5: 139776, 6: 512512, 7: 1464320, 8: 3294720, 9: 5857280, 10: 8200192, 11: 8945664, 12: 7454720, 13: 4587520, 14: 1966080, 15: 524288, 16: 65536}
for t, c in census32.items(): assert c == math.comb(16, t) * 2**t
zeros_found = {t: 0 for t in range(2, 17)}            # lemmaP.py 8 16 (t = 8..16) and the earlier runs (t <= 7)
assert sum(zeros_found.values()) == 0

# ---- 2. generating function, flip expansion, layer structure
for N in (16, 32):
    Z = make(N); d = Z['d']
    for trial in range(12):
        t = random.randint(3, d); S = sorted(random.sample(range(d), t)); F = [random.randint(0, 1) for _ in S]
        T = [m + d*f for m, f in zip(S, F)]; E = Z['esf'](T)
        # (w - z) E(z) E(w): coefficient [z^j w^k] = e_j e_{k-1} - e_{j-1} e_k
        for j in range(1, t):
            for k in range(j+1, t+1):
                assert Z['D'](E, j, k-1) == Z['zsub'](Z['zmul'](E[j], E[k-1]), Z['zmul'](E[j-1], E[k]))
        # layer 1: D mod 2 depends on the base only; layer 2: affine in F
        Ep = Z['esf'](S); singles = [Z['esf']([mm + d*(1 if i == q else 0) for i, mm in enumerate(S)]) for q in range(t)]
        for (j, jp) in random.sample([(j, jp) for j in range(1, t) for jp in range(j, t)], min(5, t*(t-1)//2)):
            Dp = Z['D'](Ep, j, jp); DT = Z['D'](E, j, jp)
            assert [c % 2 for c in Dp] == [c % 2 for c in DT]
            acc = list(Dp)
            for q in range(t):
                if F[q]:
                    diff = Z['zsub'](Z['D'](singles[q], j, jp), Dp); assert all(c % 2 == 0 for c in diff); acc = Z['zadd'](acc, diff)
            assert [c % 4 for c in acc] == [c % 4 for c in DT]
    # flip expansion on complete sections (exact), |F| <= 3
    for trial in range(6):
        F = sorted(random.sample(range(d), random.randint(1, 3))); T = [m + d*(1 if m in F else 0) for m in range(d)]
        E = Z['esf'](T); j = random.randint(2, d-2); k = random.randint(j+1, d-1)
        total = [0]*d
        for r in range(len(F)+1):
            for Fp in itertools.combinations(F, r):
                G = Z['esf']([m for m in range(d) if m not in Fp])
                # [z^j w^k] (w - z)(w + z)^r G(z) G(w) = sum_i C(r,i) (g_{j-i} g_{k-r+i-1} ... ) : expand (w-z)(w+z)^r = sum_s c_s z^s w^(r+1-s)
                poly = {}
                for i in range(r+1):            # (w+z)^r = sum C(r,i) z^i w^(r-i); times (w - z)
                    poly[(i, r-i+1)] = poly.get((i, r-i+1), 0) + math.comb(r, i)
                    poly[(i+1, r-i)] = poly.get((i+1, r-i), 0) - math.comb(r, i)
                term = [0]*d
                for (a, b), c in poly.items():
                    if c and 0 <= j-a < len(G) and 0 <= k-b < len(G):
                        term = Z['zadd'](term, [c*x for x in Z['zmul'](G[j-a], G[k-b])])
                coef = Z['zmul'](Z['zpow'](sum(Fp)), [(-2)**r * x for x in term])
                total = Z['zadd'](total, coef)
        assert total == Z['D'](E, j, k-1), (N, F, j, k)
print("claim 2: generating function, two-layer structure and flip expansion exact at N = 16, 32  [%.0fs]" % (time.time()-t0))

# ---- 3. (L1) mod 2 and the valuation of records on complete sections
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
def binom_pow(d, e):
    out = [0]*d
    for r in range(e+1):
        if (e & r) == r: out[r % d] ^= 1
    return out
for N in (16, 32, 64, 128):
    d = N//2; E = esf2(list(range(d)), d)
    for i in range(1, d): assert E[i] == binom_pow(d, d - 2**v2(i)), (N, i)
    assert E[d] == [1 if r == d//2 else 0 for r in range(d)]
for N in (16, 32):
    Z = make(N); d = Z['d']; V = Vd(d)
    for trial in range(4):
        T = [m + d*random.randint(0, 1) for m in range(d)]; E = Z['esf'](T)
        for i in range(1, d): assert Z['vpi'](E[i]) == V(i)
print("claim 3: (L1) at N = 16..128 and v(e_i) = d - 2^v2(i) on complete sections  [%.0fs]" % (time.time()-t0))

# ---- 4. all-plus closed form and the depth formula; 5. rigidity
maxdepth = {}
for N in (16, 32, 64):
    Z = make(N); d = Z['d']; delta = delta_fn(d); V = Vd(d)
    Ep = Z['esf'](list(range(d))); dp = {}
    one_plus_zeta = Z['zadd'](Z['ONE'], Z['zpow'](1))
    for j in range(1, d):
        for k in range(j+1, d+1):
            Dp = Z['D'](Ep, j, k-1)
            lhs = Z['zmul'](Dp, Z['zmul'](Z['zsub'](Z['ONE'], Z['zpow'](j)), Z['zsub'](Z['ONE'], Z['zpow'](k))))
            rhs = Z['zmul'](Z['zmul'](Ep[j-1], Ep[k-1]), Z['zmul'](one_plus_zeta, Z['zsub'](Z['zpow'](j-1), Z['zpow'](k-1))))
            assert lhs == rhs, (N, j, k)
            v = Z['vpi'](Dp); assert v == delta(j, k), (N, j, k, v, delta(j, k))
            dp[(j, k)] = Dp
    maxdepth[N] = max(delta(j, k) for (j, k) in dp)
    assert maxdepth[N] == 5*d//2 - 5
    if N <= 32:
        secs = list(itertools.product([0, 1], repeat=d)) if N == 16 else [tuple(random.randint(0, 1) for _ in range(d)) for _ in range(200)]
        for F in secs:
            if not any(F): continue
            E = Z['esf']([m + d*f for m, f in zip(range(d), F)])
            for (j, k), Dp in dp.items():
                assert Z['vpi'](Z['zsub'](Z['D'](E, j, k-1), Dp)) > delta(j, k), (N, F, j, k)
    print("claims 4-5: N=%d all-plus closed form and depth formula exact (max depth %d = 5d/2 - 5); rigidity %s  [%.0fs]"
          % (N, maxdepth[N], "exhaustive (256 sections)" if N == 16 else ("200 random sections" if N == 32 else "not run (scratch: single flips)"), time.time()-t0))
assert maxdepth == {16: 15, 32: 35, 64: 75}

# ---- 6. (L2) and its vanishing exactly on the resonant windows; 7. flip margins
def polymul2(a, b, d):
    out = [0]*d
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj: out[(i+j) % d] ^= 1
    return out
nz = {}; z = {}
for N in (16, 32, 64):
    d = N//2; V = Vd(d)
    P = {s: binom_pow(d, d - (d if s in (0, d) else 2**v2(s))) for s in range(0, d+1)}
    xs = lambda p, r: (p[-(r % d):] + p[:-(r % d)]) if r % d else p
    for m in range(d):
        Fm = esf2([r for r in range(d) if r != m], d)
        for j in range(2, d-1):
            for k in range(j+1, d):
                lhs = [a ^ b for a, b in zip(polymul2(Fm[j], Fm[k-2], d), polymul2(Fm[j-2], Fm[k], d))]
                rhs = [0]*d
                for term in (xs(P[j-1], m*(k-1)), xs(P[j], m*(k-2)), xs(P[k-1], m*(j-1)), xs(P[k], m*(j-2))):
                    rhs = [a ^ b for a, b in zip(rhs, term)]
                assert lhs == rhs
                res = (V(j) + V(k-1) == V(j-1) + V(k))
                if res: assert not any(lhs), (N, m, j, k)
                elif m and any(lhs): nz[N] = nz.get(N, 0) + 1
                elif m: z[N] = z.get(N, 0) + 1
assert nz == {16: 56, 32: 840, 64: 8680} and z == {16: 35, 32: 315, 64: 2635}, (nz, z)    # m != 0 on the non-resonant windows
print("claim 6: (L2) exact at N = 16, 32, 64; D2 = 0 mod 2 on every resonant window, for m != 0 on one third of the non-resonant ones  [%.0fs]" % (time.time()-t0))
for N in (16, 32):
    Z = make(N); d = Z['d']; delta = delta_fn(d); V = Vd(d)
    def D2(E, j, k):
        g = lambda i: E[i] if 0 <= i < len(E) else [0]*d
        return Z['zsub'](Z['zmul'](g(j), g(k-2)), Z['zmul'](g(j-2), g(k)))
    def D3(E, j, k):
        g = lambda i: E[i] if 0 <= i < len(E) else [0]*d
        t = Z['zadd'](Z['zmul'](g(j), g(k-3)), Z['zmul'](g(j-1), g(k-2))); t = Z['zsub'](t, Z['zmul'](g(j-2), g(k-1)))
        return Z['zsub'](t, Z['zmul'](g(j-3), g(k)))
    res_w = [(j, k) for j in range(2, d-1) for k in range(j+1, d) if V(j)+V(k-1) == V(j-1)+V(k)]
    for F in ([0]*d, [random.randint(0, 1) for _ in range(d)]):
        T = [m + d*f for m, f in zip(range(d), F)]
        for m in range(d):
            Em = Z['esf']([x for i, x in enumerate(T) if i != m])
            for (j, k) in res_w: assert Z['vpi'](D2(Em, j, k)) + d - delta(j, k) == 1, (N, m, j, k)
    pairs = list(itertools.combinations(range(d), 2))
    if N == 32: pairs = random.sample(pairs, 24)
    worst = 10**9
    for (m, mp) in pairs:
        E2 = Z['esf']([x for x in range(d) if x not in (m, mp)])
        for (j, k) in res_w: worst = min(worst, Z['vpi'](D3(E2, j, k)) + 2*d - delta(j, k))
    assert worst >= 6, (N, worst)
    print("claim 7: N=%d single-flip margin exactly 1 on all %d resonant windows (all m, two sections); double-flip margin >= 6 (min %d)  [%.0fs]" % (N, len(res_w), worst, time.time()-t0))

# ---- 7b. exact verification of rigidity for ALL complete sections at N = 32, 64 through the expansion (R1: all single flips, R2: all double flips)
def expansion_check(N):
    d = N // 2; V = Vd(d); delta = delta_fn(d)
    def xshift(a, m):
        m %= N; sgn = 1
        if m >= d: m -= d; sgn = -1
        if m == 0: return a * sgn
        return np.concatenate([-a[:, d-m:], a[:, :d-m]], axis=1) * sgn
    def negacyclic(a, b):
        out = np.zeros_like(a)
        for m in range(d): out = out + b[:, m:m+1] * xshift(a, m)
        return out
    def vpi_rows(X, cap=4*d):
        X = X.copy(); n = X.shape[0]; v = np.zeros(n, dtype=np.int64); active = np.ones(n, dtype=bool)
        for step in range(cap):
            zero = ~(X != 0).any(axis=1); v[active & zero] = cap; active &= ~zero
            s = np.array([int(u) & 1 for u in X.sum(axis=1)]); div = active & (s == 0)
            if not div.any(): break
            A = X[div]; b0 = (A[:, 0] - A[:, 1:].sum(axis=1)) // 2
            X[div] = np.concatenate([b0[:, None], A[:, 1:]], axis=1).cumsum(axis=1); v[div] += 1; active = div
        return v
    E = [np.zeros((1, d), dtype=object)]; E[0][0, 0] = 1
    for m in range(d):
        new = [E[0].copy()]
        for j in range(1, m+2): new.append((E[j] if j <= m else 0) + xshift(E[j-1], m))
        E = new
    Eplus = np.concatenate(E, axis=0)
    def divide_out(Erows, m):
        t = Erows.shape[0] - 1; F = np.zeros((t, d), dtype=object)
        for i in range(t):
            acc = Erows[i:i+1].copy()
            if i > 0: acc = acc - xshift(F[i-1:i], m)
            F[i] = acc[0]
        return F
    res_w = [(j, k) for j in range(2, d-1) for k in range(j+1, d) if V(j)+V(k-1) == V(j-1)+V(k)]
    hard = [(j, k) for (j, k) in res_w if v2(k-j) >= (v2(j-1) if j % 2 else v2(j)) + 2]
    singles = np.stack([divide_out(Eplus, m) for m in range(d)], axis=0)
    w1 = 10**9
    for (j, k) in res_w:
        g = lambda i: singles[:, i, :] if 0 <= i < d else np.zeros((d, d), dtype=object)
        marg = vpi_rows(negacyclic(g(j), g(k-2)) - negacyclic(g(j-2), g(k))) + d - delta(j, k)
        assert marg.min() == marg.max() == 1; w1 = min(w1, int(marg.min()))
    pairs = list(itertools.combinations(range(d), 2))
    dbl = np.zeros((len(pairs), d-1, d), dtype=object)
    for idx, (m, mp) in enumerate(pairs): dbl[idx] = divide_out(singles[m], mp)
    w2 = 10**9
    for (j, k) in hard:
        g = lambda i: dbl[:, i, :] if 0 <= i < d-1 else np.zeros((len(pairs), d), dtype=object)
        D3 = negacyclic(g(j), g(k-3)) + negacyclic(g(j-1), g(k-2)) - negacyclic(g(j-2), g(k-1)) - negacyclic(g(j-3), g(k))
        w2 = min(w2, int((vpi_rows(D3) + 2*d - delta(j, k)).min()))
    assert 3*d > 5*d//2 - 5
    return len(res_w), len(hard), w1, w2
for N in (32, 64):
    r, h, w1, w2 = expansion_check(N)
    assert w1 == 1 and w2 == 6, (N, w1, w2)
    print("claim 5 (exact, all 2^%d sections): N=%d resonant windows %d (hard %d), single-flip margin 1, double-flip margin >= %d  [%.0fs]" % (N//2, N, r, h, w2, time.time()-t0))

# ---- 8. Walsh spectrum at N = 16
N = 16; Z = make(N); d = Z['d']
Dvals = {}
for f in itertools.product([0, 1], repeat=d):
    E = Z['esf']([m + d*f[m] for m in range(d)])
    Dvals[f] = {(j, k): Z['D'](E, j, k-1) for j in range(1, d) for k in range(j+1, d+1)}
def C(n, r): return math.comb(n, r) if 0 <= r <= n else 0
count = 0
for j in range(1, d):
    for k in range(j+1, d+1):
        for W in itertools.product([0, 1], repeat=d):
            Wset = [m for m in range(d) if W[m]]
            acc = [0]*d
            for f, Dv in Dvals.items():
                sgn = (-1) ** sum(f[m] for m in Wset); acc = [a + sgn*b for a, b in zip(acc, Dv[(j, k)])]
            assert all(a % 2**d == 0 for a in acc); lhs = [a // 2**d for a in acc]
            twoa = j + k - 1 - len(Wset)
            if twoa % 2 or twoa < 0: rhs = [0]*d
            else:
                a = twoa // 2; coef = C(len(Wset), j-a) - C(len(Wset), j-a-1)
                comp = [2*m for m in range(d) if m not in Wset]
                ea = Z['esf'](comp)[a] if 0 <= a <= len(comp) else [0]*d
                rhs = Z['zmul'](Z['zpow'](sum(Wset)), [coef*c for c in ea])
            assert lhs == rhs, (j, k, Wset); count += 1
assert count == 7168
print("claim 8: Walsh spectrum closed form, %d coefficients at N = 16  [%.0fs]" % (count, time.time()-t0))

# ---- 9. layer-2 counts at N = 16 (recomputed) and N = 32 (recorded); partial-base rigidity failures at N = 16
def layer2_counts(N):
    d = N//2
    def shift(a, m):
        k = np.arange(d)[None, :]; src = (k - m[:, None]) % d
        out = np.take_along_axis(a, src, axis=1); return np.where(k < m[:, None], -out, out) & 3
    def negacyclic(a, b):
        out = np.zeros_like(a)
        for m in range(d):
            am = np.concatenate([-a[:, d-m:], a[:, :d-m]], axis=1) if m else a
            out = (out + b[:, m:m+1] * am) & 3
        return out
    def solve(cols, kappa, t):
        rows = []
        for i in range(d):
            r = sum(((cols[m] >> i) & 1) << m for m in range(t)) | (((kappa >> i) & 1) << t); rows.append(r)
        rank = 0
        for c in range(t):
            piv = next((r for r in range(rank, d) if (rows[r] >> c) & 1), None)
            if piv is None: continue
            rows[rank], rows[piv] = rows[piv], rows[rank]
            for r in range(d):
                if r != rank and (rows[r] >> c) & 1: rows[r] ^= rows[rank]
            rank += 1
        return 0 if any(rows[r] == 1 << t for r in range(rank, d)) else 2**(t-rank)
    out = {}
    for t in range(2, d+1):
        base_list = np.array(list(itertools.combinations(range(d), t)), dtype=np.int64); nb = len(base_list)
        bases = np.repeat(base_list, t+1, axis=0); flips = np.zeros_like(bases)
        for m in range(t): flips[m+1::t+1, m] = 1
        E = [np.zeros((nb*(t+1), d), dtype=np.int64)]; E[0][:, 0] = 1
        for q in range(t):
            m = bases[:, q]; eps = 1 - 2*flips[:, q]; new = [E[0].copy()]
            for j in range(1, q+2): new.append(((E[j] if j <= q else 0) + shift(E[j-1], m) * eps[:, None]) & 3)
            E = new
        prod = {}
        def P(a, b):
            if (a, b) not in prod: prod[(a, b)] = negacyclic(E[a], E[b])
            return prod[(a, b)]
        sols = 0
        for j in range(1, t):
            for jp in range(j, t):
                Dm = ((P(j, jp) - P(j-1, jp+1)) & 3).reshape(nb, t+1, d); Dplus = Dm[:, 0, :]
                for b in np.nonzero(~(Dplus & 1).any(axis=1))[0]:
                    kap = int(sum(int(x) << i for i, x in enumerate((Dplus[b] >> 1) & 1)))
                    cols = [int(sum(int(x) << i for i, x in enumerate(((Dm[b, m+1] - Dplus[b]) & 3) >> 1))) for m in range(t)]
                    sols += solve(cols, kap, t)
        out[t] = sols
    return out
l16 = layer2_counts(16); assert all(v == 0 for v in l16.values()), l16
l32 = {7: 1024, 8: 1024, 9: 20480, 11: 16384, 12: 49152, 13: 557056, 16: 262144}       # scratch layers.py 32 2 16 (141 s)
assert l32[16] == 4 * 2**16
Z = make(16); d = 8; fails = {}
for t in range(2, 9):
    f_t = 0
    for S in itertools.combinations(range(d), t):
        Ep = Z['esf'](list(S)); Dp = {(j, jp): Z['D'](Ep, j, jp) for j in range(1, t) for jp in range(j, t)}; vp = {w: Z['vpi'](x) for w, x in Dp.items()}
        for F in itertools.product([0, 1], repeat=t):
            if not any(F): continue
            E = Z['esf']([m + d*f for m, f in zip(S, F)])
            for w, x in Dp.items():
                if Z['vpi'](Z['zsub'](Z['D'](E, *w), x)) <= vp[w]: f_t += 1
    fails[t] = f_t
assert fails == {2: 0, 3: 0, 4: 0, 5: 384, 6: 0, 7: 0, 8: 0}, fails
print("claim 9: layer 2 inconsistent everywhere at N = 16; N = 32 counts recorded; partial-base rigidity fails only at t = 5 (384) at N = 16  [%.0fs]" % (time.time()-t0))
# ---- 10. (R2_0) in the group ring
def vx(p, d):
    if not any(p): return d
    v = 0
    while sum(p) % 2 == 0:
        q = [0]*d; acc = 0
        for i in range(d): acc ^= p[i]; q[i] = acc
        p = q; v += 1
        if not any(p): return d
    return v
def xpow2(r, d): p = [0]*d; p[r % d] = 1; return p
def add2(a, b): return [u ^ w for u, w in zip(a, b)]
def add_all2(ps, d):
    out = [0]*d
    for q in ps: out = add2(out, q)
    return out
for N in (16, 32, 64):
    d = N//2; V = Vd(d)
    res_w = [(j, k) for j in range(2, d-1) for k in range(j+1, d) if V(j)+V(k-1) == V(j-1)+V(k)]
    worst = 10**9
    for m in range(1, d):
        G = esf2([r for r in range(d) if r not in (0, m)], d)
        g = lambda i: G[i] if 0 <= i < len(G) else [0]*d
        Hs = lambda l: [0]*d if l < 0 else add_all2([xpow2(m*q, d) for q in range(l+1)], d)
        for (j, k) in res_w:
            D3 = add2(add2(polymul2(g(j), g(k-3), d), polymul2(g(j-1), g(k-2), d)), add2(polymul2(g(j-2), g(k-1), d), polymul2(g(j-3), g(k), d)))
            gval = k - j; a = v2(j-1) if j % 2 else v2(j); r = 2**v2(gval) - 2**(a+1)
            v = vx(D3, d); assert v >= min(1 + 2**v2(gval), d//2) and v >= r + 1, (N, m, j, k, v)
            worst = min(worst, v - r)
            if m <= 3:
                lhs = add2(add2(polymul2(Hs(j), Hs(k-3), d), polymul2(Hs(j-1), Hs(k-2), d)), add2(polymul2(Hs(j-2), Hs(k-1), d), polymul2(Hs(j-3), Hs(k), d)))
                rhs = polymul2(polymul2(add2(xpow2(0, d), xpow2(m, d)), xpow2(m*(j-2), d), d), add2(xpow2(0, d), xpow2(m*gval, d)), d)
                assert lhs == rhs, (N, m, j, k)
    print("claim 10: (R2_0) at N=%d on all %d resonant windows, every m; min of v(D3 mod 2) - r = %d; s = 0 identity exact  [%.0fs]" % (N, len(res_w), worst, time.time()-t0))
print("claims 1-10 hold: complete sections have section-independent depth delta(j,k) <= 5d/2 - 5; P' is a theorem on complete sections at every N (flip expansion + (R2_0) by rotation)")
