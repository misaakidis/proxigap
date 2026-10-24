"""o026yk: the two-defect fold-digit theorem, the ruler kernel, and the carry of two rulers (notes/CONDITIONAL_THEOREM_20261022.md 9.49).

Setting as in 9.46-9.48: d = N/2, P_s = (x+1)^(d - 2^v2(s)) in F_2[x]/(x+1)^d (P_0 = 1), base Z/d minus Y, particle monomials y = x^Y,
H_Y(z) = prod_y 1/(1 - y z) (complete homogeneous functions h_l), window minor D_{j,k-1} = [z^j w^k](w - z) E(z) E(w), g = k - j.

Claims.
  1. [P] Ruler kernel: K(z) = sum_s P_s z^s = E_(Z/d)(z) mod 2 satisfies (K(z) - 1)(K(w) - 1) = 0, i.e. K(z)K(w) = K(z) + K(w) - 1 (P_s P_s' = 0 for
     0 < s, s' < d).  Hence for every base, E_S(z)E_S(w) = (K(z) + K(w) - 1) H_Y(z) H_Y(w) mod 2 and the fold digit of D is
     M_Y + sum_{s>=1} P_s c_s,  M_Y = [z^j w^k](w-z) H_Y H_Y (the minor of the hole),  c_s = [z^j w^k](w-z)(z^s + w^s) H_Y H_Y.
  2. [P] Two defects Y = {0, m}, y = x^m: M = y^j (1+y^g)/(1+y);  c_s = y^(j-s)(1+y^g)(1+y^s)/(1+y) (s < j);  c_j = (1+y^j)(1+y^g)/(1+y);
     c_s = (y^j + y^(k-s))/(1+y) (j < s < k, zero at s = g);  c_k = (1+y^j)/(1+y).  Every term P_s c_s has valuation > p := 2^v2(m)(2^v2(g) - 1)
     whenever p < d, so THEOREM: every section over a two-defect base {m0, m0 + m} has depth exactly p on every window with p < d, at every N.
     Identity checked for all m, j, k at N = 32 and for m in {1, 2, 3, 8, 16, 24} at N = 64; no interfering term in the range d/2 <= p < d.
  3. [P] Carry of two rulers: with C_a = 2/(1 - zeta^(2^a)) = prod_(c=a)^(n-2) (1 + zeta^(2^c)) the 0/1 lift of P_s (a = v2(s)),
     C_a C_b / 2 = i prod_(c=a)^(n-3)(1 + zeta^(2^c)) prod_(c=b)^(n-3)(1 + zeta^(2^c)) = (x+1)^(d - 2^a - 2^b) (1 + (x+1)^(d/2)) mod 2
     (i = zeta^(d/2) = 1 + (x+1)^(d/2) mod 2, (1 + i)^2 = 2i).  Checked for all a <= b at N = 32..256.  So e_s e_s' = 2 (Q_(ab) + P_s b_s' + b_s P_s')
     mod 4 on the complete section (b_s the carry digits of 9.48): every mod-4 quadratic in the records is a combination of rulers.
  4. [T] Carry layer of the Frobenius base from the calculus: the single-flip column for the flip at zeta^m is x^m D2(Z/d minus {0, d/2, m}) mod 2;
     ranks by window gap at N = 32: g = 4: 7 or 9, g = 8: 4 or 5, g = 12: 7; at N = 64 the only windows where D = 0 mod 4 is reachable are
     (j, k) = (7, 23) and (8, 24) (gap 16, rank 6, all-plus depth 58), matching the 32 = 16 bases x 2 windows consistent cases of the 496-base run.

Runtime: about 1 minute.
"""
import math, random, time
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
def geo(m, L, d):
    out = [0]*d
    for q in range(L): out[(m*q) % d] ^= 1
    return out
t0 = time.time()
# ---- 1. ruler kernel
for N in (32, 64, 128):
    d = N//2; P = {s: binom_pow(d, d - (d if s == 0 else 2**v2(s))) for s in range(d)}
    assert esf2(list(range(d)), d)[:d] == [P[s] for s in range(d)]
    for s in range(1, d):
        for sp in range(1, d): assert not any(mul2(P[s], P[sp], d))
print("claim 1: (K(z)-1)(K(w)-1) = 0 at N = 32, 64, 128  [%.0fs]" % (time.time()-t0))
# ---- 2. two-defect closed forms and the theorem's no-interference check
def check_two_defect(N, ms):
    d = N//2; P = {s: binom_pow(d, d - (d if s in (0, d) else 2**v2(s))) for s in range(d+1)}; ident = 0
    for m in ms:
        S = [r for r in range(d) if r not in (0, m)]; E = esf2(S, d); t = len(S)
        for j in range(1, t):
            for k in range(j+1, t+1):
                g = k - j
                Dm = add2(mul2(E[j], E[k-1], d), mul2(E[j-1], E[k], d))
                M = mul2(xp(m*j, d), geo(m, g, d), d); terms = {}
                for s in range(1, j):
                    terms[s] = mul2(P[s], mul2(mul2(xp(m*(j-s), d), geo(m, g, d), d), add2(xp(0, d), xp(m*s, d)), d), d)
                terms[j] = mul2(P[j], mul2(geo(m, g, d), add2(xp(0, d), xp(m*j, d)), d), d)
                for s in range(j+1, k):
                    if s == g: continue
                    lo, hi = min(j, k-s), max(j, k-s); terms[s] = mul2(P[s], mul2(xp(m*lo, d), geo(m, hi-lo, d), d), d)
                terms[k] = mul2(P[k], geo(m, j, d), d)
                tot = M
                for tm in terms.values(): tot = add2(tot, tm)
                assert tot == Dm, (N, m, j, k); ident += 1
                p = 2**v2(m) * (2**v2(g) - 1)
                if p < d:
                    assert vx(M, d) == p and all(vx(tm, d) > p for tm in terms.values()), (N, m, j, k)
                    assert vx(Dm, d) == p
    return ident
