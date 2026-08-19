"""LONG RUN: experimental attack on T4's extremal question, plus the T4-b family's structure.

(A) For a pencil (f1,f2) at rung 2 the two membership conditions at a set S are affine in gamma;
    writing sigma1, sigma2 for the top two interpolant coefficients (LINEAR in the word),
    solvability <=> det[[s1(f1),s2(f1)],[s1(f2),s2(f2)]] = 0, and then gamma is determined
    (361-D).  We compute #bad gamma EXACTLY for large families of pencils and ask:
    does anything beat the antipodal shape (x^{s0}, x^{s0-2})?
(B) structure of {S : |S| = s0, e_2(S) = 0} -- the family T4-b must bound.
(C) the R360-C conjecture: e_1 = e_2 = 0  <=>  S is a union of mu_d-cosets, d >= 3.
"""
import sys, itertools, random
import numpy as np
exec(open('experiments/mixed_radix_attack_20260819.py').read().split('print(f"{\'n\':>4}')[0])

def setup(n, s0, p):
    L = domain(n, p)
    Ls = np.array(L, dtype=np.int64)
    subs = list(itertools.combinations(range(n), s0))
    IDX = np.array(subs, dtype=np.int64)                       # numS x s0
    V = Ls[IDX]                                                # values
    # c_x = 1 / prod_{y != x} (x - y)
    diff = (V[:, :, None] - V[:, None, :]) % p                 # numS x s0 x s0
    eye = np.eye(s0, dtype=bool)
    diff[:, eye] = 1
    prod = np.ones(diff.shape[:2], dtype=np.int64)
    for t in range(s0):
        prod = (prod * diff[:, :, t]) % p
    C = pow_mod_arr(prod, p-2, p)                              # inverse
    CX = (C * V) % p
    e1 = V.sum(axis=1) % p
    return Ls, IDX, C, CX, e1

def pow_mod_arr(a, e, p):
    r = np.ones_like(a); b = a % p
    while e:
        if e & 1: r = (r * b) % p
        b = (b * b) % p; e >>= 1
    return r

def sigmas(w, IDX, C, CX, e1, p):
    """sigma1 = sum c_x w(x);  sigma2 = -e1*sigma1 + sum c_x x w(x)"""
    W = w[IDX]
    s1 = (C * W).sum(axis=1) % p
    tau = (CX * W).sum(axis=1) % p
    s2 = (tau - e1 * s1) % p
    return s1, s2

def bad_gamma_count(f1, f2, IDX, C, CX, e1, p):
    a1, a2 = sigmas(f1, IDX, C, CX, e1, p)
    b1, b2 = sigmas(f2, IDX, C, CX, e1, p)
    det = (a1 * b2 - a2 * b1) % p
    f2zero = (b1 == 0) & (b2 == 0)
    corr = f2zero & (a1 == 0) & (a2 == 0)          # pair agrees -> mutual clause deletes
    ok = (det == 0) & ~f2zero
    if not ok.any(): return 0
    g = np.zeros(ok.sum(), dtype=np.int64)
    A1, A2, B1, B2 = a1[ok], a2[ok], b1[ok], b2[ok]
    use1 = B1 != 0
    inv1 = pow_mod_arr(np.where(use1, B1, 1), p-2, p)
    inv2 = pow_mod_arr(np.where(use1, 1, B2), p-2, p)
    g = np.where(use1, (-A1 * inv1) % p, (-A2 * inv2) % p)
    return len(np.unique(g))

