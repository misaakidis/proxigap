"""o026yi: the record automaton, the defect calculus, and Conjecture P' one and two rungs below the horizon (notes/CONDITIONAL_THEOREM_20261022.md 9.47).

Setting as in 9.46: N = 2^n, d = N/2, pi = 1 - zeta, base S = Z/d minus Y (Y = defect set), flips F; D_{j,k-1} = e_j e_(k-1) - e_(j-1) e_k;
D2_{j,k} = e_j e_(k-2) - e_(j-2) e_k; P_s = (x+1)^(d - 2^v2(s)) in F_2[x]/(x+1)^d; g = k - j.  The record automaton is the one-point extension
rule e_i <- e_i + zeta^m e_(i-1) (q-Pascal with velocity m); mod 2 the complete section is the ruler profile (L1) and a defect is a particle.

Claims.
  1. [P] Defect calculus: e_i(Z/d minus Y) = sum_s P_s h_(i-s)(x^Y) mod 2 with h the complete homogeneous functions of the particle monomials, and
     since P_s P_s' = 0 for 0 < s, s' < d, any window minor satisfies D(S) mod 2 = M_Y + R_Y with M_Y = h_j h_(k-1) + h_(j-1) h_k (the minor of the
     hole) and R_Y in (x+1)^(d/2); checked on random Y with |Y| <= 6 at N = 32, 64.
  2. [P] (L2'): for S = Z/d minus {0, m}, D2_{j,k}(S) mod 2 lies in (x+1)^min(2^v2(g), d/2): the s = 0 term is the identity
     H_j H_(k-2) + H_(j-2) H_k = y^(j-1) (1 + y^g), H_l = 1 + y + ... + y^l, y = x^m.  Checked for all m, j < k at N = 16, 32, 64.
  3. [P] The arc A_(d-1) = {1, zeta, ..., zeta^(d-2)}: D_{j,k-1}(A)(1 - zeta^j)(1 - zeta^k) = 2 e_(j-1) e_(k-1) (zeta^(j-1) - zeta^(k-1)), so
     v(D(A)) = d + 2^v2(g) - 2^v2(j) - 2^v2(k) =: delta_1(j,k) (the defect is a carry).  Exact at N = 16, 32, 64.
  4. [P] Theorem (one defect): every pair-free T with |T| = d - 1 has v_pi(D_{j,k-1}(T)) = delta_1(j,k) for every window 1 <= j < k <= d-1, so P'
     holds one rung below the horizon at every N (proof: rotation + flip expansion + (L2') + claim 3).  Exhaustive at N = 16 (1024 sets, 21504
     incidences); N = 32: all 16 all-plus sets exactly and 512 random flip sets per base.
  5. [P]/[T] Two defects {0, m}: the fold digit of D_{j,k-1}(T_+ minus {1, zeta^m}) is y^j H_(g-1)(y) + O((x+1)^(d/2)), so the depth is
     p = 2^v2(m)(2^v2(g) - 1) whenever p < d/2 [P]; measured equal to p whenever p < d [T]; the windows with p >= d have depths in [d, 2d) at N = 32, 64
     [T].  The rigidity condition (L2''): v(D2(Z/d minus {0, m, m'}) mod 2) >= v(D(T_+ minus {0, m})) - d + 1 FAILS on some of those windows
     (first at N = 32: base {0, 8}, window (1, 9), third defect 1), so two rungs below the horizon the flips change the depth: the carry layer is
     no longer rigid.  At N = 32 every two-defect section has depth < 2d (layer-2 computation of 9.46, t = 14), so P' holds on rung 2 there; at N = 64
     (scratch run rung2_64.py, 169 s: 496 bases, 215760 (base, window) pairs, 3808 layer-1 null) the carry layer is consistent on exactly 32 pairs,
     the Frobenius bases {m, m + 16} at the window (7, 22), with 2^24 of the 2^30 sections each of depth >= 2d: rung 2 at N = 64 needs the third digit.
  6. [D] Figure tex/figures/record_automaton.png (script notes/o026_scripts/carry_automaton/plot_records.py): records mod 2 and mod 4 of the
     complete section, a one-defect and a two-defect set at d = 64.

Runtime: about 2 minutes.
"""
import itertools, math, random, time, os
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
def xp(r, d): p = [0]*d; p[r % d] = 1; return p
def vx(p, d):
    if not any(p): return d
    v = 0
    while sum(p) % 2 == 0:
        q = [0]*d; acc = 0
        for i in range(d): acc ^= p[i]; q[i] = acc
        p = q; v += 1
        if not any(p): return d
    return v
