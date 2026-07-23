#!/usr/bin/env python3
"""e2_hunt_fast.py -- fast COUNTEREXAMPLE HUNT for the HIGH-DEGREE line sector of the
degree-stratified cluster theorem (cluster_count_covered_cells_degree_stratified.md sec 3).

TARGET  N-bar = |{ c in C : exists gamma, agree(c, f1+gamma f2) >= a=m }|  (a=t+1=m).
Reduction 2.1 (f2 not in C): N-bar <= |Lambda(C+<f2>, agree>=m, f1)|.
DIAL    e2 = m2 - k, m2 = max_{u in C} agree(f2,u).  small e2 = generic; large e2 = near-generator.

Phase 1 (n=16, cheap): full structured battery + adversarial-f1 search; find worst template + e2.
Phase 2 (n=16,32,64):  scale the winning templates with fixed adversarial f1; fit growth.

Exact/exhaustive p-independent code-line enumeration. numpy int64 for n<=32; python-int for n=64.
Per-subset Lagrange matrix P is shared between f1 and f2 interpolation (the key speedup).
"""
import sys, random, time
from itertools import combinations
from math import comb, log2
import numpy as np

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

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

# ---------------- fast exact N-bar ----------------
def _Pmatrix(dom_arr, T, p, use_obj):
    """P[j, z] = prod_{l!=j}(dom[z]-x_l) / prod_{l!=j}(x_j-x_l)  (Lagrange basis on subset T).
    interp(vals)[z] = sum_j vals[T[j]] * P[j,z].  Independent of the interpolated values."""
    xs = [int(dom_arr[i]) for i in T]
    k = len(xs)
    n = len(dom_arr)
    dtype = object if use_obj else np.int64
    P = np.empty((k, n), dtype=dtype)
    for j in range(k):
        # numerator prod_{l!=j}(z - x_l) over all z
        num = np.ones(n, dtype=dtype)
        den = 1
        for l in range(k):
            if l == j: continue
            num = (num * ((dom_arr - xs[l]) % p)) % p
            den = (den * ((xs[j]-xs[l]) % p)) % p
        dinv = pow(int(den) % p, -1, p)
        P[j] = (num * dinv) % p
    return P

def compute_Nbar(dom, k, m, p, f1, f2, use_obj=None, return_blowup=False):
    """Exact N-bar via code-line enumeration. CORRECT handling of the persistent family:
    if a subset T has P0 = k + #persistent >= m and b_T != 0, the WHOLE code-line
    {a_T + s b_T : s in F_p} clusters (each member at its own challenge s) -> BLOWUP,
    N-bar ~ |F| (exponential). We detect this and (by default) return p as the count.
    Otherwise N-bar = #distinct codewords from Case-B sporadic gammas (+ Case-A with b=0)."""
    from collections import Counter
    n = len(dom)
    if use_obj is None:
        use_obj = p.bit_length() > 30
    dtype = object if use_obj else np.int64
    dom_arr = np.array([int(x) for x in dom], dtype=dtype)
    F1 = np.array([int(x) % p for x in f1], dtype=dtype)
    F2 = np.array([int(x) % p for x in f2], dtype=dtype)
    cluster = set()
    blowup = False
    blow_lines = 0
    for T in combinations(range(n), k):
        P = _Pmatrix(dom_arr, T, p, use_obj)
        a = (F1[list(T)] @ P) % p
        b = (F2[list(T)] @ P) % p
        A = (a - F1) % p
        B = (b - F2) % p
        mask_out = np.ones(n, dtype=bool); mask_out[list(T)] = False
        Bz = B[mask_out]; Az = A[mask_out]
        zeroB = (Bz == 0)
        pers = k + int(np.count_nonzero(zeroB & (Az == 0)))
        if pers >= m:
            # Case A: whole code-line clusters. If b_T nonconstant on the line (b != multiple
            # giving distinct members), blowup. b is a codeword; a+s b distinct in s iff b != 0.
            if int(np.count_nonzero(b != 0)) > 0:
                # b != 0 codeword: {a + s b : s in F_p} are p distinct clustering codewords
                blowup = True; blow_lines += 1
            else:
                cluster.add(tuple(int(x) for x in a))  # b == 0: single codeword a
            continue
        need = max(1, m - pers)
        nz = ~zeroB
        Anz = Az[nz]; Bnz = Bz[nz]
        gammas = [((-int(Anz[i])) * pow(int(Bnz[i]) % p, -1, p)) % p for i in range(len(Anz))]
        for g_, c_ in Counter(gammas).items():
            if c_ >= need:
                cv = (a + g_*b) % p
                g_word = (F1 + g_*F2) % p
                if int(np.count_nonzero(cv == g_word)) >= m:
                    cluster.add(tuple(int(x) for x in cv))
    if return_blowup:
        return (p if blowup else len(cluster)), blowup, blow_lines
    return p if blowup else len(cluster)

