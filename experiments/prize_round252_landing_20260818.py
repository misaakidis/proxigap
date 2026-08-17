#!/usr/bin/env python3
"""R252: the landing experiment (n=16, h=8 classes) + coincidence census.

Measures, for primes p = 1 mod 16:
  A) CENSUS: for every class-vector e' in {-1,0,1}^8 \ 0 (balanced = realizable),
     the coincidence set Z(e') = {rho in F_p* : F_e'(rho) = 1}, where
     F_e' = prod_b ((w - y_b)/(w + y_b))^{e'_b}.
     -> support law (min support with Z nonempty vs the parity bound 2*pi+2)
     -> menu multiplicity m_pi(node-set) for pi = 1, 2 (max & distribution)
     -> torsion-node check (Z should avoid torsion per the tangent chain)
     -> p-stability (F-set triviality prediction for split primes)
  B) LANDING: support s=8, pi=2 nodes, shadows of size 6: interpolate A+,
     compute the 2 forced roots, measure landing rates (random nodes vs menu nodes).
"""
import sys, random, itertools, time
from collections import Counter, defaultdict

def primitive_root(p):
    fac = []
    m = p - 1; d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0: m //= d
        d += 1
    if m > 1: fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p-1)//q, p) != 1 for q in fac):
            return g

def run_census(p, n=16):
    g = primitive_root(p)
    z = pow(g, (p-1)//n, p)                    # zeta_16
    mu = [pow(z, k, p) for k in range(n)]      # mu_16
    reps = mu[:n//2]                           # class reps y_b (b=0..7); -y_b = mu[k+8]
    h = n // 2
    tors = set(mu)
    results = []   # (e', support, balanced, Z)
    m1 = Counter(); m2 = Counter()
    m1b = Counter(); m2b = Counter()
    min_sup_nonempty = None
    tors_hits = 0
    for e in itertools.product((-1,0,1), repeat=h):
        s = sum(1 for x in e if x)
        if s == 0: continue
        bal = (sum(e) == 0)
        # numerator / denominator coefficient arrays (deg <= s), monic
        N = [1]; D = [1]
        for b, x in enumerate(e):
            if x == 0: continue
            yb = reps[b]
            rN = (-yb) % p if x == 1 else yb % p    # factor (w - y) or (w + y)
            rD = yb % p if x == 1 else (-yb) % p
            N = [ (N[i] if i < len(N) else 0) for i in range(len(N)+1) ]
            # polynomial multiply by (w + c): new[i] = old[i-1] + c*old[i]
            def mul(P, c):
                Q = [0]*(len(P)+1)
                for i, a in enumerate(P):
                    Q[i]   = (Q[i] + c*a) % p
                    Q[i+1] = (Q[i+1] + a) % p
                return Q
            N = mul(N[:-1], rN)
            D = mul(D, rD)
        # P = N - D
        L = max(len(N), len(D))
        P = [ ((N[i] if i < len(N) else 0) - (D[i] if i < len(D) else 0)) % p for i in range(L) ]
        if all(c == 0 for c in P):
            continue   # F identically 1 (cannot happen for e' != 0; guard)
        Z = []
        for w in range(1, p):
            # skip poles (w = -y for e=+1 side etc.): D(w) = 0
            v = 0
            for c in reversed(P): v = (v*w + c) % p
            if v == 0:
                dv = 0
                for c in reversed(D): dv = (dv*w + c) % p
                if dv != 0:
                    Z.append(w)
        if Z:
            if min_sup_nonempty is None or s < min_sup_nonempty: min_sup_nonempty = s
            th = [w for w in Z if w in tors]
            tors_hits += len(th)
            for w in Z: m1[w] += 1
            for a, b2 in itertools.combinations(sorted(Z), 2): m2[(a,b2)] += 1
            if bal:
                for w in Z: m1b[w] += 1
                for a, b2 in itertools.combinations(sorted(Z), 2): m2b[(a,b2)] += 1
        results.append((s, bal, len(Z)))
    return dict(p=p, mu=mu, reps=reps,
                min_sup=min_sup_nonempty, tors_hits=tors_hits,
                m1=m1, m2=m2, m1b=m1b, m2b=m2b, results=results)

def solve_mod(M, rhs, p):
    """Gaussian elimination mod p. M: list of rows. Returns solution or None."""
    nrow = len(M); ncol = len(M[0])
    A = [row[:] + [r] for row, r in zip(M, rhs)]
    piv = []
    r = 0
    for c in range(ncol):
        pr = None
        for i in range(r, nrow):
            if A[i][c] % p: pr = i; break
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]
        inv = pow(A[r][c], p-2, p)
        A[r] = [(x*inv) % p for x in A[r]]
        for i in range(nrow):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f*A[r][j]) % p for j, x in enumerate(A[i])]
        piv.append(c); r += 1
        if r == nrow: break
    if r < ncol: return None      # underdetermined -> skip (degenerate)
    x = [0]*ncol
    for i, c in enumerate(piv): x[c] = A[i][ncol]
    return x