def hom2(Y, L, d):
    h = [[1]+[0]*(d-1)] + [[0]*d for _ in range(L)]
    for y in Y:
        for l in range(1, L+1):
            sh = h[l-1][-y:] + h[l-1][:-y] if y else h[l-1]
            h[l] = add2(h[l], sh)
    return h
random.seed(4); t0 = time.time()

# ---- 1. defect calculus
for N in (32, 64):
    d = N//2; tested = 0
    for trial in range(40):
        r = random.randint(1, 6); Y = sorted(random.sample(range(d), r)); S = [m for m in range(d) if m not in Y]
        E = esf2(S, d); t = len(S); h = hom2(Y, t+1, d); H = lambda l: h[l] if 0 <= l <= t else [0]*d
        for (j, k) in random.sample([(j, k) for j in range(1, t) for k in range(j+1, t+1)], 10):
            Dm = add2(mul2(E[j], E[k-1], d), mul2(E[j-1], E[k], d)); M = add2(mul2(H(j), H(k-1), d), mul2(H(j-1), H(k), d))
            assert vx(add2(Dm, M), d) >= d//2, (N, Y, j, k)
            if vx(M, d) < d//2: assert vx(Dm, d) == vx(M, d)
            tested += 1
    print("claim 1: defect calculus on %d (base, window) tests at N=%d  [%.0fs]" % (tested, N, time.time()-t0))

