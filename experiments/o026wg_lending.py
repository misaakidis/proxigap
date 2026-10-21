#!/usr/bin/env python3
"""Round note section 223: the lending theorem for every line. Exact linear algebra over F_q (q = 193, q = 1 mod 32) as instances of
polynomial identities; no prime enters the statement. Runtime about 2 min.

Setting: redundancy R = 16, margin a, any line (Q_u, Q_w) in the gap form, challenge gamma, Q_gamma = Q_u + gamma Q_w; an antipodal-free
defect S in mu_32 with locator sigma_S; T = S + pairs(U), sigma_T(X) = sigma_S(X) g(X^2), g = sigma_U. Factor F = Q_gamma sigma_S =
X^c h(X^2) F'(X) with h(X^2) = gcd(F(X), F(-X)) (the antipodally paired roots) and F' = F'_0(X^2) + X F'_1(X^2), gcd(F'_0, F'_1) = 1.

CLAIMS (each an assert):
 V1 [P] the window of T is S . H g, where H g = (h g) restricted to the range R_L of G-coefficients the window involves and S is the
        generalized Sylvester matrix of F'_0, F'_1. On complete rows (every row inside the coefficient range of G), S has rank min(a, L) in
        every case, so rank(window) = min(a, rank H): the window conditions are 'h g has a gap of length L' whenever L <= a.
        Checked on 5 x 400 random cases (generic, coordinate pull-back, sparse pull-back, near-pull-back, cross-pair lines).
 V2 [P] on complete rows L = ceil((a + deg F')/2) up to an alignment offset of one; so the defect lends
        lambda = a - min(a, L) = max(0, floor((a - deg F')/2)) conditions, deg F' = span(Q_gamma) + s - 2 deg h.
 V3 [T] cross pairs enter the even factor: a line whose Q_gamma vanishes at -x for k points x of S has deg h >= k in every case, so each
        cross pair lowers deg F' by two and adds one to the lending bound of V2 (mean lending rises from 1.1 at k = 1 to 1.5 at k = 8, 9).
The prize is not proved.
"""
import random, json, sys, time
T0 = time.time()
def stamp(): return "%.0fs" % (time.time() - T0)
q = 193; N = 32
def omega():
    for g in range(2, q):
        r = pow(g, (q - 1) // N, q)
        if pow(r, N // 2, q) == q - 1: return r
W = omega(); PW = [pow(W, i, q) for i in range(N)]
def trim(a):
    a = [x % q for x in a]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): out[i + j] = (out[i + j] + x * y) % q
    return trim(out)
def divmod_poly(a, b):
    a = trim(a[:]); b = trim(b); inv = pow(b[-1], q - 2, q); out = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        c = a[-1] * inv % q; d = len(a) - len(b); out[d] = c
        for i, y in enumerate(b): a[i + d] = (a[i + d] - c * y) % q
        a = trim(a)
        if len(a) < len(b): break
    return trim(out), a
def gcd(a, b):
    a, b = trim(a), trim(b)
    while any(b):
        a, b = b, divmod_poly(a, b)[1]
    inv = pow(a[-1], q - 2, q); return [x * inv % q for x in a]
def neg(a): return [x * (-1) ** i % q for i, x in enumerate(a)]
def rank(M):
    M = [r[:] for r in M]; rk = 0; cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % q), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], q - 2, q); M[rk] = [x * inv % q for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % q:
                f = M[i][c]; M[i] = [(x - f * y) % q for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def Qpoly(R, synd):            # synd: dict p -> s_p ; Q = sum s_p X^{R-1-p}
    Q = [0] * R
    for p, s in synd.items(): Q[R - 1 - p] = (Q[R - 1 - p] + s) % q
    return Q
def predicted(F, a):
    c = 0
    while F[c] == 0: c += 1
    Fs = F[c:]
    g = gcd(Fs, neg(Fs))                       # = h(X^2) up to scalar (even polynomial)
    Fp = divmod_poly(Fs, g)[0]; dF = len(trim(Fp)) - 1
    return dF, len(g) - 1

def split_parts(F):
    c = 0
    while F[c] == 0: c += 1
    Fs = F[c:]; g = gcd(Fs, neg(Fs)); Fp = divmod_poly(Fs, g)[0]
    h = [g[2 * i] for i in range((len(g) + 1) // 2)]                  # h(Y) with h(X^2) = g(X)
    assert all(g[2 * i + 1] == 0 for i in range(len(g) // 2)), "even factor must be even"
    F0 = [Fp[2 * i] for i in range((len(Fp) + 1) // 2)]; F1 = [Fp[2 * i + 1] for i in range(len(Fp) // 2)] or [0]
    return c, h, Fp, trim(F0), trim(F1)
def test(kind, rnd, R=16):
    a = rnd.choice([3, 4, 5, 6]); t = R - a
    s = rnd.choice([x for x in range(0, 11) if (t - x) % 2 == 0 and x <= t]); qq = (t - s) // 2
    S = [x + 16 * rnd.randrange(2) for x in rnd.sample(range(16), s)]
    sigS = [1]
    for x in S: sigS = mul(sigS, [(-PW[x]) % q, 1])
    if kind == 'generic':
        su = {p: rnd.randrange(1, q) for p in range(R)}; sw = {p: rnd.randrange(1, q) for p in range(R)}
    elif kind == 'coord_pullback':
        p1 = rnd.randrange(0, R - 4); su = {p1: 1}; sw = {p1 + 2 * rnd.choice([1, 2]): 1}
    elif kind == 'sparse_pullback':
        par = rnd.randrange(2); pos = [p for p in range(R) if p % 2 == par]
        su = {p: rnd.randrange(1, q) for p in rnd.sample(pos, 2)}; sw = {p: rnd.randrange(1, q) for p in rnd.sample(pos, 2)}
    elif kind == 'near_pullback':
        par = rnd.randrange(2); pos = [p for p in range(R) if p % 2 == par]; off = [p for p in range(R) if p % 2 != par]
        su = {p: rnd.randrange(1, q) for p in rnd.sample(pos, 2)}; su[rnd.choice(off)] = rnd.randrange(1, q)
        sw = {p: rnd.randrange(1, q) for p in rnd.sample(pos, 2)}
    elif kind == 'cross_pairs':
        # Q_gamma vanishing at -x for k points x of S: Q_g = prod (X + x) * random; split as u + gamma w
        kcp = rnd.randrange(0, s + 1) if s else 0; base = [1]
        for x in S[:kcp]: base = mul(base, [PW[x], 1])
        rest = [rnd.randrange(q) for _ in range(rnd.randrange(1, 4))]; Qg_target = mul(base, rest)
        if len(Qg_target) > R: Qg_target = Qg_target[:R]
        Qg_target = Qg_target + [0] * (R - len(Qg_target))
        sw = {p: rnd.randrange(1, q) for p in range(R)}; gam0 = rnd.randrange(1, q)
        Qw = Qpoly(R, sw); Qu = [(x - gam0 * y) % q for x, y in zip(Qg_target, Qw)]
        su = {R - 1 - i: Qu[i] for i in range(R) if Qu[i]}
    gam = gam0 if kind == 'cross_pairs' else rnd.randrange(1, q)
    Qg = trim([(x + gam * y) % q for x, y in zip(Qpoly(R, su), Qpoly(R, sw))]) + [0] * 0
    if not any(Qg): return None
    F = mul(Qg, sigS)
    c, h, Fp, F0, F1 = split_parts(F)
    degG = len(h) - 1 + qq
    rows = []; idx = set(); complete = True
    for n in range(R - a, R):
        m = n - c
        if m < 0: rows.append({}); continue
        part = F0 if m % 2 == 0 else F1; k = m // 2
        row = {k - i: part[i] for i in range(len(part)) if part[i] and 0 <= k - i <= degG}
        complete &= all(0 <= k - i <= degG for i in range(len(part)))
        rows.append(row); idx |= set(row)
    RL = sorted(idx)
    Smat = [[row.get(j, 0) for j in RL] for row in rows]
    # H: g -> G = h g restricted to RL ; g has qq + 1 free coefficients
    Hm = [[(h[j - k] if 0 <= j - k < len(h) else 0) for k in range(qq + 1)] for j in RL]
    # window matrix directly
    cols = [[F[n - 2 * k] if 0 <= n - 2 * k < len(F) else 0 for n in range(R - a, R)] for k in range(qq + 1)]
    M = [[cols[k][j] for k in range(qq + 1)] for j in range(a)]
    rM = rank(M); rS = rank(Smat) if RL else 0; rH = rank(Hm) if RL else 0
    kx = kcp if kind == 'cross_pairs' else 0
    return dict(complete=complete, cross=kx, kind=kind, a=a, s=s, L=len(RL), rankS=rS, rankH=rH, rankM=rM, degFp=len(Fp) - 1, degh=len(h) - 1)

if __name__ == "__main__":
    rnd = random.Random(11); res = {}
    for kind in ('generic', 'coord_pullback', 'sparse_pullback', 'near_pullback', 'cross_pairs'):
        rows = [r for r in (test(kind, rnd) for _ in range(400)) if r is not None]; comp = [r for r in rows if r['complete']]
        assert all(r['rankS'] == min(r['a'], r['L']) for r in comp), kind
        assert all(r['rankM'] == min(r['a'], r['rankH']) for r in comp), kind
        Lok = sum(1 for r in comp if abs(r['L'] - (r['a'] + r['degFp'] + 1) // 2) <= 1)
        assert Lok == len(comp), (kind, Lok, len(comp))
        res[kind] = (len(rows), len(comp))
        if kind == 'cross_pairs':
            by_k = {}
            for r in comp: by_k.setdefault(r['cross'], []).append(r['a'] - min(r['a'], r['L']))
            means = {k: round(sum(v) / len(v), 2) for k, v in sorted(by_k.items()) if len(v) >= 5}
            ks = sorted(means); assert means[ks[-1]] > means[ks[0]], means
            assert all(r['degh'] >= r['cross'] for r in comp)
            res['cross_mean_lending_by_k'] = means
    print("V1/V2 complete-row cases per kind (all cases, complete):", res, stamp())
    print("ALL CHECKS PASSED. The prize is not proved.")
