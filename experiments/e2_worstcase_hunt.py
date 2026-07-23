#!/usr/bin/env python3
"""e2_worstcase_hunt.py -- COUNTEREXAMPLE HUNT for the HIGH-DEGREE line sector of the
degree-stratified cluster theorem (cluster_count_covered_cells_degree_stratified.md sec 3).

TARGET: N-bar = |{ c in C : exists gamma, agree(c, f1+gamma f2) >= a=t+1=m }|
for a line {f1+gamma f2} with HIGH-degree generator f2 (d2 >= t).  By reduction 2.1
(injective, f2 not in C), N-bar <= |Lambda(D, agree>=m, f1)|, D = C+<f2> dim k+1.

DIAL: e2 = m2 - k, m2 = max_{u in C} agree(f2,u) = excess agreement of f2 with C.
  small e2 (leader weight ~ n-k): GENERIC high-degree f2.
  large e2 (leader weight small):  NEAR-GENERATOR (f2 close to a codeword).
We sweep e2 by controlling the coset-leader weight of f2, keeping degree HIGH.

QUESTIONS (answer with numbers):
  (a) worst case at small-e2 (generic) or large-e2 (structured near-generator)?
  (b) does N-bar/poly(n) grow across n=16->32->64, or stay flat?
  (c) is the 680 template (f2=indicator m-set) the worst, or is something worse?

Method: exact/exhaustive code-line enumeration (p-independent challenge scan).
Every clustering (c,gamma) has agree>=m>=k+1 so c=a_T+gamma b_T for a k-subset T of its
agreement set; enumerate all C(n,k) subsets, collect sporadic gammas, count distinct c.
"""
import sys, random
from itertools import combinations
from math import comb, log2
import numpy as np

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

# ---------- field / domain ----------
def is_prime(x):
    if x < 2: return False
    for q in [2,3,5,7,11,13,17,19,23,29,31,37]:
        if x % q == 0: return x == q
    d = x-1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in [2,3,5,7,11,13,17,19,23,29,31,37]:
        y = pow(a,d,x)
        if y in (1,x-1): continue
        for _ in range(r-1):
            y = y*y % x
            if y == x-1: break
        else: return False
    return True

def primefactors(n):
    fs, d = set(), 2
    while d*d <= n:
        while n % d == 0: fs.add(d); n //= d
        d += 1
    if n > 1: fs.add(n)
    return fs

def find_prime_1modn(n, lo):
    t = lo//n + 1
    while True:
        cand = t*n+1
        if cand > lo and is_prime(cand): return cand
        t += 1