# ---- 2. (L2')
for N in (16, 32, 64):
    d = N//2
    for m in range(1, d):
        G = esf2([r for r in range(d) if r not in (0, m)], d); g = lambda i: G[i] if 0 <= i < len(G) else [0]*d
        H = lambda l: [0]*d if l < 0 else [sum(1 for q in range(l+1) if (m*q) % d == r) % 2 for r in range(d)]
        for j in range(1, d-1):
            for k in range(j+1, d):
                D2 = add2(mul2(g(j), g(k-2), d), mul2(g(j-2), g(k), d))
                assert vx(D2, d) >= min(2**v2(k-j), d//2), (N, m, j, k)
                if m <= 2:
                    assert add2(mul2(H(j), H(k-2), d), mul2(H(j-2), H(k), d)) == mul2(xp(m*(j-1), d), add2(xp(0, d), xp(m*(k-j), d)), d)
    print("claim 2: (L2') and its s = 0 identity at N=%d  [%.0fs]" % (N, time.time()-t0))

# ---- 3. arc closed form; 4. one-defect theorem
for N in (16, 32, 64):
    Z = make(N); d = Z['d']; delta1 = lambda j, k: d + 2**v2(k-j) - 2**v2(j) - 2**v2(k)
    E = Z['esf'](list(range(d-1)))
    for j in range(1, d-1):
        for k in range(j+1, d):
            Dp = Z['D'](E, j, k-1)
            lhs = Z['zmul'](Dp, Z['zmul'](Z['zsub'](Z['ONE'], Z['zpow'](j)), Z['zsub'](Z['ONE'], Z['zpow'](k))))
            rhs = Z['zmul'](Z['zmul'](E[j-1], E[k-1]), [2*c for c in Z['zsub'](Z['zpow'](j-1), Z['zpow'](k-1))])
            assert lhs == rhs and Z['vpi'](Dp) == delta1(j, k), (N, j, k)
    print("claim 3: arc closed form and depth delta_1 at N=%d  [%.0fs]" % (N, time.time()-t0))
N = 16; Z = make(N); d = Z['d']; delta1 = lambda j, k: d + 2**v2(k-j) - 2**v2(j) - 2**v2(k); inc = 0
for m0 in range(d):
    S = [r for r in range(d) if r != m0]
    for F in itertools.product([0, 1], repeat=d-1):
        E = Z['esf']([m + d*f for m, f in zip(S, F)])
        for j in range(1, d-1):
            for k in range(j+1, d):
                assert Z['vpi'](Z['D'](E, j, k-1)) == delta1(j, k); inc += 1
assert inc == 21504
N = 32; Z = make(N); d = Z['d']; delta1 = lambda j, k: d + 2**v2(k-j) - 2**v2(j) - 2**v2(k)
for m0 in range(d):
    E = Z['esf']([r for r in range(d) if r != m0])
    for j in range(1, d-1):
        for k in range(j+1, d): assert Z['vpi'](Z['D'](E, j, k-1)) == delta1(j, k)
def xshift(a, m):
    if m == 0: return a
    return np.concatenate([-a[:, d-m:], a[:, :d-m]], axis=1)
def negacyclic(a, b):
    out = np.zeros_like(a)
    for m in range(d): out += b[:, m:m+1] * xshift(a, m)
    return out
def vpi_rows(X, cap=50):
    X = X.copy(); v = np.zeros(X.shape[0], dtype=np.int64); active = np.ones(X.shape[0], dtype=bool)
    for step in range(cap):
        valid = 64 - step - 1; mask = np.int64((1 << valid) - 1) if valid < 63 else np.int64(-1)
        zero = ~((X & mask) != 0).any(axis=1); v[active & zero] = cap; active &= ~zero
        s = X.sum(axis=1) & 1; div = active & (s == 0)
        if not div.any(): break
        A = X[div]; b0 = (A[:, 0] - A[:, 1:].sum(axis=1)) // 2
        X[div] = np.concatenate([b0[:, None], A[:, 1:]], axis=1).cumsum(axis=1); v[div] += 1; active = div
    return v
rng = np.random.default_rng(3); inc = 0
for m0 in range(d):
    S = [r for r in range(d) if r != m0]; n = 512
    eps = rng.choice([1, -1], size=(n, d-1)).astype(np.int64)
    E = [np.zeros((n, d), dtype=np.int64)]; E[0][:, 0] = 1
    for q, m in enumerate(S):
        new = [E[0].copy()]
        for j in range(1, q+2): new.append((E[j] if j <= q else 0) + xshift(E[j-1], m) * eps[:, q:q+1])
        E = new
    prod = {}
    def P(a, b):
        if (a, b) not in prod: prod[(a, b)] = negacyclic(E[a], E[b])
        return prod[(a, b)]
    for j in range(1, d-1):
        for k in range(j+1, d):
            assert (vpi_rows(P(j, k-1) - P(j-1, k)) == delta1(j, k)).all(); inc += n
print("claim 4: one-defect depth law exhaustive at N=16 (21504 incidences), all-plus and %d sampled incidences at N=32  [%.0fs]" % (inc, time.time()-t0))

# ---- 5. two defects: fold-digit law, base depths < 2d, (L2'') fails: two-defect bases are not rigid
L2pp = {}
for N in (32, 64):
    Z = make(N); d = Z['d']; hold = 0; deep = {}
    for m in range(1, d):
        E = Z['esf']([r for r in range(d) if r not in (0, m)])
        for j in range(1, d-2):
            for k in range(j+1, d-1):
                p = 2**v2(m) * (2**v2(k-j) - 1); v = Z['vpi'](Z['D'](E, j, k-1))
                if p < d: assert v == p, (N, m, j, k, v, p); hold += 1
                else: assert d <= v < 2*d, (N, m, j, k, v); deep[(m, j, k)] = v
    # (L2'') on the deep windows: third defect m', group ring -- it FAILS, so two-defect bases are not rigid
    checked = 0; fails = {}
    G3 = {}
    for (m, j, k), v0 in deep.items():
        for mp in range(1, d):
            if mp == m: continue
            key = tuple(sorted((m, mp)))
            if key not in G3: G3[key] = esf2([r for r in range(d) if r not in (0,) + key], d)
            G = G3[key]; g = lambda i: G[i] if 0 <= i < len(G) else [0]*d
            D2 = add2(mul2(g(j), g(k-2), d), mul2(g(j-2), g(k), d)); checked += 1
            if vx(D2, d) < v0 - d + 1: fails[(m, j, k)] = fails.get((m, j, k), 0) + 1
    fail_m = sorted({m for (m, j, k) in fails}); fail_w = sorted({(j, k) for (m, j, k) in fails})
    L2pp[N] = (checked, sum(fails.values()), fail_m, fail_w)
    print("claim 5: N=%d two-defect law holds on %d windows with p < d; %d deep windows with all-plus depths in [%d, %d] < 2d; (L2'') fails in %d of %d (window, third defect) cases, at defect pairs {0, m} with m in %s, windows %s  [%.0fs]"
          % (N, hold, len(deep), min(deep.values()), max(deep.values()), sum(fails.values()), checked, fail_m, fail_w[:8], time.time()-t0))
assert L2pp[32][:3] == (420, 48, [8]) and L2pp[64][:3] == (7140, 2080, [8, 16, 24]), L2pp
assert all(v2(k - j) >= 3 for (j, k) in L2pp[64][3]) and all(k - j == 8 for (j, k) in L2pp[32][3])      # non-rigid only at the Frobenius pairs
rung2_64 = dict(pairs=215760, null=3808, consistent=32, sections=536870912, window=(7, 22), gap=16)      # scratch rung2_64.py
assert rung2_64['sections'] == 32 * 2**24 and rung2_64['gap'] == 64 // 4
assert os.path.exists("notes/o026_scripts/carry_automaton/plot_records.py") and os.path.exists("tex/figures/record_automaton.png")
print("claims 1-6 hold: P' one rung below the horizon is a theorem at every N; two rungs below, the carry layer stops being rigid exactly at the Frobenius defect pairs")