def excess_e2(dom, k, p, f2, use_obj=None):
    """m2 = max over C-codewords of agree(f2, codeword); e2 = m2 - k."""
    n = len(dom)
    if use_obj is None: use_obj = p.bit_length() > 30
    dtype = object if use_obj else np.int64
    dom_arr = np.array([int(x) for x in dom], dtype=dtype)
    F2 = np.array([int(x) % p for x in f2], dtype=dtype)
    best = 0
    for T in combinations(range(n), k):
        P = _Pmatrix(dom_arr, T, p, use_obj)
        u = (F2[list(T)] @ P) % p
        agr = int(np.count_nonzero(u == F2))
        if agr > best: best = agr
    return best - k, best

def poly_degree(dom, w, p):
    n = len(dom); ninv = pow(n % p, -1, p); deg = 0
    for j in range(n):
        c = 0
        for x in range(n):
            c = (c + w[x]*pow(pow(dom[x],j,p), -1, p)) % p
        c = c*ninv % p
        if c != 0: deg = j
    return deg

def nearest_codeword(dom, k, p, f, use_obj=None):
    """max-agreement codeword to f (Hamming-nearest when max agr >= k). Returns (u*, maxagr)."""
    n = len(dom)
    if use_obj is None: use_obj = p.bit_length() > 30
    dtype = object if use_obj else np.int64
    dom_arr = np.array([int(x) for x in dom], dtype=dtype)
    F = np.array([int(x) % p for x in f], dtype=dtype)
    best = -1; bestu = None
    for T in combinations(range(n), k):
        P = _Pmatrix(dom_arr, T, p, use_obj)
        u = (F[list(T)] @ P) % p
        agr = int(np.count_nonzero(u == F))
        if agr > best: best, bestu = agr, [int(x) for x in u]
    return bestu, best

def coset_leader(dom, k, p, f):
    """min-weight coset representative of f + C: f - (nearest codeword)."""
    u, agr = nearest_codeword(dom, k, p, f)
    return [ (int(f[x]) - u[x]) % p for x in range(len(f)) ], agr

def rand_codeword(dom, k, p, rnd):
    n = len(dom)
    vals = [rnd.randrange(p) for _ in range(n)]
    dom_arr = np.array([int(x) for x in dom], dtype=object)
    P = _Pmatrix(dom_arr, tuple(range(k)), p, True)
    V = np.array([vals[i] for i in range(k)], dtype=object)
    return [int(x) for x in (V @ P) % p]