def mu_n(n, p):
    assert (p-1) % n == 0
    for g in range(2, p):
        h = pow(g, (p-1)//n, p)
        if pow(h,n,p) == 1 and all(pow(h,n//q,p) != 1 for q in primefactors(n)):
            return [pow(h,i,p) for i in range(n)]
    raise RuntimeError("no gen")

# ---------- modular linear algebra (numpy int64, small p) ----------
def egcd(a,b):
    if b == 0: return (a,1,0)
    g,x,y = egcd(b,a%b); return (g,y,x-(a//b)*y)
def modinv(a,p):
    return egcd(a % p, p)[1] % p

def lagrange_all(dom, T_idx, vals, p):
    """interpolate vals on T_idx (a code_dim-subset), evaluate on all of dom. python ints."""
    xs = [dom[i] for i in T_idx]; ys = [vals[i] for i in T_idx]
    out = []
    for y in dom:
        acc = 0
        for j,xj in enumerate(xs):
            num = ys[j]; den = 1
            for l,xl in enumerate(xs):
                if l == j: continue
                num = num*(y-xl) % p; den = den*(xj-xl) % p
            acc = (acc + num*modinv(den,p)) % p
        out.append(acc % p)
    return tuple(out)

# ---------- N-bar exact (code-line enumeration) ----------
def compute_Nbar(dom, k, m, p, f1, f2, invtab=None):
    """N-bar = # distinct C-codewords c with exists gamma: agree(c, f1+gamma f2) >= m. Exact."""
    from collections import Counter
    n = len(dom)
    def inv(a): return invtab[a % p] if invtab is not None else modinv(a,p)
    # precompute barycentric weights per subset is expensive; do direct lagrange but with invtab
    cluster = set()
    persistent = []
    # iterate k-subsets
    for T in combinations(range(n), k):
        # interpolate f1 and f2 on T
        a = _lag(dom, T, f1, p, inv)
        b = _lag(dom, T, f2, p, inv)
        pers = k; gxs = []
        for x in range(n):
            if x in T: continue
            Ax = (a[x]-f1[x]) % p; Bx = (b[x]-f2[x]) % p
            if Bx == 0:
                if Ax == 0: pers += 1
            else:
                gxs.append(((-Ax)*inv(Bx)) % p)
        if pers >= m:
            persistent.append((a,b)); continue
        need = max(1, m-pers)
        for g_, c_ in Counter(gxs).items():
            if c_ >= need:
                cv = tuple((a[x]+g_*b[x]) % p for x in range(n))
                agr = sum(1 for x in range(n) if cv[x] == (f1[x]+g_*f2[x]) % p)
                if agr >= m:
                    cluster.add(cv)
    for (a,b) in persistent:
        cluster.add(tuple(a))
    return len(cluster)

def _lag(dom, T_idx, vals, p, inv):
    xs = [dom[i] for i in T_idx]; ys = [vals[i] for i in T_idx]
    out = []
    for y in dom:
        acc = 0
        for j,xj in enumerate(xs):
            num = ys[j]; den = 1
            for l,xl in enumerate(xs):
                if l == j: continue
                num = num*(y-xl) % p; den = den*(xj-xl) % p
            acc = (acc + num*inv(den)) % p
        out.append(acc % p)
    return tuple(out)

# ---------- e2 = max agreement of f2 with C, minus k ----------
def excess_e2(dom, k, p, f2, inv):
    """m2 = max over C-codewords u of agree(f2,u); e2 = m2 - k. Exact via k-subset interp."""
    n = len(dom); best = 0
    for T in combinations(range(n), k):
        u = _lag(dom, T, f2, p, inv)
        agr = sum(1 for x in range(n) if u[x] == f2[x])
        if agr > best: best = agr
    return best - k, best

def poly_degree(dom, w, n, p, inv):
    ninv = inv(n)
    deg = 0
    for j in range(n):
        c = 0
        for x in range(n):
            c = (c + w[x]*inv(pow(dom[x],j,p))) % p
        c = c*ninv % p
        if c != 0: deg = j
    return deg

# ---------- generator constructions ----------
def rand_codeword(dom, k, p, rnd):
    return list(_lag(dom, tuple(range(k)), [rnd.randrange(p) for _ in range(len(dom))], p, lambda a: modinv(a,p)))

def build_invtab(p):
    if p > 3_000_000: return None
    t = [0]*p; t[1] = 1
    for a in range(2,p): t[a] = (-(p//a)*t[p%a]) % p
    return t

# ================= DRIVER =================
def make_f2_battery(dom, k, m, p, rnd, inv):
    """Structured high-degree generators, parameterized to sweep e2 (via leader weight)."""
    n = len(dom); bat = []
    # (1) generic random high-degree leaders of controlled weight w_err (sweeps e2 down as w_err up)
    u0 = rand_codeword(dom, k, p, rnd)
    for w_err in sorted(set([1,2,3, n-m, n-m+1, (n-k)//2, n-k-1, n-k])):
        if w_err < 1 or w_err > n: continue
        supp = rnd.sample(range(n), w_err)
        f2 = list(u0)
        for x in supp: f2[x] = (f2[x] + rnd.randrange(1,p)) % p
        bat.append((f"randlead_w{w_err}", f2))
    # (2) the 680 template: f2 = indicator of an m-subset (high degree)
    A = rnd.sample(range(n), m); f2 = [1 if x in A else 0 for x in range(n)]
    bat.append(("ind_mset", f2))
    # (2b) indicator of subsets of various sizes s
    for s in sorted(set([m//2, m, m+ (n-m)//2, n-1])):
        if 1 <= s <= n-1:
            A = rnd.sample(range(n), s); f2 = [1 if x in A else 0 for x in range(n)]
            bat.append((f"ind_s{s}", f2))
    # (3) antipodal / condensate generator
    f2 = [1 if x < n//2 else (p-1) for x in range(n)]
    bat.append(("antipodal", f2))
    # (4) near-generator: f2 = codeword + weight-1 spike (very large e2, near-codeword)
    v = rand_codeword(dom, k, p, rnd); f2 = list(v)
    xs = rnd.randrange(n); f2[xs] = (f2[xs] + rnd.randrange(1,p)) % p
    bat.append(("near_gen_w1", f2))
    # (5) coset-structured indicator: indicator of a union of mu_4-cosets (algebraic)
    #   mu_4 coset of index i in mu_n (n=2^v): {i, i+n/4, i+n/2, i+3n/4}
    q = n//4; ncoset = rnd.randrange(1, q+1)
    cosidx = rnd.sample(range(q), ncoset); A = set()
    for i in cosidx:
        for t in range(4): A.add((i + t*q) % n)
    f2 = [1 if x in A else 0 for x in range(n)]
    bat.append((f"cosetind_{ncoset}c", f2))
    return bat

def make_f1_candidates(dom, k, m, p, f2, rnd, inv, ntry=4):
    """adversarial f1 choices to maximize N-bar for a given f2 (deepest-hole search)."""
    n = len(dom); cands = []
    # zero, negated domain (680 pairing), random leaders, and f1 aligned to make many codewords cluster
    cands.append(("zero", [0]*n))
    cands.append(("negdom", [(-dom[x]) % p for x in range(n)]))
    u = rand_codeword(dom, k, p, rnd)
    lead = list(u)
    for x in rnd.sample(range(n), n-m):
        lead[x] = (lead[x] + rnd.randrange(1,p)) % p
    cands.append(("randlead", lead))
    for _ in range(ntry):
        cands.append(("rand", [rnd.randrange(p) for _ in range(n)]))
    return cands

def run_scale(n, k, m, p, seed=0, f1_search=True, tag=""):
    inv = (lambda a, _t=build_invtab(p): (_t[a % p] if _t is not None else modinv(a,p)))
    rnd = random.Random(seed)
    dom = mu_n(n, p)
    w = m-k; rho = k/n; dJ = 1-rho**0.5; delta = (n-m)/n; t = m-1
    K = min(2*m, n); thresh = (1/(2*(w/n)))*(1+log2(K))
    inph = log2(p) > thresh
    pr("="*96)
    pr(f"SCALE n={n} k={k} m={m} w={w} rho={rho:.3f} delta={delta:.3f} Johnson={dJ:.3f} "
       f"{'PAST-J' if delta>dJ else 'below-J'}  t={t}  {tag}")
    pr(f"  p={p} log2p={log2(p):.2f} thresh={thresh:.2f} -> {'IN-PHASE' if inph else 'OUT(gas alive)'}")
    pr(f"  {'f2 type':<16}{'d2':>4}{'e2':>4}{'m2':>4}{'Nbar':>7}{'bestf1':>10}")
    results = []
    for name, f2 in make_f2_battery(dom, k, m, p, rnd, inv):
        d2 = poly_degree(dom, f2, n, p, inv)
        e2, m2 = excess_e2(dom, k, p, f2, inv)
        if f1_search:
            best = -1; bestname = ""
            for f1n, f1 in make_f1_candidates(dom, k, m, p, f2, rnd, inv):
                nb = compute_Nbar(dom, k, m, p, f1, f2, invtab=None if p>3_000_000 else None)
                if nb > best: best, bestname = nb, f1n
            nb, bestf1 = best, bestname
        else:
            f1 = [(-dom[x]) % p for x in range(n)]
            nb = compute_Nbar(dom, k, m, p, f1, f2); bestf1 = "negdom"
        pr(f"  {name:<16}{d2:>4}{e2:>4}{m2:>4}{nb:>7}{bestf1:>10}")
        results.append((name, d2, e2, m2, nb, bestf1))
    mx = max(results, key=lambda r: r[4])
    pr(f"  >>> MAX N-bar = {mx[4]} at f2='{mx[0]}' (d2={mx[1]}, e2={mx[2]}), f1={mx[5]};  "
       f"n={n}  Nbar/n={mx[4]/n:.3f}  Nbar/n^2={mx[4]/n**2:.4f}")
    return results, mx

if __name__ == "__main__":
    import time
    scales = []
    # n=16 in-phase (matches validate2 anchor)
    scales.append((16, 5, 8, 10337, "n16 anchor"))
    # n=32 in-phase: w=3, thresh~26.7 -> need p>~1.1e8
    p32 = find_prime_1modn(32, 2**27)
    scales.append((32, 5, 8, p32, "n32"))
    # n=64 in-phase: k=4,m=7,w=3 thresh=(1/(2*3/64))*(1+log2(14))=10.67*(1+3.81)=51.3 -> huge prime
    # use k=4,m=7; p>~2^51.3
    p64 = find_prime_1modn(64, 2**52)
    scales.append((64, 4, 7, p64, "n64"))
    allmax = []
    for (n,k,m,p,tag) in scales:
        t0 = time.time()
        _, mx = run_scale(n, k, m, p, seed=1, f1_search=True, tag=tag)
        allmax.append((n, mx))
        pr(f"  [time {time.time()-t0:.1f}s]\n")
    pr("="*96); pr("GROWTH SUMMARY (max N-bar across scales):")
    for n, mx in allmax:
        pr(f"  n={n:>3}: maxNbar={mx[4]:>4}  f2={mx[0]:<14} e2={mx[2]:>3}  Nbar/n={mx[4]/n:.3f}")
