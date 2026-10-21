#!/usr/bin/env python3
"""Round note section 213: the tie lemma for every pencil. Exact arithmetic in Z[zeta_N] (N a power of two, elements are integer
vectors modulo X^{N/2} + 1) with Laurent polynomials in the torus parameters; no prime and no field size enters. Runtime about 5 s.

Gap form: for a word f with syndromes s_p, row j < a of the window is E_j(f)(T) = sum_p s_p (-1)^{t-p+j} e_{t-p+j}(T), a LINEAR WINDOW
L = sum_{m in S} beta_m e_m. T is bad or degenerate iff the 2 x a matrix M(T) = [E_j(u); E_j(w)] has rank <= 1.

CLAIMS (each an assert):
 V1 [P] shift lemma for linear windows: for a core B and a one-parameter tie X(y) = {x_i y^{v_i}} (v_i != 0), the top and bottom
        y-coefficients of L(B + X(y)) are x^{S+} L^{(n+)}(B) and x^{S-} L^{(n-)}(B), L^{(k)} = sum beta_m e_{m-k}
        (200 random cores, ties and windows).
 V2 [P] initial form of a linear window on a torsion coset: for a generic weight w the w-leading form of L on x_i = omega_i y^{u_i} is
        (sum_{m in S*} beta_m kappa_m) y^{chi*}, S* = argmax_{m in S} F_w(m), F_w(m) = top-m weight sum, kappa_m = prod_{groups above}
        e_|G|(omega_G) * e_r(omega_{G_m}); all m in S* have the same top-m character sum (300 random cosets with ties, coset patterns
        and random windows; exact agreement, including every case where the predicted coefficient vanishes).
 V3 [P] the class coset (sum u_i = 0) lies in L = e_t - (prod omega) e_0 and every generic weight sees the charge S* = {0, t}.
 V4 [P] tropical rank one: on every coset of bad-or-degenerate sets the w-degree matrix of M is tropically rank one with a rank-one
        zero pattern. Antipodal unions (t = 6, a = 2, all 28 coordinate lines): exactly the 12 lines with p = q (mod 2) have rank
        <= 1 identically, all pass the tropical test, and the other 16 fail it (negative control): here the test is exact.
 V5 [P] Segre splitting on product families: the hidden-monomial line (u = d5 + d6, w = d9, N = 32, t = 12, mu_4-coset ties) has
        every tie active (window direction fixed at row 1, challenge moving); the line u = d2 + d3, w = d4 (N = 16, t = 8, mu_4 ties)
        has every tie silent (u-row identically zero, challenge 0).
The prize is not proved.
"""
import itertools, random, time, sys
import numpy as np

T0 = time.time()
def stamp(): return "%.0fs" % (time.time() - T0)

class Cyc:
    def __init__(self, N): self.N = N; self.H = N // 2
    def zeta(self, e):
        e %= self.N; v = np.zeros(self.H, dtype=object)
        if e < self.H: v[e] = 1
        else: v[e - self.H] = -1
        return v
    def one(self): return self.zeta(0)
    def mul(self, a, b):
        c = np.convolve(a, b); r = c[:self.H].copy(); r[:self.H - 1] -= c[self.H:]; return r
    def isz(self, a): return not any(a)