# ---------------- generators ----------------
def gen_battery(dom, k, m, p, rnd):
    n = len(dom); bat = []
    u0 = rand_codeword(dom, k, p, rnd)
    wset = sorted(set([1, 2, max(1,(n-m)//2), n-m, n-m+2, (n-k)//2, n-k-2, n-k]))
    for w_err in wset:
        if not (1 <= w_err <= n): continue
        supp = rnd.sample(range(n), w_err)
        f2 = list(u0)
        for x in supp: f2[x] = (f2[x] + rnd.randrange(1,p)) % p
        bat.append((f"randlead_w{w_err}", f2))
    A = rnd.sample(range(n), m); bat.append(("ind_mset", [1 if x in A else 0 for x in range(n)]))
    for s in sorted(set([m//2, m, (m+n)//2, n-1])):
        if 1 <= s <= n-1:
            A = rnd.sample(range(n), s); bat.append((f"ind_s{s}", [1 if x in A else 0 for x in range(n)]))
    bat.append(("antipodal", [1 if x < n//2 else (p-1) for x in range(n)]))
    q = n//4
    for nc in sorted(set([1, q//2, q-1, q])):
        if not (1 <= nc <= q): continue
        cos = rnd.sample(range(q), nc); A = set()
        for i in cos:
            for tt in range(4): A.add((i+tt*q) % n)
        bat.append((f"cosetind_{nc}", [1 if x in A else 0 for x in range(n)]))
    v = rand_codeword(dom, k, p, rnd); f2 = list(v); xs = rnd.randrange(n)
    f2[xs] = (f2[xs] + rnd.randrange(1,p)) % p
    bat.append(("near_gen_w1", f2))
    return bat

def f1_candidates(dom, k, m, p, rnd, ntry=5):
    n = len(dom); cands = [("zero", [0]*n), ("negdom", [(-int(dom[x])) % p for x in range(n)])]
    u = rand_codeword(dom, k, p, rnd); lead = list(u)
    for x in rnd.sample(range(n), n-m): lead[x] = (lead[x]+rnd.randrange(1,p)) % p
    cands.append(("randlead", lead))
    for _ in range(ntry):
        cands.append(("rand", [rnd.randrange(p) for _ in range(n)]))
    return cands

# ---------------- phase 1: full hunt at n=16 ----------------
def phase1(n, k, m, p, seed=1):
    rnd = random.Random(seed); dom = mu_n(n, p)
    w = m-k; rho = k/n; dJ = 1-rho**0.5; delta = (n-m)/n
    K = min(2*m,n); thresh = (1/(2*(w/n)))*(1+log2(K))
    pr("="*94)
    pr(f"PHASE1  n={n} k={k} m={m} w={w} rho={rho:.3f} delta={delta:.3f} J={dJ:.3f} "
       f"{'PAST-J' if delta>dJ else '<J'}  p={p} log2p={log2(p):.2f} thr={thresh:.2f} "
       f"{'IN-PHASE' if log2(p)>thresh else 'OUT'}")
    pr(f"  {'f2 type':<15}{'d2':>4}{'e2':>4}{'Nbar*':>7}{'bestf1':>10}")
    rows = []
    for name, f2 in gen_battery(dom, k, m, p, rnd):
        d2 = poly_degree(dom, f2, p)
        e2, m2 = excess_e2(dom, k, p, f2)
        best = -1; bf1 = ""
        for f1n, f1 in f1_candidates(dom, k, m, p, rnd):
            nb = compute_Nbar(dom, k, m, p, f1, f2)
            if nb > best: best, bf1 = nb, f1n
        pr(f"  {name:<15}{d2:>4}{e2:>4}{best:>7}{bf1:>10}")
        rows.append((name, d2, e2, best, bf1, f2))
    mx = max(rows, key=lambda r: r[3])
    pr(f"  >>> WORST: f2='{mx[0]}' d2={mx[1]} e2={mx[2]} Nbar={mx[3]} f1={mx[4]}")
    return rows, mx

# ---------------- phase 2: scaling the winning templates ----------------
def template_indicator_mset(dom, k, m, p, rnd):
    n = len(dom); A = set(rnd.sample(range(n), m))
    f2 = [1 if x in A else 0 for x in range(n)]
    f1 = [(-int(dom[x])) % p for x in range(n)]   # 680 pairing
    return f1, f2

def template_indicator_mset_neg(dom, k, m, p, rnd):
    n = len(dom); A = set(rnd.sample(range(n), m))
    f2 = [1 if x in A else 0 for x in range(n)]
    f1 = [0]*n
    return f1, f2

def phase2_scale(scales, seed=7):
    pr("="*94); pr("PHASE 2 -- scaling winning template(s) with fixed adversarial f1")
    out = {}
    for (n,k,m,p,tag) in scales:
        rnd = random.Random(seed)
        dom = mu_n(n, p)
        w = m-k; rho=k/n; dJ=1-rho**0.5; delta=(n-m)/n
        K=min(2*m,n); thresh=(1/(2*(w/n)))*(1+log2(K)); inph = log2(p)>thresh
        pr("-"*70)
        pr(f"n={n} k={k} m={m} w={w} rho={rho:.3f} delta={delta:.3f} J={dJ:.3f} "
           f"{'PAST-J' if delta>dJ else '<J'} p~2^{log2(p):.1f} thr={thresh:.1f} "
           f"{'IN-PHASE' if inph else 'OUT'} {tag}")
        best = -1; bestname=""
        for tname, tf in [("ind_mset/negdom", template_indicator_mset),
                          ("ind_mset/zero", template_indicator_mset_neg)]:
            t0=time.time()
            f1,f2 = tf(dom,k,m,p,rnd)
            nb = compute_Nbar(dom,k,m,p,f1,f2)
            e2,_ = excess_e2(dom,k,p,f2)
            pr(f"   {tname:<18} e2={e2:>3} Nbar={nb:>5}  [{time.time()-t0:.1f}s]")
            if nb>best: best,bestname=nb,tname
        out[n]=best
        pr(f"   => n={n} maxNbar={best} ({bestname})  Nbar/n={best/n:.3f} Nbar/(n log2 n)={best/(n*log2(n)):.3f}")
    pr("="*94); pr("GROWTH FIT:")
    ns = sorted(out)
    for n in ns:
        pr(f"  n={n:>3} maxNbar={out[n]:>5}  /n={out[n]/n:.3f}  /nlogn={out[n]/(n*log2(n)):.4f}")
    if len(ns)>=2:
        import math
        xs=[math.log(n) for n in ns]; ys=[math.log(max(1,out[n])) for n in ns]
        # slope of log Nbar vs log n
        sl=(ys[-1]-ys[0])/(xs[-1]-xs[0])
        pr(f"  log-log slope (Nbar ~ n^alpha): alpha ~ {sl:.3f}")
    return out

if __name__ == "__main__":
    t0=time.time()
    rows, mx = phase1(16, 5, 8, 10337, seed=1)
    pr(f"[phase1 time {time.time()-t0:.1f}s]\n")
    # p-stability at n=16: rerun worst template at a much larger in-phase prime
    pbig = find_prime_1modn(16, 2**40)
    pr(f"p-STABILITY n=16 at p=2^{log2(pbig):.1f}:")
    dom=mu_n(16,pbig); rnd=random.Random(1)
    f1b,f2b = template_indicator_mset(dom,5,8,pbig,rnd)
    pr(f"  ind_mset/negdom Nbar={compute_Nbar(dom,5,8,pbig,f1b,f2b)}\n")
    # phase 2 scaling
    p16=10337
    p32=find_prime_1modn(32, 2**27)
    p64=find_prime_1modn(64, 2**52)
    scales=[(16,5,8,p16,"n16"),(32,5,8,p32,"n32"),(64,4,7,p64,"n64 (k4)")]
    phase2_scale(scales, seed=7)
    pr(f"\n[total {time.time()-t0:.1f}s]")