def landing(p, n=16, s=8, trials=200000, menu_pairs=None, rng=None):
    """Support s=8 (all 8 classes), shadow = 6 signed reps, pi = 2 nodes.
    A+ = w^8 + a7 w^7 + ... + a0 ; conditions: 6 shadow roots + odd(A+)(rho_j) = 0."""
    rng = rng or random.Random(12345)
    g = primitive_root(p)
    z = pow(g, (p-1)//n, p)
    mu = [pow(z, k, p) for k in range(n)]
    reps = mu[:n//2]; tors = set(mu)
    sq = {}
    for x in range(p): sq.setdefault((x*x) % p, x)
    def forced_roots(sigma, rho1, rho2):
        # unknowns a0..a7 ; monic w^8
        rows = []; rhs = []
        for r0 in sigma:
            row = [pow(r0, k, p) for k in range(8)]
            rows.append(row); rhs.append((-pow(r0, 8, p)) % p)
        for rho in (rho1, rho2):
            row = [0]*8
            for k in (1,3,5,7): row[k] = pow(rho, k, p)
            rows.append(row); rhs.append(0)
        a = solve_mod(rows, rhs, p)
        if a is None: return None
        # synthetic division of A+ by prod (w - sigma_i) -> quadratic w^2 + q1 w + q0
        coeffs = a + [1]                     # a0..a7, 1  (deg 8)
        for r0 in sigma:
            out = [0]*(len(coeffs)-1)
            acc = 0
            for i in range(len(coeffs)-1, 0, -1):
                acc = (coeffs[i] + acc*r0) % p if i == len(coeffs)-1 else (coeffs[i] + acc*r0) % p
            # standard synthetic division
            out = []
            acc = coeffs[-1]
            for i in range(len(coeffs)-2, -1, -1):
                out.append(acc)
                acc = (coeffs[i] + acc*r0) % p
            coeffs = list(reversed(out))
        # coeffs now quadratic: c0 + c1 w + c2 w^2 (c2 should be 1)
        c0, c1, c2 = coeffs[0], coeffs[1], coeffs[2]
        if c2 % p == 0: return None
        inv2a = pow((2*c2) % p, p-2, p)
        disc = (c1*c1 - 4*c2*c0) % p
        if disc not in sq: return ()
        r = sq[disc]
        return (((-c1 + r) * inv2a) % p, ((-c1 - r) * inv2a) % p)
    def sample_config():
        classes = rng.sample(range(8), 6)
        sigma = [reps[b] if rng.random() < 0.5 else (-reps[b]) % p for b in classes]
        return sigma
    def run(node_source, T):
        single = 0; double = 0; tot = 0
        for _ in range(T):
            rho1, rho2 = node_source()
            if rho1 == rho2 or rho1 == 0 or rho2 == 0: continue
            sigma = sample_config()
            fr = forced_roots(sigma, rho1, rho2)
            if fr is None or fr == (): continue
            tot += 1
            hits = sum(1 for r0 in fr if r0 in tors and r0 not in sigma)
            if hits >= 1: single += 1
            if hits >= 2: double += 1
        return tot, single, double
    rand_nodes = lambda: (rng.randrange(1, p), rng.randrange(1, p))
    res_rand = run(rand_nodes, trials)
    res_menu = None
    if menu_pairs:
        pool = list(menu_pairs)
        menu_nodes = lambda: pool[rng.randrange(len(pool))]
        res_menu = run(menu_nodes, min(trials, 50000))
    return dict(p=p, rand=res_rand, menu=res_menu,
                pred_single=2*2*n/p, pred_double=(2*n/p)**2)

if __name__ == "__main__":
    t0 = time.time()
    primes = [97, 113, 193, 241, 337, 401, 449, 577, 641, 769, 929, 977, 1153]
    print("=== A) CENSUS (n=16, h=8, all 6560 class-vectors) ===")
    census_store = {}
    for p in primes:
        c = run_census(p)
        census_store[p] = c
        m1b, m2b = c['m1b'], c['m2b']
        top1 = m1b.most_common(3); top2 = m2b.most_common(3)
        nonempty = sum(1 for s,bal,lz in c['results'] if lz and bal)
        supp_min_bal = min((s for s,bal,lz in c['results'] if lz and bal), default=None)
        print(f"p={p:5d} | balanced e' with Z!=0: {nonempty:4d} | min support (bal): {supp_min_bal}"
              f" | torsion hits: {c['tors_hits']:3d} | max m1: {top1[0][1] if top1 else 0}"
              f" | max m2(pairs): {top2[0][1] if top2 else 0}")
    print(f"\n[census {time.time()-t0:.1f}s]")
    print("\n=== B) LANDING (n=16, s=8, pi=2, shadow 6) ===")
    for p in [977, 1153]:
        m2b = census_store[p]['m2b']
        menu_pairs = [k for k,v in m2b.items() if v >= 1]
        L = landing(p, trials=120000, menu_pairs=menu_pairs)
        tot, s1, d2 = L['rand']
        print(f"p={p}: RANDOM nodes: {tot} valid trials | single-landing {s1} ({s1/max(tot,1):.2e};"
              f" pred {L['pred_single']:.2e}) | double {d2} ({d2/max(tot,1):.2e}; pred {L['pred_double']:.2e})")
        if L['menu']:
            tm, sm, dm = L['menu']
            print(f"        MENU nodes ({len(menu_pairs)} pairs): {tm} trials | single {sm}"
                  f" ({sm/max(tm,1):.2e}) | double {dm} ({dm/max(tm,1):.2e})")
    print(f"\n[total {time.time()-t0:.1f}s]")