def lp_add(P, Q, sign=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R[k] + sign * v if k in R else sign * v
        if not any(R[k]): del R[k]
    return R
def lp_mul(C, P, Q):
    R = {}
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            k = tuple(a + b for a, b in zip(k1, k2)); v = C.mul(v1, v2)
            R[k] = R[k] + v if k in R else v
    return {k: v for k, v in R.items() if any(v)}
def lp_scale(C, c, P): return {k: C.mul(c, v) for k, v in P.items() if any(C.mul(c, v))}

def elem(C, pts, dim):
    """pts: list of (omega exponent, character tuple); returns [e_0, ..., e_t] as Laurent polynomials."""
    z = tuple([0] * dim); E = [{z: C.one()}]
    for o, u in pts:
        mono = {tuple(u): C.zeta(o)}; new = [dict(E[0])]
        for m in range(1, len(E) + 1):
            term = lp_mul(C, mono, E[m - 1]); new.append(lp_add(E[m], term) if m < len(E) else term)
        E = new
    return E

def window(C, E, beta):
    """beta: dict m -> Z[zeta] element; L = sum beta_m e_m (e_m = 0 outside [0, t])."""
    L = {}
    for m, b in beta.items():
        if 0 <= m < len(E): L = lp_add(L, lp_scale(C, b, E[m]))
    return L

def lead(P, w):
    if not P: return None, None
    d = max(sum(a * b for a, b in zip(k, w)) for k in P)
    return d, {k: v for k, v in P.items() if abs(sum(a * b for a, b in zip(k, w)) - d) < 1e-9}

# ---------------------------------------------------------------- V1 shift lemma
def V1(trials=200, seed=1):
    rnd = random.Random(seed); C = Cyc(16); n = 0
    for _ in range(trials):
        nb = rnd.randint(2, 6); nx = rnd.randint(1, 4)
        B = [(rnd.randrange(16), (0,)) for _ in range(nb)]
        v = [rnd.choice([-3, -2, -1, 1, 2, 3]) for _ in range(nx)]; xo = [rnd.randrange(16) for _ in range(nx)]
        X = [(xo[i], (v[i],)) for i in range(nx)]
        t = nb + nx; S = rnd.sample(range(t + 1), rnd.randint(1, 3)); beta = {m: C.zeta(rnd.randrange(16)) * rnd.choice([1, 2, -1]) for m in S}
        L = window(C, elem(C, B + X, 1), beta)
        EB = elem(C, B, 1)
        npos = sum(1 for x in v if x > 0); nneg = nx - npos
        for k, sgn, n_sh in ((max, 1, npos), (min, -1, nneg)):
            ext = sum(x for x in v if (x > 0) == (sgn > 0))
            got = L.get((ext,), np.zeros(C.H, dtype=object))
            xS = C.one()
            for i in range(nx):
                if (v[i] > 0) == (sgn > 0): xS = C.mul(xS, C.zeta(xo[i]))
            sh = window(C, EB, {m - n_sh: b for m, b in beta.items()}).get((0,), np.zeros(C.H, dtype=object))
            assert not any(got - C.mul(xS, sh)), (B, X, beta)
            n += 1
    return n

# ---------------------------------------------------------------- V2 initial form
def predict(C, groups, beta, w):
    """groups: list of (character, list of omega exponents). Returns (Fmax, chi*, coefficient, S*)."""
    order = sorted(groups, key=lambda g: -sum(a * b for a, b in zip(g[0], w)))
    pos = []                                                     # sorted positions -> (group index, offset within group)
    for gi, (u, oms) in enumerate(order):
        for r in range(len(oms)): pos.append(gi)
    def F(m): return sum(sum(a * b for a, b in zip(order[pos[i]][0], w)) for i in range(m))
    def chi(m):
        c = [0] * len(w)
        for i in range(m):
            for d in range(len(w)): c[d] += order[pos[i]][0][d]
        return tuple(c)
    def kappa(m):
        k = C.one(); i = 0
        for gi, (u, oms) in enumerate(order):
            g = len(oms)
            if i + g <= m:
                for o in oms: k = C.mul(k, C.zeta(o))
            elif i < m:
                r = m - i; er = np.zeros(C.H, dtype=object)
                for sub in itertools.combinations(oms, r):
                    z = C.one()
                    for o in sub: z = C.mul(z, C.zeta(o))
                    er = er + z
                k = C.mul(k, er)
            i += g
        return k
    Fs = {m: F(m) for m in beta}; Fmax = max(Fs.values()); Sst = [m for m in beta if abs(Fs[m] - Fmax) < 1e-9]
    chis = {chi(m) for m in Sst}; assert len(chis) == 1, "generic weight: equal F implies equal character sum"
    coef = np.zeros(C.H, dtype=object)
    for m in Sst: coef = coef + C.mul(beta[m], kappa(m))
    return Fmax, chis.pop(), coef, Sst

def V2(trials=300, seed=2):
    rnd = random.Random(seed); C = Cyc(16); match = vanish = 0
    for _ in range(trials):
        dim = 2; t = 8; groups = []; left = t; chars = set()
        while left > 0:
            g = min(left, rnd.choice([1, 1, 2, 2, 4]))
            while True:
                u = (rnd.randint(-2, 2), rnd.randint(-2, 2))
                if u not in chars: chars.add(u); break
            if g in (2, 4) and rnd.random() < 0.5:
                o = rnd.randrange(16); oms = [o + 16 // g * k for k in range(g)]      # coset pattern: e_r = 0 for 0 < r < g
            else:
                oms = rnd.sample(range(16), g)
            groups.append((u, oms)); left -= g
        pts = [(o, u) for u, oms in groups for o in oms]
        if len(set((o % 16, u) for o, u in pts)) < len(pts): continue
        S = rnd.sample(range(t + 1), rnd.randint(1, 4)); beta = {m: C.zeta(rnd.randrange(16)) * rnd.choice([1, 2, 3, -1]) for m in S}
        L = window(C, elem(C, pts, dim), beta)
        w = (rnd.gauss(0, 1), rnd.gauss(0, 1))
        Fmax, chi, coef, Sst = predict(C, groups, beta, w)
        d, lf = lead(L, w)
        if any(coef):
            assert abs(d - Fmax) < 1e-9 and list(lf.keys()) == [chi] and not any(lf[chi] - coef), (groups, beta, w)
            match += 1
        else:
            assert d is None or d < Fmax - 1e-9, (groups, beta, w)
            vanish += 1
    return match, vanish

# ---------------------------------------------------------------- V3 charge
def V3(trials=40, seed=3):
    rnd = random.Random(seed); C = Cyc(16); n = 0
    for _ in range(trials):
        t = rnd.randint(3, 7); chars = []
        while len(chars) < t - 1:
            u = (rnd.randint(-3, 3), rnd.randint(-3, 3))
            if u not in chars and u != (0, 0): chars.append(u)
        last = (-sum(u[0] for u in chars), -sum(u[1] for u in chars))
        if last in chars or last == (0, 0): continue
        chars.append(last); oms = [rnd.randrange(16) for _ in range(t)]
        pts = list(zip(oms, chars)); beta = {t: C.one(), 0: -C.zeta(sum(oms))}
        L = window(C, elem(C, pts, 2), beta); assert not L
        for _ in range(5):
            w = (rnd.gauss(0, 1), rnd.gauss(0, 1))
            Fmax, chi, coef, Sst = predict(C, [(u, [o]) for o, u in pts], beta, w)
            assert sorted(Sst) == [0, t] and chi == (0, 0) and not any(coef); n += 1
    return n

# ---------------------------------------------------------------- engine for pencils
def entries(C, E, t, a, f):
    return [window(C, E, {t - p + j: C.one() * ((-1) ** ((t - p + j) % 2)) * s for p, s in f.items()}) for j in range(a)]
def rank_le1(C, Mu, Mw):
    for j, k in itertools.combinations(range(len(Mu)), 2):
        if lp_add(lp_mul(C, Mu[j], Mw[k]), lp_mul(C, Mu[k], Mw[j]), -1): return False
    return True
def tropical_ok(Mu, Mw, w):
    a = len(Mu); du = [lead(P, w)[0] for P in Mu]; dw = [lead(P, w)[0] for P in Mw]
    Z = {(f, j) for f, d in (('u', du), ('w', dw)) for j in range(a) if d[j] is None}
    Jz = {j for j in range(a) if du[j] is None and dw[j] is None}
    Fz = {f for f, d in (('u', du), ('w', dw)) if all(x is None for x in d)}
    if Z != {(f, j) for f in Fz for j in range(a)} | {(f, j) for f in ('u', 'w') for j in Jz}: return False
    diffs = [du[j] - dw[j] for j in range(a) if du[j] is not None and dw[j] is not None]
    return all(abs(x - diffs[0]) < 1e-9 for x in diffs)

LOG = []
def V4(seed=4):
    rnd = random.Random(seed); C = Cyc(16); t, a = 6, 2; R = t + a
    oms = [rnd.randrange(8) for _ in range(3)]
    pts = []
    for i in range(3):
        ch = tuple(1 if d == i else 0 for d in range(3)); pts += [(oms[i], ch), (oms[i] + 8, ch)]
    E = elem(C, pts, 3); bad = ok = fail = 0
    for p, q in itertools.combinations(range(R), 2):
        Mu = entries(C, E, t, a, {p: 1}); Mw = entries(C, E, t, a, {q: 1})
        r1 = rank_le1(C, Mu, Mw); tr = all(tropical_ok(Mu, Mw, [rnd.gauss(0, 1) for _ in range(3)]) for _ in range(5))
        inside = all(0 <= t - x + j <= t for x in (p, q) for j in range(a))
        if r1: bad += 1; assert tr, (p, q); LOG.append((p, q, (p - q) % 2, inside))
        if tr: ok += 1
        if not r1 and not tr: fail += 1
    return bad, ok, fail

def proportional(C, P, Q):
    if set(P) != set(Q): return False
    ks = list(P)
    return all(not any(C.mul(P[ks[0]], Q[k]) - C.mul(P[k], Q[ks[0]])) for k in ks)

def V5():
    out = {}
    for (N, t, a, u, wv, M, ncos) in ((32, 12, 2, {5: 1, 6: 1}, {9: 1}, 4, 3), (16, 8, 2, {2: 1, 3: 1}, {4: 1}, 4, 2)):
        C = Cyc(N); rnd = random.Random(5); pts = []
        oms = rnd.sample(range(N // M), ncos)
        for i in range(ncos):
            ch = tuple(1 if d == i else 0 for d in range(ncos)); pts += [(oms[i] + N // M * k, ch) for k in range(M)]
        E = elem(C, pts, ncos); Mu = entries(C, E, t, a, u); Mw = entries(C, E, t, a, wv)
        assert rank_le1(C, Mu, Mw)
        row0 = (not Mu[0]) and (not Mw[0]); urow = all(not P for P in Mu)
        moving = bool(Mu[1]) and bool(Mw[1]) and not proportional(C, Mu[1], Mw[1])
        out[(N, t)] = (row0, urow, moving)
    assert out[(32, 12)][0] and not out[(32, 12)][1] and out[(32, 12)][2], out          # active: r = e_1, challenge moving
    assert out[(16, 8)][1], out                                                          # silent: u-row zero, challenge 0
    return out

if __name__ == "__main__":
    n1 = V1(); print("V1 shift lemma for linear windows: %d extreme coefficients exact" % n1, stamp()); sys.stdout.flush()
    m2, z2 = V2(); assert m2 >= 150 and z2 >= 20, (m2, z2)
    print("V2 initial form on torsion cosets: %d leading forms match, %d predicted cancellations confirmed" % (m2, z2), stamp()); sys.stdout.flush()
    n3 = V3(); print("V3 class coset: charge S* = {0, t} at %d generic weights" % n3, stamp()); sys.stdout.flush()
    bad, ok, fail = V4(); assert bad == ok == 12 and fail == 16 and all(par == 0 for _, _, par, _ in LOG), (bad, ok, fail, LOG)
    print("V4 antipodal unions, 28 coordinate lines: %d rank <= 1, %d tropical rank one, %d fail both" % (bad, ok, fail), stamp())
    o5 = V5(); print("V5 Segre types:", o5, stamp())
    print("ALL CHECKS PASSED. The prize is not proved.")
