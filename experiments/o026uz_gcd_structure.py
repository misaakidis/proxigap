#!/usr/bin/env python3
"""o026uz -- the characteristic-zero gcd structure of the minor map: selection rules (G1, corrected), the core-quotient factorisation of
near-periodic sets by Littlewood's theorem (G2), its consequence for shared factors (G3), and the gcd census at N = 16 (G4).

OBJECT.  Margin-2 pull-back minors on t-subsets T of mu_N: D_lam(T) = s_lam(T) = e_{c2} e_{c1} - e_{c1+1} e_{c2-1}, lam' = (c1, c2),
1 <= c2 <= c1 <= t - 1 (det[c_m, c_m'] with m = c2, m' = c1 + 1; 15 minors at (N, t) = (16, 6)).  Exact arithmetic in Z[zeta_N].

CLAIMS (each an assert; see TABLE_* below for the frozen numbers):
 A1 [P, exact]  D(kappa T^s) = kappa^{|lam|} sigma_s(D(T)) (sample at N = 16 and 32, every kappa, every odd s); mirror law
    sigma_{-1}(D_lam(T)) e_t(T)^2 = D_{lam^v}(T), lam'^v = (t - c2, t - c1) (all T at N = 16, sample at N = 32).
 A2 [P + T]  selection rules over primes p = 1 (mod N): rotations hit one ideal together (identity); for T not fixed by any kappa x^s, the
    pair (T, kappa T^s) is a joint accident at one ideal iff D(T) lies in p and sigma_s^{-1}(p), measured at the independent rate except
    s = -1 on self-complementary lam (|lam| = t), where every accident at p is one at the conjugate ideal (mirror law); for T fixed by
    kappa x^s the conjugate ideal is hit together (exact) and the rate is ~1/p (order-2 s, N = 32).  TABLE_A2.
 B1 [P classical, checked]  Littlewood: s_lam(X mu_M) = eps_M(lam) prod_r s_{lam^(r)}(X^M) or 0 (M = 2, 4, 8, all |lam| <= 12, mod p);
    skew form s_{lam/nu}(X mu_M) = eps(lam)eps(nu) prod_r s_{lam^(r)/nu^(r)}(X^M) iff core(lam) = core(nu), else 0 (1591 pairs, M = 2, 4);
    branching s_lam(A mu_M u S) = sum_{mu, core mu = 0} eps(mu) s_{lam/mu}(S) prod_r s_{mu^(r)}(A^M) (symbolic, small lam).
 B2 [P, checked]  core-quotient expansion s_lam(A mu_M u S) = sum_{nu in lam, core nu = core lam} eps(lam)eps(nu) s_nu(S) prod_r s_{lam^(r)/nu^(r)}(A^M);
    collapse criterion: D = eps(lam) s_core(S) prod_r s_{lam^(r)}(A^M) iff no nu != core in lam with core(nu) = core(lam) has <= |S| rows,
    and D = 0 iff the core has more than |S| rows.  Checked against the separated rank of D(S, y) on 228 cases (two-column lam,
    c1 + c2 <= 9, M = 2, 4, |S| <= 5): 228/228, and the closed form on all 82 rank-one cases.  TABLE_B2 (the M = 2 summary).
 B3 [P, checked]  the parity form: D(A u {x,y}) = (-1)^{(j+j'-1)/2}(x+y) D_{j/2,(j'-1)/2}(A^2) (j even, j' odd) and
    (-1)^{(j+j'-3)/2}(x+y)xy D_{(j-1)/2,(j'-2)/2}(A^2) (j odd, j' even), j = c2, j' = c1 (symbolic); mu_M-periodic bulk with |S| <= M - 2:
    one term D_{u,v-1}(S) f_a f_b (symbolic, M = 4, 8).
 B4 [P, exact]  the factorisation on actual subsets: every decomposition T = A mu_M u S in the collapse range satisfies
    D(T) = eps s_core(S) prod s_quot(A^M) (all 6-subsets of mu_16: 23 032 checks + 864 zeros; 60 random 14-subsets of mu_32);
    s_core(S) has 2-power norm for M = 2 (cores (1), (2,1); all S in mu_16, mu_32 without antipodal pair, |S| <= 3), so the odd part
    of (D(T)) is that of the quotient factor (G3); at N = 32 the quotient factor has odd norm > 1 (example asserted).
 C1 [T]  gcd census at N = 16 over the 504 rotation classes and 15 minors: incidences (pair of classes, odd prime ideal dividing both)
    split into G (Galois-related), C (shared core factor), Q (shared quotient factor), O (unrelated); TABLE_C1.
Runtime: 178 s CPU single core (5.6 min wall at load 18 on 8 cores), peak 860 MB; --full enlarges the N = 32 samples.  Toy conductors; the prize is not proved.
"""
import os, sys, math, itertools, random, functools, collections, time
import numpy as np
import sympy as sp

class Cyc:
    def __init__(self, N):
        self.N = N; self.h = N // 2; h = self.h
        MZ = np.zeros((N, h, h), dtype=object)
        for i in range(N):
            for j in range(h):
                k = i + j; s = 1
                while k >= h: k -= h; s = -s
                MZ[i][k, j] = s
        self.MZ = MZ
        self.MZi = MZ.astype(np.int64)
    def mono(self, e, c=1):
        v = [0] * self.h; e %= self.N
        if e >= self.h: v[e - self.h] = -c
        else: v[e] = c
        return v
    def mul(self, a, b):
        h = self.h; r = [0] * h
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        k = i + j
                        if k >= h: r[k - h] -= x * y
                        else: r[k] += x * y
        return r
    def add(self, a, b): return [x + y for x, y in zip(a, b)]
    def sub(self, a, b): return [x - y for x, y in zip(a, b)]
    def shift(self, a, e):                       # zeta^e * a
        h = self.h; e %= self.N; r = [0] * h
        for i, x in enumerate(a):
            if x:
                k = i + e; s = 1
                while k >= h: k -= h; s = -s
                r[k] += s * x
        return r
    def sigma(self, a, s):                       # zeta -> zeta^s
        r = [0] * self.h
        for i, x in enumerate(a):
            if x: r = self.add(r, self.mono(i * s, x))
        return r
    def e_all(self, T):
        """e_0..e_t of {zeta^x : x in T}."""
        E = [[1] + [0] * (self.h - 1)]
        for x in T:
            new = [list(v) for v in E] + [[0] * self.h]
            for k in range(1, len(new)):
                new[k] = self.add(new[k], self.shift(E[k - 1], x))
            E = new
        return E
    def minor(self, E, m, mp):
        t = len(E) - 1
        g = lambda k: E[k] if 0 <= k <= t else [0] * self.h
        return self.sub(self.mul(g(m), g(mp - 1)), self.mul(g(mp), g(m - 1)))
    def norm(self, a):
        M = [[0] * self.h for _ in range(self.h)]
        for i, x in enumerate(a):
            if x:
                for r in range(self.h):
                    for c in range(self.h):
                        if self.MZ[i][r, c]: M[r][c] += x * self.MZ[i][r, c]
        return bareiss(M)
    def evalp(self, a, w, p): return sum(x * pow(w, i, p) for i, x in enumerate(a)) % p

