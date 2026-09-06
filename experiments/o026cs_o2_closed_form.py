"""O026 §109 — O2 (the section-free uniform bound) in closed form, and the two-term scan.

Setting: RS[F, L, k] on the smooth domain L = mu_n (p = 1 mod n), agreement s = k + a (delta = 1 - rho - a/n), T = L \ S,
|T| = t = n - k - a.  All functions on L are polynomials of degree < n; V_T(X) = prod_{x in T}(X - x) = sum_i (-1)^i e_i(T) X^{t-i}.

(a) SYNDROME [P]: f|_S extends to a codeword  <=>  the top a coefficients (degrees n-1..n-a) of V_T(X) f(X) mod (X^n - 1) vanish.
    Writing the high part F_c(X) = sum_{u<n-k} c_{k+u} X^u (codeword coefficients drop out):
        s_j(f, T) = sum_{i=0}^{t} (-1)^i e_i(T) c_{k+a-1-j+i},   j = 0..a-1      (a consecutive windows of c against the records).
(b) THE ARRANGEMENT [P]: W_T := {c in F^{n-k} : s_j(c,T) = 0 for all j} has codimension a; the delta-close set is B = U_T W_T;
    for a line l = {c1 + gamma c2} with no rank-0 T (not correlated-close), Bad(l) = {gamma : c1 + gamma c2 in B}, each W_T
    contributes at most one gamma, and  |Bad(l)| = #{T pierced} / <fibre>  (item 67's identity), fibre(gamma) = #{T : c1+gamma c2 in W_T}.
(c) THE MONOMIAL LINE [P]: c1 = e_{k+m}, c2 = e_k gives s(c2) = (0,..,0,1), s_j(c1) = ±e_{m-a+1+j}(T): pierced <=> e_{m-a+1..m-1}(T) = 0,
    certificate = -/+ e_m(T): the staircase census is the coordinate line of the arrangement.
(d) GENERIC LINES: the a-1 proportionality minors are independent conditions, expected pierced count C(n,t)/p^{a-1}; the threat is
    structured lines (R527).  SCAN at (n,k,a) = (16,8,3), (16,8,4) over p = 97: all monomial lines and all two-term lines
    c1 = x^{k+m} + lambda x^{k+m'} against c2 = x^k (and the transposed family): max census vs the monomial maximum (R527: 4, 4).
"""
import itertools, random, math, sys
random.seed(5)
p = 97; n = 16; assert (p-1) % n == 0
g = next(x for x in range(2, p) if pow(x, n, p) == 1 and pow(x, n//2, p) != 1); L = [pow(g, i, p) for i in range(n)]
def records(T):
    E = [1] + [0]*len(T)
    for x in T:
        for i in range(len(T), 0, -1): E[i] = (E[i] + E[i-1]*x) % p
    return E                                                   # e_i(T)
def polymulmod(a, b):
    c = [0]*n
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: c[(i+j) % n] = (c[(i+j) % n] + x*y) % p
    return c
def V(T):
    c = [1] + [0]*(n-1)
    for t in T: c = polymulmod(c, [(-t) % p, 1] + [0]*(n-2))
    return c
def syn_direct(f, T, a): c = polymulmod(V(T), f); return [c[n-1-j] for j in range(a)]
def syn_window(chigh, E, a, k):   # chigh[u] = c_{k+u}
    t = len(E)-1; out = []
    for j in range(a):
        out.append(sum(((-1)**i)*E[i]*chigh[a-1-j+i] for i in range(t+1) if 0 <= a-1-j+i < len(chigh)) % p)
    return out
# (a) window identity
for k, a in ((8, 3), (8, 4), (4, 4)):
    t = n-k-a
    for _ in range(100):
        f = [random.randrange(p) for _ in range(n)]; T = random.sample(L, t)
        assert syn_direct(f, T, a) == syn_window(f[k:], records(T), a, k)
print("(a) s_j(f,T) = sum_i (-1)^i e_i(T) c_{k+a-1-j+i}: the syndromes are windows of the high coefficients against the records [P, checked]")
# (b),(c),(d): census scan
def census(c1, c2, k, a, Es):
    vals = {}; 
    for T, E in Es:
        s1, s2 = syn_window(c1, E, a, k), syn_window(c2, E, a, k)
        if all(x == 0 for x in s2):
            if all(x == 0 for x in s1): return None       # rank 0: correlated agreement, not an attack
            continue
        j = next(i for i, x in enumerate(s2) if x); gam = (-s1[j]*pow(s2[j], -1, p)) % p
        if all((s1[i] + gam*s2[i]) % p == 0 for i in range(a)): vals[gam] = vals.get(gam, 0) + 1
    return vals
for k, a in ((8, 3), (8, 4)):
    t = n-k-a; Es = [(T, records(list(T))) for T in itertools.combinations(L, t)]
    hi = n-k
    # monomial lines
    mono = {}
    for m1 in range(hi):
        for m2 in range(hi):
            if m1 == m2: continue
            c1 = [0]*hi; c1[m1] = 1; c2 = [0]*hi; c2[m2] = 1
            v = census(c1, c2, k, a, Es)
            if v is not None: mono[(m1, m2)] = (len(v), sum(v.values()))
    mmax = max(v[0] for v in mono.values())
    # coordinate line check of (c): pierced <=> gap, certificate = ±e_m
    c2 = [0]*hi; c2[0] = 1
    for m in range(a, hi):
        c1 = [0]*hi; c1[m] = 1; v = census(c1, c2, k, a, Es)
        if v is None: continue
        direct = {}
        for T, E in Es:
            if all(E[i] == 0 for i in range(m-a+1, m)) and m <= t and E[m]:
                gam = ((-1)**(m+1)*E[m]) % p; direct[gam] = direct.get(gam, 0) + 1
        assert v == direct, (m, v, direct)
    # two-term lines c1 = x^{k+m} + lam x^{k+m'}, c2 = x^k ; and transposed
    best2 = (0, None)
    for m1, m2 in itertools.combinations(range(1, hi), 2):
        for lam in range(1, p):
            c1 = [0]*hi; c1[m1] = 1; c1[m2] = lam; c2 = [0]*hi; c2[0] = 1
            v = census(c1, c2, k, a, Es)
            if v is not None and len(v) > best2[0]: best2 = (len(v), (m1, m2, lam, 'c2=x^k'))
            v = census(c2, c1, k, a, Es)
            if v is not None and len(v) > best2[0]: best2 = (len(v), (m1, m2, lam, 'transposed'))
    # random lines
    rmax = 0
    for _ in range(300):
        c1 = [random.randrange(p) for _ in range(hi)]; c2 = [random.randrange(p) for _ in range(hi)]
        v = census(c1, c2, k, a, Es); rmax = max(rmax, 0 if v is None else len(v))
    exp_generic = math.comb(n, t)/p**(a-1)
    print(f"(d) (n,k,a)=({n},{k},{a}): monomial lines max census {mmax} (R527: {4}); two-term lines max {best2[0]} at {best2[1]}; random lines max {rmax} (generic expectation C(n,t)/p^(a-1) = {exp_generic:.2f})")
    assert mmax == 4
print("(c) coordinate line: pierced <=> e_{m-a+1..m-1}(T) = 0, certificate ±e_m(T) [P, checked]")
print("OK")