random.seed(20260819); np.random.seed(20260819)
print("=== (A) T4 EXTREMAL SEARCH over pencils, rung 2 ===")
for n, s0 in [(14,7), (16,8), (18,9), (20,10)]:
    k = s0 - 2
    p = find_p(n, 10**6)
    Ls, IDX, C, CX, e1 = setup(n, s0, p)
    def word(coeffs):                       # coeffs: dict deg -> coeff
        w = np.zeros(n, dtype=np.int64)
        for d, c in coeffs.items():
            w = (w + c * pow_mod_arr(Ls, d, p)) % p
        return w
    results = []
    # all monomial pencils, degrees k..n-1
    for d1 in range(k, n):
        for d2 in range(k, n):
            if d1 == d2: continue
            c = bad_gamma_count(word({d1:1}), word({d2:1}), IDX, C, CX, e1, p)
            results.append((c, f"x^{d1} , x^{d2}"))
    anti = bad_gamma_count(word({s0:1}), word({s0-2:1}), IDX, C, CX, e1, p) if s0 < n else None
    # sparse two-term pencils, coefficients drawn from mu_n (torsion) and small integers
    pool = [int(x) for x in Ls] + [1,2,3,p-1,p-2]
    for _ in range(1500):
        d = random.sample(range(k, n), 2) if n-k >= 2 else [k, k]
        e = random.sample(range(k, n), 2)
        f1 = word({d[0]:1, d[1]:random.choice(pool)})
        f2 = word({e[0]:1, e[1]:random.choice(pool)})
        results.append((bad_gamma_count(f1, f2, IDX, C, CX, e1, p), "2-term random"))
    # fully random pencils (control: should be ~0)
    rnd = [bad_gamma_count(np.random.randint(0,p,n), np.random.randint(0,p,n),
                           IDX, C, CX, e1, p) for _ in range(200)]
    results.sort(reverse=True)
    print(f"  n={n:>3} s0={s0:>3} k={k:>3} p={p}:  best {results[0][0]:>6} [{results[0][1]}]"
          f"   antipodal (x^{s0},x^{s0-2}) = {anti}"
          f"   top5 {[r[0] for r in results[:5]]}   random-pencil max {max(rnd)}")
    sys.stdout.flush()

print()
print("=== (B) the T4-b family  {|S| = s0, e_2(S) = 0}: size and scaling-orbit structure ===")
for n in [12, 14, 16, 18, 20, 22, 24, 26]:
    s0 = n // 2
    p = find_p(n, 10**6); L = domain(n, p)
    fam = []
    for S in itertools.combinations(L, s0):
        e1v = 0; e2v = 0
        for i, x in enumerate(S):
            e2v = (e2v + x * e1v) % p; e1v = (e1v + x) % p
        if e2v == 0: fam.append(frozenset(S))
    famset = set(fam)
    orb, seen = [], set()
    for S in fam:
        if S in seen: continue
        o = set()
        g = 1
        for _ in range(n):
            T = frozenset((x*g) % p for x in S); o.add(T); g = (g * L[1]) % p
        orb.append(len(o)); seen |= o
    print(f"  n={n:>3} s0={s0:>3}: |e2=0| = {len(fam):>7}   orbits {len(orb):>5}   "
          f"orbit sizes {sorted(set(orb))}")
    sys.stdout.flush()

print()
print("=== (C) R360-C conjecture:  e_1 = e_2 = 0  <=>  union of mu_d-cosets, d >= 3 ===")
for n in [12, 14, 16, 18, 20, 21, 22, 24, 26, 27]:
    for s0 in {n//2, n//3*1}:
        if s0 < 3 or s0 > n: continue
        p = find_p(n, 10**6); L = domain(n, p)
        cnt = 0; bad = 0
        divs = [d for d in range(3, n+1) if n % d == 0 and s0 % d == 0]
        for S in itertools.combinations(range(n), s0):
            e1v = 0; e2v = 0
            for i in S:
                x = L[i]; e2v = (e2v + x*e1v) % p; e1v = (e1v + x) % p
            if e1v or e2v: continue
            cnt += 1
            ok = False
            for d in divs:
                step = n // d
                cs = set(i % step for i in S)
                if all(sum(1 for i in S if i % step == c) == d for c in cs): ok = True; break
            if not ok: bad += 1
        print(f"  n={n:>3} s0={s0:>3}: |e1=e2=0| = {cnt:>6}   NOT a mu_d-union: {bad:>5}"
              f"   {'CONJECTURE HOLDS' if bad == 0 else '*** COUNTEREXAMPLE ***'}")
        sys.stdout.flush()