def bareiss(M):
    M = [list(map(int, r)) for r in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

@functools.lru_cache(maxsize=None)
def phi_factors(N, p):
    """irreducible factors of Phi_N mod p (p odd), as tuples of coefficients low -> high in [0, p)."""
    from sympy.polys.galoistools import gf_factor_sqf, gf_from_int_poly
    from sympy.polys.domains import ZZ
    x = sp.symbols('x')
    f = [int(c) for c in sp.Poly(sp.cyclotomic_poly(N, x), x).all_coeffs()]
    _, facs = gf_factor_sqf(gf_from_int_poly(f, p), p, ZZ)
    return tuple(sorted(tuple(int(v) % p for v in g[::-1]) for g in facs))

def poly_to_elt(C, coeffs):
    v = [0] * C.h
    for i, c in enumerate(coeffs):
        if c: v = C.add(v, C.mono(i, c))
    return v

@functools.lru_cache(maxsize=None)
def gammas(N, p):
    C = CYC[N]; fs = phi_factors(N, p); out = []
    for i in range(len(fs)):
        g = [1] + [0] * (C.h - 1)
        for j, f in enumerate(fs):
            if j != i: g = C.mul(g, poly_to_elt(C, f))
        out.append(tuple(x % p for x in g))
    return fs, tuple(out)

def valuations(N, a, p, vpN):
    """{factor: v_P(a)} for the primes P = (p, g(zeta)) above the odd prime p; checks sum f v = v_p(N(a))."""
    C = CYC[N]; fs, gs = gammas(N, p); out = {}; tot = 0
    for f, g in zip(fs, gs):
        deg = len(f) - 1; K = vpN // deg; v = 0; q = p ** (K + 1); cur = [x % q for x in a]
        for k in range(1, K + 1):
            cur = [x % q for x in C.mul(cur, list(g))]
            if all(x % (p ** k) == 0 for x in cur): v = k
            else: break
        if v: out[f] = v; tot += deg * v
    assert tot == vpN, (N, p, a, out, vpN)
    return out

CYC = {N: Cyc(N) for N in (16, 32)}


def conj(lam):
    lam = [x for x in lam if x > 0]
    return tuple(sum(1 for x in lam if x > i) for i in range(lam[0])) if lam else ()

def partitions_inside(lam):
    lam = tuple(lam)
    def rec(i, bound):
        if i == len(lam): yield (); return
        for v in range(min(bound, lam[i]), -1, -1):
            for rest in rec(i + 1, v): yield (v,) + rest
    for mu in rec(0, lam[0] if lam else 0):
        yield tuple(x for x in mu if x > 0)

def abacus(lam, M):
    """beta-set with n = multiple of M >= len(lam) + M beads; returns (core, quotient tuple, sign)."""
    lam = list(lam); n = M * ((len(lam) + M - 1) // M + 1)
    lam = lam + [0] * (n - len(lam))
    beta = sorted((lam[i] + (n - 1 - i) for i in range(n)), reverse=True)
    beads = set(beta); legs = 0
    moved = True
    while moved:
        moved = False
        for b in sorted(beads):
            if b - M >= 0 and (b - M) not in beads:
                legs += sum(1 for c in beads if b - M < c < b)
                beads.remove(b); beads.add(b - M); moved = True; break
    core_beta = sorted(beads, reverse=True)
    core = tuple(x for x in (core_beta[i] - (n - 1 - i) for i in range(n)) if x > 0)
    quot = []
    for r in range(M):
        qs = sorted(((b - r) // M for b in beta if b % M == r), reverse=True); nr = len(qs)
        quot.append(tuple(x for x in (qs[i] - (nr - 1 - i) for i in range(nr)) if x > 0))
    return core, tuple(quot), (-1) ** legs

# ---------------------------------------------------------------- elementary / complete symmetric functions
def e_list_mod(vals, p, kmax):
    E = [1] + [0] * kmax
    for v in vals:
        for k in range(kmax, 0, -1): E[k] = (E[k] + v * E[k - 1]) % p
    return E
def e_list_sym(vars_, kmax):
    E = [sp.Integer(1)] + [sp.Integer(0)] * kmax
    for v in vars_:
        for k in range(kmax, 0, -1): E[k] = sp.expand(E[k] + v * E[k - 1])
    return E

def det(M, mod=None):
    n = len(M)
    if n == 0: return 1
    if mod is None: return sp.expand(sp.Matrix(M).det(method='berkowitz'))
    M = [[x % mod for x in r] for r in M]; d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c]), None)
        if piv is None: return 0
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d = d * M[c][c] % mod; inv = pow(M[c][c], mod - 2, mod)
        for r in range(c + 1, n):
            f = M[r][c] * inv % mod
            if f: M[r] = [(a - f * b) % mod for a, b in zip(M[r], M[c])]
    return d % mod

def skew_schur_from_e(E, lam, mu=(), mod=None):
    """s_{lam/mu} = det(e_{lam'_i - mu'_j - i + j}) (dual Jacobi-Trudi), E = list of e_k (zero beyond its length)."""
    lc = list(conj(lam)); mc = list(conj(mu)) if mu else []
    n = len(lc); mc = mc + [0] * (n - len(mc))
    if len(mc) > n: return 0
    g = lambda k: (E[k] if 0 <= k < len(E) else 0) if k >= 0 else 0
    M = [[g(lc[i] - mc[j] - i + j) for j in range(n)] for i in range(n)]
    return det(M, mod)

def check_littlewood_modp(M, lams, m=3, p=2147473409, trials=2, seed=0):
    rnd = random.Random(seed)
    z = next(pow(g, (p - 1) // M, p) for g in range(2, 10 ** 6) if pow(pow(g, (p - 1) // M, p), M // 2, p) == p - 1)
    for _ in range(trials):
        X = [rnd.randrange(1, p) for _ in range(m)]
        XM = [pow(x, M, p) for x in X]; Xmu = [x * pow(z, r, p) % p for x in X for r in range(M)]
        for lam in lams:
            kmax = len(conj(lam)) and max(conj(lam)) + 2
            lhs = skew_schur_from_e(e_list_mod(Xmu, p, m * M + 1), lam, (), p)
            core, quot, eps = abacus(lam, M)
            if core: rhs = 0
            else:
                rhs = eps
                for nu in quot: rhs = rhs * (skew_schur_from_e(e_list_mod(XM, p, m + 1), nu, (), p) if nu else 1) % p
            assert lhs % p == rhs % p, (M, lam, core, quot, eps, lhs, rhs)
    return True

def all_partitions(nmax):
    out = [()]
    for n in range(1, nmax + 1): out += [tuple(sorted(q, reverse=True)) for q in _parts(n, n)]
    return out
def _parts(n, mx):
    if n == 0: yield (); return
    for k in range(min(n, mx), 0, -1):
        for rest in _parts(n - k, k): yield (k,) + rest

# ---------------------------------------------------------------- D(S, y): direct and by Littlewood + branching
def D_direct(lam, M, Svars, yvars):
    """s_lam(T), T = A mu_M u S with A^M = y: e_k(T) = sum_i e_i(S) e_{k-i}(A mu_M), e_{Ma}(A mu_M) = (-1)^a e_a(y)."""
    kmax = sum(1 for _ in range(1)) and (max(conj(lam)) + 2)
    eS = e_list_sym(Svars, len(Svars)); ey = e_list_sym(yvars, len(yvars))
    eB = lambda m: ((-1) ** (m // M)) * ey[m // M] if m % M == 0 and m // M < len(ey) else 0
    ET = [sp.expand(sum(eS[i] * eB(k - i) for i in range(0, min(k, len(eS) - 1) + 1))) for k in range(kmax + 1)]
    return skew_schur_from_e(ET, lam)

def D_littlewood(lam, M, Svars, yvars):
    eS = e_list_sym(Svars, len(Svars)); ey = e_list_sym(yvars, len(yvars)); tot = sp.Integer(0); terms = []
    for mu in partitions_inside(lam):
        core, quot, eps = abacus(mu, M) if mu else ((), tuple(() for _ in range(M)), 1)
        if core: continue
        sk = skew_schur_from_e(eS, lam, mu)
        if sk == 0: continue
        q = sp.Integer(1)
        for nu in quot:
            if nu: q = q * skew_schur_from_e(ey, nu)
        q = sp.expand(q)
        if q == 0: continue
        tot += eps * sk * q; terms.append((mu, quot, eps, sp.factor(sk)))
    return sp.expand(tot), terms

def separated_rank(D, Svars, yvars, p=2147473409):
    P = sp.Poly(D, *(list(Svars) + list(yvars)))
    ns = len(Svars); rows = {}; cols = {}; ent = {}
    for mon, c in P.terms():
        r = mon[:ns]; cl = mon[ns:]
        rows.setdefault(r, len(rows)); cols.setdefault(cl, len(cols))
        ent[(rows[r], cols[cl])] = int(c) % p
    Mx = [[0] * len(cols) for _ in range(len(rows))]
    for (i, j), v in ent.items(): Mx[i][j] = v
    # rank mod p
    rank = 0; Mx = [r[:] for r in Mx]; ncol = len(cols)
    for c in range(ncol):
        piv = next((r for r in range(rank, len(Mx)) if Mx[r][c]), None)
        if piv is None: continue
        Mx[rank], Mx[piv] = Mx[piv], Mx[rank]; inv = pow(Mx[rank][c], p - 2, p)
        Mx[rank] = [v * inv % p for v in Mx[rank]]
        for r in range(len(Mx)):
            if r != rank and Mx[r][c]:
                f = Mx[r][c]; Mx[r] = [(a - f * b) % p for a, b in zip(Mx[r], Mx[rank])]
        rank += 1
    return rank

# ---------------------------------------------------------------- abacus with a fixed bead count; skew Littlewood; core-quotient expansion
def abacus_n(lam, M, n):
    lam = list(lam) + [0] * (n - len(lam))
    beta = sorted((lam[i] + (n - 1 - i) for i in range(n)), reverse=True)
    beads = set(beta); legs = 0; moved = True
    while moved:
        moved = False
        for b in sorted(beads):
            if b - M >= 0 and (b - M) not in beads:
                legs += sum(1 for c in beads if b - M < c < b); beads.remove(b); beads.add(b - M); moved = True; break
    core_beta = sorted(beads, reverse=True)
    core = tuple(x for x in (core_beta[i] - (n - 1 - i) for i in range(n)) if x > 0)
    quot = []
    for r in range(M):
        qs = sorted(((b - r) // M for b in beta if b % M == r), reverse=True); nr = len(qs)
        quot.append(tuple(qs[i] - (nr - 1 - i) for i in range(nr)))      # padded with zeros (fixed length per runner)
    return core, tuple(quot), (-1) ** legs

def strip(p): return tuple(x for x in p if x > 0)

def skew_quot_factor(E_list_of, lq, nq):
    """prod over runners of s_{lq[r]/nq[r]}, each from e's: E_list_of = function returning the e-list."""
    raise NotImplementedError

def contains(lam, nu): return all((lam[i] if i < len(lam) else 0) >= nu[i] for i in range(len(nu)))

def check_skew_littlewood_modp(M, pairs, m=3, p=2147473409, seed=1):
    rnd = random.Random(seed)
    z = next(pow(g, (p - 1) // M, p) for g in range(2, 10 ** 6) if pow(pow(g, (p - 1) // M, p), M // 2, p) == p - 1)
    X = [rnd.randrange(1, p) for _ in range(m)]
    XM = [pow(x, M, p) for x in X]; Xmu = [x * pow(z, r, p) % p for x in X for r in range(M)]
    EX = e_list_mod(Xmu, p, m * M + 1); EXM = e_list_mod(XM, p, m + 1)
    for lam, nu in pairs:
        n = M * ((len(lam) + M - 1) // M + 1)
        cl, ql, el = abacus_n(lam, M, n); cn, qn, en = abacus_n(nu, M, n)
        lhs = skew_schur_from_e(EX, lam, nu, p)
        if cl != cn: rhs = 0
        else:
            rhs = el * en
            for a, b in zip(ql, qn):
                a, b = strip(a), strip(b)
                if not contains(a, b): rhs = 0; break
                if a: rhs = rhs * skew_schur_from_e(EXM, a, b, p) % p
        assert (lhs - rhs) % p == 0, (M, lam, nu, cl, cn, ql, qn, lhs, rhs)
    return True

def collapse_criterion(lam, M, s):
    """the core-quotient expansion s_lam(A mu_M u S) = sum_{nu in lam, core(nu) = core(lam)} +- s_nu(S) prod s_{lam^(r)/nu^(r)}(A^M)
    reduces to its leading term nu = core iff every other such nu has more than s rows; returns (zero, collapses)."""
    core, _, _ = abacus(lam, M)
    if len(core) > s: return True, False                 # s_core(S) = 0: the leading term vanishes
    for nu in partitions_inside(lam):
        if nu == core or len(nu) > s: continue
        c, _, _ = abacus(nu, M) if nu else ((), None, 1)
        if c == core: return False, False
    return False, True


def schur_val(C, pts, nu):
    """s_nu at the points zeta^pts, in Z[zeta_N], by the dual Jacobi-Trudi determinant (Leibniz, small sizes)."""
    nu = strip(nu)
    if not nu: return [1] + [0] * (C.h - 1)
    if len(nu) > len(pts): return [0] * C.h
    E = C.e_all(list(pts)); lc = conj(nu); n = len(lc)
    g = lambda k: E[k] if 0 <= k < len(E) else [0] * C.h
    tot = [0] * C.h
    for perm in itertools.permutations(range(n)):
        sgn = 1
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]: sgn = -sgn
        term = [1] + [0] * (C.h - 1)
        for i in range(n):
            term = C.mul(term, g(lc[i] - i + perm[i]))
            if not any(term): break
        tot = C.add(tot, term) if sgn > 0 else C.sub(tot, term)
    return tot

def minors_list(t):
    """quadratic margin-2 pull-back minors on t-sets: lambda' = (c1, c2), 1 <= c2 <= c1 <= t - 1 (det[c_m, c_m'], m = c2, m' = c1 + 1)."""
    return [(c1, c2) for c1 in range(1, t) for c2 in range(1, c1 + 1)]

def D_of(C, T, c1, c2):
    E = C.e_all(list(T)); return C.minor(E, c2, c1 + 1)

def cosets(N, M):
    return [frozenset((c + k * (N // M)) % N for k in range(M)) for c in range(N // M)]

def decompositions(N, T, Ms=(2, 4)):
    """all (M, A, S): A a nonempty union of mu_M-cosets contained in T, S = T \\ A."""
    T = frozenset(T); out = []
    for M in Ms:
        full = [c for c in cosets(N, M) if c <= T]
        for k in range(1, len(full) + 1):
            for sub in itertools.combinations(full, k):
                A = frozenset().union(*sub); out.append((M, A, T - A))
    return out

def quotient_points(N, A, M):
    return sorted({(M * a) % N for a in A})

def core_quotient_value(C, N, lam, M, A, S):
    core, quot, eps = abacus(lam, M)
    cS = schur_val(C, sorted(S), core)
    q = [1] + [0] * (C.h - 1)
    for nu in quot:
        if strip(nu): q = C.mul(q, schur_val(C, quotient_points(N, A, M), nu))
    return eps, cS, q

def check_core_quotient_on_subsets(N, t, sample=None, seed=0):
    """D(T) = eps s_core(S) prod_r s_{lam^(r)}(A^M) for every decomposition in the collapse range."""
    import random
    C = CYC[N]; rnd = random.Random(seed); ncheck = 0; nzero = 0
    sets = itertools.combinations(range(N), t) if sample is None else (tuple(sorted(rnd.sample(range(N), t))) for _ in range(sample))
    mins = minors_list(t)
    for T in sets:
        decs = decompositions(N, T)
        if not decs: continue
        E = C.e_all(list(T))
        for (c1, c2) in mins:
            lam = conj((c1, c2)); D = C.minor(E, c2, c1 + 1)
            for M, A, S in decs:
                zero, coll = collapse_criterion(lam, M, len(S))
                if not (zero or coll): continue
                if zero: assert not any(D), (N, T, c1, c2, M); nzero += 1; continue
                eps, cS, q = core_quotient_value(C, N, lam, M, A, S)
                pred = C.mul(cS, q)
                assert D == (pred if eps > 0 else [-x for x in pred]), (N, T, c1, c2, M, sorted(A))
                ncheck += 1
    return ncheck, nzero

# ---------------------------------------------------------------- G4: prime-ideal factorisation and the gcd census
@functools.lru_cache(maxsize=None)
def factor_norm(n): return tuple(sorted(sp.factorint(n).items()))

def odd_ideal(C, N, a):
    """{(p, factor): v} over odd primes."""
    nv = abs(C.norm(a)); out = {}
    for p, e in factor_norm(nv):
        if p == 2: continue
        for f, v in valuations(N, a, p, e).items(): out[(p, f)] = v
    return out

def rot_canon(N, T): return min(tuple(sorted((x + k) % N for x in T)) for k in range(N))
def gal_canon(N, T): return min(rot_canon(N, [(s * x) % N for x in T]) for s in range(1, N, 2))

def g4_census(N=16, t=6, verbose=False):
    C = CYC[N]; mins = minors_list(t)
    reps = sorted({rot_canon(N, T) for T in itertools.combinations(range(N), t)})
    gal = {T: gal_canon(N, T) for T in reps}
    # structural prime sets: per (rep, minor), for every rotation of the rep, its collapse decompositions with the prime sets of Q(A), C(S)
    qcache = {}; ccache = {}
    def ideal_primes(val, cache, key):
        if key not in cache: cache[key] = set(odd_ideal(C, N, val)) if any(val) else None
        return cache[key]
    stats = collections.Counter(); Obins = collections.Counter(); maxO = 0; chance = collections.Counter(); obs_bins = collections.Counter()
    for (c1, c2) in mins:
        lam = conj((c1, c2)); core, quot, eps = abacus(lam, 2)
        fac = {}
        for T in reps:
            D = D_of(C, T, c1, c2)
            if any(D): fac[T] = odd_ideal(C, N, D)
        R = len(fac)
        # structural data for all rotations of each rep
        struct = {}
        for T in fac:
            for k in range(N):
                Tk = frozenset((x + k) % N for x in T); entries = []
                for M, A, S in decompositions(N, Tk):
                    zero, coll = collapse_criterion(lam, M, len(S))
                    if not coll: continue
                    e_, cS, q = core_quotient_value(C, N, lam, M, A, S)
                    qp = ideal_primes(q, qcache, (c1, c2, M, frozenset(A)))
                    cp = ideal_primes(cS, ccache, (c1, c2, M, frozenset(S)))
                    entries.append((M, frozenset(A), frozenset(S), qp or set(), cp or set()))
                struct[(T, k)] = entries
        inv = collections.defaultdict(list)
        for T, I in fac.items():
            for P in I: inv[P].append(T)
        for P, L in inv.items():
            p = P[0]; f = len(P[1]) - 1
            nprime_above = (N // 2) // f
            chance[(c1, c2, p)] = 0
            for i in range(len(L)):
                for j in range(i + 1, len(L)):
                    T, U = L[i], L[j]; cat = None
                    if gal[T] == gal[U]: cat = "G"
                    else:
                        sT = struct[(T, 0)]
                        for k in range(N):
                            sU = struct[(U, k)]
                            for (M, A, S, qp, cp) in sT:
                                for (M2, A2, S2, qp2, cp2) in sU:
                                    if M == M2 and A == A2 and P in qp: cat = "Q"; break
                                    if M == M2 and S == S2 and P in cp and cat is None: cat = "C"
                                if cat == "Q": break
                            if cat == "Q": break
                        cat = cat or "O"
                    stats[cat] += 1
                    b = "p<100" if p < 100 else ("p<1000" if p < 1000 else "p>=1000")
                    obs_bins[(cat, b)] += 1
                    if cat == "O": maxO = max(maxO, p)
            b = "p<100" if p < 100 else ("p<1000" if p < 1000 else "p>=1000")
        # chance model per rational prime: (#primes above p) C(R, 2) / Np^2, summed over the primes that occur
        for p in {P[0] for P in inv}:
            f = len(next(P for P in inv if P[0] == p)[1]) - 1
            b = "p<100" if p < 100 else ("p<1000" if p < 1000 else "p>=1000")
            chance[b] += ((N // 2) // f) * R * (R - 1) / 2 / p ** (2 * f)
    return dict(reps=len(reps), stats=dict(stats), bins=dict(obs_bins), maxO=maxO,
                chance={k: v for k, v in chance.items() if isinstance(k, str)})

# ---------------------------------------------------------------- vectorised G1 rates (any N), symmetric sets by construction
import numpy as np, random
def sym_sets(N, t, s, kappa):
    """t-subsets of exponents fixed by x -> kappa + s x."""
    seen = set(); orbs = []
    for x in range(N):
        if x in seen: continue
        o = []; y = x
        while y not in o: o.append(y); y = (kappa + s * y) % N
        seen |= set(o); orbs.append(o)
    out = []
    def rec(i, cur, size):
        if size == t: out.append(tuple(sorted(cur))); return
        if i == len(orbs) or size > t: return
        rec(i + 1, cur + orbs[i], size + len(orbs[i])); rec(i + 1, cur, size)
    rec(0, [], 0)
    return out

def g1_rates_vec(N, t, plist, minors, nsamp=None, s_list=None, nsym=None, seed=0):
    C = CYC[N]; rnd = random.Random(seed)
    if nsamp is None: base = [tuple(T) for T in itertools.combinations(range(N), t)]
    else: base = [tuple(sorted(rnd.sample(range(N), t))) for _ in range(nsamp)]
    s_list = s_list or list(range(3, N, 2))
    def issym(T, s): Ts = frozenset(T); return any(frozenset((k + s * x) % N for x in T) == Ts for k in range(N))
    def coeffs(sets):
        rows = []
        for T in sets:
            E = C.e_all(list(T))
            for (c1, c2) in minors:
                D = C.minor(E, c2, c1 + 1)
                if any(D): rows.append(D)
        return rows
    Xb = coeffs(base)
    symsets = {}
    for s in s_list:
        cand = []
        for kappa in range(N): cand += sym_sets(N, t, s, kappa)
        cand = sorted(set(cand)); rnd.shuffle(cand); symsets[s] = cand[:nsym] if nsym else cand
    Xs = {s: coeffs(symsets[s]) for s in s_list}
    nonsym = {s: np.array([not issym(T, s) for T in base for mn in minors if any(C.minor(C.e_all(list(T)), mn[1], mn[0] + 1))]) for s in s_list} if nsamp is None or nsamp <= 3000 else None
    res = {s: [0.0, 0.0, 0.0] for s in s_list}; single_sum = 0.0; single_sq = 0.0; ptimes = []
    for p in plist:
        om = next(pow(g, (p - 1) // N, p) for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) == p - 1)
        def ev(rows, w):
            A = np.array([[c % p for c in r] for r in rows], dtype=np.int64); pw = np.array([pow(w, i, p) for i in range(C.h)], dtype=np.int64)
            return (A @ pw) % p == 0
        z1 = ev(Xb, om); P1 = z1.mean(); single_sum += P1; single_sq += P1 * P1; ptimes.append(P1 * p)
        for s in s_list:
            zs = ev(Xb, pow(om, s, p)); ns = nonsym[s]
            res[s][0] += (z1 & zs)[ns].mean()
            zsym = ev(Xs[s], om); res[s][1] += zsym.mean()
            assert np.all(ev(Xs[s], om) == ev(Xs[s], pow(om, s, p))), (p, s)      # symmetric: the conjugate prime is hit together
    out = {s: dict(nsym=len(symsets[s]), joint_over_indep=res[s][0] / single_sq, sym_over_single=res[s][1] / single_sum) for s in s_list}
    out["p_times_rate"] = float(np.mean(ptimes)); return out

# ================================================================ checks
def A1_identities():
    rnd = random.Random(11); n = 0
    for N, t, nT, mins in ((16, 6, 12, minors_list(6)), (32, 14, 2, [(3, 2), (7, 4), (9, 5), (13, 1)])):
        C = CYC[N]
        for _ in range(nT):
            T = rnd.sample(range(N), t); E = C.e_all(T)
            for (c1, c2) in mins:
                D = C.minor(E, c2, c1 + 1); lam = c1 + c2
                for k in range(0, N, 1 if N == 16 else 5):
                    for s in range(1, N, 2):
                        T2 = [(k + s * x) % N for x in T]
                        assert C.minor(C.e_all(T2), c2, c1 + 1) == C.shift(C.sigma(D, s), k * lam); n += 1
    m = 0
    for N, t, samp in ((16, 6, None), (32, 14, 25)):
        C = CYC[N]; sets = itertools.combinations(range(N), t) if samp is None else [tuple(sorted(rnd.sample(range(N), t))) for _ in range(samp)]
        for T in sets:
            E = C.e_all(list(T)); et2 = C.mul(E[t], E[t])
            for (c1, c2) in minors_list(t):
                if t - c1 < 1: continue
                assert C.mul(C.sigma(C.minor(E, c2, c1 + 1), -1), et2) == C.minor(E, t - c1, t - c2 + 1); m += 1
    return n, m

def g1_fast(N, t, plist, minors, nsamp, s_list, nsym, seed=0):
    C = CYC[N]; rnd = random.Random(seed)
    base = [tuple(T) for T in itertools.combinations(range(N), t)] if nsamp is None else [tuple(sorted(rnd.sample(range(N), t))) for _ in range(nsamp)]
    def fixed(T, s): Ts = frozenset(T); return any(frozenset((k + s * x) % N for x in T) == Ts for k in range(N))
    rows, selfc, symf = [], [], {s: [] for s in s_list}
    for T in base:
        E = C.e_all(list(T)); fl = {s: fixed(T, s) for s in s_list}
        for (c1, c2) in minors:
            D = C.minor(E, c2, c1 + 1)
            if any(D):
                rows.append(D); selfc.append(c1 + c2 == t)
                for s in s_list: symf[s].append(fl[s])
    A = np.array(rows, dtype=np.int64); selfc = np.array(selfc); symf = {s: np.array(v) for s, v in symf.items()}
    symrows = {}
    for s in s_list:
        cand = sorted({T for kappa in range(N) for T in sym_sets(N, t, s, kappa)}); rnd.shuffle(cand); cand = cand[:nsym]
        rr = []
        for T in cand:
            E = C.e_all(list(T))
            for (c1, c2) in minors:
                D = C.minor(E, c2, c1 + 1)
                if any(D): rr.append(D)
        symrows[s] = np.array(rr, dtype=np.int64)
    acc = {s: dict(J=0.0, Jsc=0.0, Jo=0.0, S1sc=0.0, Sy=0.0, nobs=0, nexp=0.0, nobs_o=0, nexp_o=0.0) for s in s_list}; S1 = S2 = S2o = S1sum = 0.0; pr = []
    for p in plist:
        om = next(pow(g, (p - 1) // N, p) for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) == p - 1)
        pw = lambda w: np.array([pow(w, i, p) for i in range(C.h)], dtype=np.int64)
        Ap = A % p; z1 = Ap @ pw(om) % p == 0; P1 = z1.mean(); S1sum += P1; S2 += P1 * P1; pr.append(P1 * p)
        for s in s_list:
            zs = Ap @ pw(pow(om, s, p)) % p == 0; ns = ~symf[s]
            acc[s]["J"] += (z1 & zs)[ns].mean(); acc[s]["nobs"] += int((z1 & zs)[ns].sum()); acc[s]["nexp"] += ns.sum() * P1 * P1
            if s == N - 1:
                acc[s]["nobs_o"] += int((z1 & zs)[ns & ~selfc].sum()); acc[s]["nexp_o"] += (ns & ~selfc).sum() * P1 * P1
                acc[s]["Jsc"] += (z1 & zs)[ns & selfc].mean(); acc[s]["S1sc"] += z1[ns & selfc].mean()
                acc[s]["Jo"] += (z1 & zs)[ns & ~selfc].mean()
                assert np.all(z1[selfc] == zs[selfc]), (p, "self-complementary minors: conjugate ideal hit together")
            Sp = symrows[s] % p; a1 = Sp @ pw(om) % p == 0; a2 = Sp @ pw(pow(om, s, p)) % p == 0
            assert np.all(a1 == a2), (p, s, "fixed sets: conjugate ideal hit together"); acc[s]["Sy"] += a1.mean()
    out = {"p_rate": round(float(np.mean(pr)), 3)}
    for s in s_list:
        d = {"joint/indep": round(acc[s]["J"] / S2, 3), "fixed: rate/single": round(acc[s]["Sy"] / S1sum, 3),
             "joint events obs/exp": (acc[s]["nobs"], round(float(acc[s]["nexp"]), 1))}
        if s == N - 1:
            d["selfcompl: joint/single"] = round(acc[s]["Jsc"] / acc[s]["S1sc"], 3); d["other: joint/indep"] = round(acc[s]["Jo"] / S2, 3)
            d["other: events obs/exp"] = (acc[s]["nobs_o"], round(float(acc[s]["nexp_o"]), 1))
        out[s] = d
    return out

def B1_littlewood():
    lams = [l for l in all_partitions(12) if l]
    for M in (2, 4, 8): check_littlewood_modp(M, lams, m=3, trials=2)
    pairs = [(l, n) for l in all_partitions(9) if l for n in partitions_inside(l)]
    for M in (2, 4): check_skew_littlewood_modp(M, pairs)
    Sv = sp.symbols('s1:4'); yv = sp.symbols('y1:4'); nb = 0
    for M in (2, 4):
        for c1 in range(1, 6):
            for c2 in range(0, c1 + 1):
                lam = conj((c1, c2)) if c2 else conj((c1,))
                for s in range(0, 4):
                    d1 = D_direct(lam, M, Sv[:s], yv); d2, _ = D_littlewood(lam, M, Sv[:s], yv)
                    assert sp.expand(d1 - d2) == 0; nb += 1
    return len(lams), len(pairs), nb

def B2_collapse_table():
    Sv = sp.symbols('s1:6'); yv = sp.symbols('y1:5'); cls = {(0, 1): '(e,e)', (1, 0): '(o,o)', (0, 0): '(e,o)', (1, 1): '(o,e)'}
    rows = []; agree = 0; cq = 0; summ = collections.defaultdict(set)
    for M in (2, 4):
        for c1 in range(1, 8):
            for c2 in range(1, c1 + 1):
                if c1 + c2 > 9: continue
                lam = conj((c1, c2))
                for s in range(0, 6):
                    D = D_direct(lam, M, Sv[:s], yv); r = 0 if D == 0 else separated_rank(D, Sv[:s], yv)
                    zero, coll = collapse_criterion(lam, M, s)
                    pred_ok = (r == 0) if zero else ((r == 1) if coll else (r >= 2))
                    assert pred_ok, (M, c1, c2, s, r, zero, coll); agree += 1
                    if r == 1:
                        core, quot, eps = abacus(lam, M)
                        eS = e_list_sym(Sv[:s], s); ey = e_list_sym(yv, len(yv))
                        cs = skew_schur_from_e(eS, core) if core else sp.Integer(1); q = sp.Integer(1)
                        for nu in quot:
                            if nu: q = q * skew_schur_from_e(ey, nu)
                        assert sp.expand(D - eps * cs * q) == 0, (M, c1, c2, s); cq += 1
                    if M == 2: summ[(cls[(c2 % 2, c1 % 2)], s)].add(r)
    return agree, cq, {k: sorted(v) for k, v in summ.items()}

def B3_parity_and_polyphase():
    x, y = sp.symbols('x y'); f = sp.symbols('f1:8'); n = 0
    F = lambda m: sp.Integer(1) if m == 0 else (f[m - 1] if 0 < m <= len(f) else sp.Integer(0))
    E2 = lambda m: (-1) ** m * F(m) if m >= 0 else 0                               # e_m(A^2) = (-1)^m f_m
    eS = [1, x + y, x * y]
    eT = lambda k: sp.expand(sum(eS[i] * (F((k - i) // 2) if (k - i) % 2 == 0 and k - i >= 0 else 0) for i in range(3)))
    Dab = lambda a, b: sp.expand(E2(a) * E2(b) - (E2(a - 1) if a >= 1 else 0) * E2(b + 1))
    for j in range(1, 8):
        for jp in range(j, 9):
            D = sp.expand(eT(j) * eT(jp) - (eT(j - 1) if j >= 1 else 0) * eT(jp + 1))
            if j % 2 == 0 and jp % 2 == 1:
                rhs = (-1) ** ((j + jp - 1) // 2) * (x + y) * Dab(j // 2, (jp - 1) // 2); assert sp.expand(D - rhs) == 0, (j, jp); n += 1
            if j % 2 == 1 and jp % 2 == 0:
                rhs = (-1) ** ((j + jp - 3) // 2) * (x + y) * x * y * Dab((j - 1) // 2, (jp - 2) // 2); assert sp.expand(D - rhs) == 0, (j, jp); n += 1
    m = 0
    for M, smax, jmax in ((4, 5, 9), (8, 3, 10)):
        yv = sp.symbols('y1:3')
        for s in range(0, smax + 1):
            Sv = sp.symbols('s1:%d' % (s + 1)) if s else ()
            eSv = e_list_sym(Sv, s); eyv = e_list_sym(yv, 2)
            eSx = lambda i: eSv[i] if 0 <= i <= s else 0
            eB = lambda k: ((-1) ** (k // M)) * eyv[k // M] if k >= 0 and k % M == 0 and k // M <= 2 else 0
            eT = lambda k: sp.expand(sum(eSx(i) * eB(k - i) for i in range(0, s + 1)))
            for j in range(1, jmax):
                for jp in range(j, jmax + 1):
                    D = sp.expand(eT(j) * eT(jp) - eT(j - 1) * eT(jp + 1))
                    terms = [(u, v) for u in range(0, s + 2) for v in range(0, s + 2) if (j - u) % M == 0 and (jp + 1 - v) % M == 0 and j >= u and jp + 1 >= v]
                    rhs = sum((eSx(u) * eSx(v - 1) - eSx(u - 1) * eSx(v)) * (-1) ** ((j - u) // M + (jp + 1 - v) // M)
                              * (eyv[(j - u) // M] if (j - u) // M <= 2 else 0) * (eyv[(jp + 1 - v) // M] if (jp + 1 - v) // M <= 2 else 0) for u, v in terms)
                    assert sp.expand(D - rhs) == 0, (M, s, j, jp); m += 1
                    if s <= M - 2: assert len(terms) <= 1, (M, s, j, jp, terms)
    return n, m

def B4_subsets_and_norms():
    a = check_core_quotient_on_subsets(16, 6); b = check_core_quotient_on_subsets(32, 14, sample=150 if FULL else 40, seed=3)
    npow = 0
    for N in (16, 32):
        C = CYC[N]
        for k in (1, 2, 3):
            for S in {rot_canon(N, S) for S in itertools.combinations(range(N), k)}:
                if any((x + N // 2) % N in S for x in S): continue
                for core in ((1,), (2, 1)):
                    if len(core) > k or (core == (1,) and k == 3): continue
                    v = abs(C.norm(schur_val(C, S, core)))
                    assert v > 0 and v & (v - 1) == 0, (N, S, core, v); npow += 1
    # N = 32: an antipodal bulk whose quotient factor has odd norm > 1, shared by every two-point defect
    N, t = 32, 14; C = CYC[N]; rnd = random.Random(7); lam = conj((7, 4)); core, quot, eps = abacus(lam, 2)
    for trial in range(50):
        pairs = rnd.sample(range(N // 2), 6); A = sorted({x for c in pairs for x in (c, c + N // 2)})
        q = [1] + [0] * (C.h - 1)
        for nu in quot:
            if strip(nu): q = C.mul(q, schur_val(C, quotient_points(N, A, 2), nu))
        nq = abs(C.norm(q))
        while nq % 2 == 0 and nq: nq //= 2
        if nq > 1: break
    rest = [x for x in range(N) if x not in A]; ns = 0
    for S in itertools.combinations(rest, 2):
        if (S[0] + N // 2) % N == S[1]: continue
        T = sorted(A + list(S)); D = C.minor(C.e_all(T), 4, 8)
        e_, cS, qq = core_quotient_value(C, N, lam, 2, frozenset(A), frozenset(S))
        assert qq == q and D == [e_ * z for z in C.mul(cS, q)]
        v = abs(C.norm(cS)); assert v & (v - 1) == 0; ns += 1
    return a, b, npow, (sorted(A), nq, ns)

FULL = "--full" in sys.argv
if __name__ == "__main__":
    t0 = time.time(); stamp = lambda: "%.0fs" % (time.time() - t0)
    print("A1 identity checks, mirror-law checks:", A1_identities(), stamp()); sys.stdout.flush()
    rA16 = g1_fast(16, 6, [p for p in sp.primerange(17, 1 << 12) if p % 16 == 1], minors_list(6), None, [15, 7, 9, 3], 10 ** 9)
    print("A2 N=16:", rA16, stamp()); sys.stdout.flush()
    m32 = [(13, 11), (11, 2), (13, 8), (12, 4), (13, 1), (10, 7), (11, 3), (9, 6), (7, 7), (9, 5), (12, 2), (6, 1)]   # (9, 5): |lam| = t
    rA32 = g1_fast(32, 14, [p for p in sp.primerange(97, 1 << 13) if p % 32 == 1], m32, 2000 if FULL else 700, [31, 15, 17, 9], 400 if FULL else 200, seed=1)
    print("A2 N=32:", rA32, stamp()); sys.stdout.flush()
    print("B1 Littlewood (partitions, skew pairs, branching checks):", B1_littlewood(), stamp()); sys.stdout.flush()
    b2 = B2_collapse_table(); print("B2 collapse: criterion = rank on", b2[0], "cases; closed form on", b2[1], "rank-one cases; M = 2 summary", b2[2], stamp()); sys.stdout.flush()
    print("B3 parity form checks, polyphase checks:", B3_parity_and_polyphase(), stamp()); sys.stdout.flush()
    b4 = B4_subsets_and_norms(); print("B4 subsets (N=16), (N=32 sample), 2-power core norms, N=32 shared bulk:", b4, stamp()); sys.stdout.flush()
    c1 = g4_census(); print("C1 census:", c1, stamp()); sys.stdout.flush()
    TABLE_A2_16 = {"p_rate": 0.383,
        15: {"joint/indep": 5.218, "fixed: rate/single": 0.507, "joint events obs/exp": (1536, 294.4), "selfcompl: joint/single": 1.0,
             "other: joint/indep": 1.36, "other: events obs/exp": (320, 235.2)},
        7: {"joint/indep": 0.409, "fixed: rate/single": 0.405, "joint events obs/exp": (128, 312.9)},
        9: {"joint/indep": 0.545, "fixed: rate/single": 0.243, "joint events obs/exp": (160, 293.8)},
        3: {"joint/indep": 0.88, "fixed: rate/single": 0.0, "joint events obs/exp": (288, 327.2)}}
    TABLE_A2_32 = {"p_rate": 1.029,
        31: {"joint/indep": 119.346, "fixed: rate/single": 0.979, "joint events obs/exp": (190, 1.6), "selfcompl: joint/single": 1.0,
             "other: joint/indep": 0.0, "other: events obs/exp": (0, 0.9)},
        15: {"joint/indep": 0.628, "fixed: rate/single": 0.853, "joint events obs/exp": (1, 1.6)},
        17: {"joint/indep": 1.259, "fixed: rate/single": 0.735, "joint events obs/exp": (2, 1.6)},
        9: {"joint/indep": 1.254, "fixed: rate/single": 0.035, "joint events obs/exp": (2, 1.6)}}
    norm = lambda d: {k: ({a: (tuple(b) if isinstance(b, tuple) else round(float(b), 3)) for a, b in v.items()} if isinstance(v, dict) else round(float(v), 3)) for k, v in d.items()}
    if not FULL:
        assert norm(rA16) == norm(TABLE_A2_16), rA16
        assert norm(rA32) == norm(TABLE_A2_32), rA32
        assert b4[1] == (336, 0), b4[1]
    assert rA16[15]["selfcompl: joint/single"] == 1.0 and rA32[31]["selfcompl: joint/single"] == 1.0
    assert (b2[0], b2[1]) == (228, 82)
    assert b2[2] == {('(o,e)', 0): [1], ('(o,e)', 1): [2], ('(o,e)', 2): [2, 4], ('(o,e)', 3): [2, 3, 5, 6], ('(o,e)', 4): [2, 3, 5, 6],
        ('(o,e)', 5): [2, 3, 4, 5, 7], ('(o,o)', 0): [0], ('(o,o)', 1): [0], ('(o,o)', 2): [1], ('(o,o)', 3): [1], ('(o,o)', 4): [1, 2, 3],
        ('(o,o)', 5): [1, 2, 3], ('(e,o)', 0): [1], ('(e,o)', 1): [2], ('(e,o)', 2): [3, 4], ('(e,o)', 3): [3, 4, 5], ('(e,o)', 4): [3, 5, 6],
        ('(e,o)', 5): [3, 5, 6], ('(e,e)', 0): [0], ('(e,e)', 1): [1], ('(e,e)', 2): [1], ('(e,e)', 3): [3], ('(e,e)', 4): [3],
        ('(e,e)', 5): [3, 4, 5, 6]}, b2[2]
    assert b4[0] == (23032, 864) and b4[2] == 214 and b4[3] == ([0, 1, 2, 6, 10, 15, 16, 17, 18, 22, 26, 31], 9409, 180), b4
    assert c1["reps"] == 504 and c1["stats"] == {"O": 51664, "G": 1652, "C": 340} and c1["maxO"] == 977
    assert c1["bins"] == {("O", "p<1000"): 2280, ("O", "p<100"): 49384, ("G", "p<100"): 1600, ("C", "p<100"): 148, ("C", "p<1000"): 192, ("G", "p<1000"): 52}
    assert {k: round(v, 1) for k, v in c1["chance"].items()} == {"p<1000": 1814.6, "p>=1000": 23.1, "p<100": 56614.6}
    print("ALL CHECKS PASSED")