n32 = check_two_defect(32, range(1, 16)); n64 = check_two_defect(64, [1, 2, 3, 8, 16, 24])
print("claim 2: two-defect per-term closed forms exact (%d windows at N = 32, %d at N = 64); depth = p on every window with p < d  [%.0fs]" % (n32, n64, time.time()-t0))
# ---- 3. carry of two rulers and the mod-4 product formula
for N in (32, 64, 128, 256):
    Z = make(N); d = Z['d']; n = d.bit_length()
    for a in range(0, n-1):
        for b in range(a, n-1):
            prod = Z['zmul'](binom_pow(d, d - 2**a), binom_pow(d, d - 2**b)); assert all(c % 2 == 0 for c in prod)
            q = [(c // 2) % 2 for c in prod]
            pred = binom_pow(d, d - 2**a - 2**b) if 2**a + 2**b <= d else [0]*d
            if 2**b == d//2: pred = add2(pred, binom_pow(d, d - 2**a))
            assert q == pred, (N, a, b)
            # product formula C_a = prod (1 + zeta^(2^c))
            Ca = Z['ONE']
            for c in range(a, n-1): Ca = Z['zmul'](Ca, Z['zadd'](Z['ONE'], Z['zpow'](2**c)))
            assert Ca == binom_pow(d, d - 2**a)
print("claim 3a: Q_ab = (x+1)^(d-2^a-2^b)(1 + (x+1)^(d/2)) and C_a = prod(1 + zeta^(2^c)) at N = 32..256  [%.0fs]" % (time.time()-t0))
random.seed(1)
for N in (32, 64):
    Z = make(N); d = Z['d']; E = Z['esf'](list(range(d)))
    P = {s: binom_pow(d, d - 2**v2(s)) for s in range(1, d)}
    B = {s: [((c - l) // 2) % 2 for c, l in zip(E[s], P[s])] for s in range(1, d)}
    Q = {}
    for s in range(1, d):
        for sp in range(1, d):
            a, b = sorted((v2(s), v2(sp)))
            key = (a, b)
            if key not in Q:
                q = binom_pow(d, d - 2**a - 2**b) if 2**a + 2**b <= d else [0]*d
                if 2**b == d//2: q = add2(q, binom_pow(d, d - 2**a))
                Q[key] = q
    for _ in range(200):
        s = random.randint(1, d-1); sp = random.randint(1, d-1)
        prod = Z['zmul'](E[s], E[sp]); lhs = [(c // 2) % 2 for c in prod]
        assert lhs == add2(add2(Q[tuple(sorted((v2(s), v2(sp))))], mul2(P[s], B[sp], d)), mul2(B[s], P[sp], d))
print("claim 3b: e_s e_s' = 2(Q + P_s b_s' + b_s P_s') mod 4 on the complete section, 200 random pairs at N = 32, 64  [%.0fs]" % (time.time()-t0))
# ---- 4. carry layer of the Frobenius base
def rank_consistent(cols, kappa, d):
    t = len(cols); rows = []
    for i in range(d):
        rows.append(sum((cols[m][i] & 1) << m for m in range(t)) | ((kappa[i] & 1) << t))
    rank = 0
    for c in range(t):
        piv = next((r for r in range(rank, d) if (rows[r] >> c) & 1), None)
        if piv is None: continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for r in range(d):
            if r != rank and (rows[r] >> c) & 1: rows[r] ^= rows[rank]
        rank += 1
    return rank, not any(rows[r] == 1 << t for r in range(rank, d))
summary = {}
for N in (32, 64):
    Z = make(N); d = Z['d']; base = [r for r in range(d) if r not in (0, d//2)]; t = len(base)
    Ex = Z['esf'](base); G3 = {m: esf2([r for r in base if r != m], d) for m in base}
    ranks = {}; cons = []
    for j in range(1, t):
        for k in range(j+1, t+1):
            if (k - j) % 4: continue
            D = Z['D'](Ex, j, k-1); kappa = [(c // 2) % 2 for c in D]
            cols = []
            for m in base:
                G = G3[m]; gg = lambda i: G[i] if 0 <= i < len(G) else [0]*d
                col = add2(mul2(gg(j), gg(k-2), d), mul2(gg(j-2), gg(k), d)); cols.append(col[-m:] + col[:-m])
            r, c = rank_consistent(cols, kappa, d); ranks[(k-j, r)] = ranks.get((k-j, r), 0) + 1
            if c: cons.append((j, k, Z['vpi'](D), r))
    summary[N] = (dict(sorted(ranks.items())), cons)
assert summary[32][1] == [] and summary[64][1] == [(7, 23, 58, 6), (8, 24, 58, 6)], summary
assert summary[32][0] == {(4, 7): 6, (4, 9): 4, (8, 4): 2, (8, 5): 4, (12, 7): 2}
print("claim 4: Frobenius carry layer: N=32 ranks %s, no reachable zero mod 4; N=64 reachable only at (7,23), (8,24) with rank 6  [%.0fs]" % (summary[32][0], time.time()-t0))
print("claims 1-4 hold: the fold digit of every base is linear in the ruler kernel, two-defect depths are a theorem below d, and the carry of two rulers is a ruler")
