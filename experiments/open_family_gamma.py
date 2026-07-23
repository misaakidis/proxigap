#!/usr/bin/env python3
"""open_family_gamma.py -- EXACT |Gamma| and SPORADIC N-bar on the OPEN family.

Correct computation of the TWO Lean-bridge objects (Proxigap/LineDecoding.lean),
on the RIGHT generator (the descent-note open family e_o = high in BOTH dual
coordinates), NOT the adv680 carve-out indicator.  Written after the Track-3
retraction (it measured raw TOTAL-agreement codeword count on the adv680
indicator = wrong object + wrong generator).

DEFINITIONS (verbatim from LineDecoding.lean, a := t+1):
  zeroSet(f2)          Z    = {i : f2_i = 0}
  sporAgr(f1,f2,g,c)        = #{ i NOT in Z : c_i = f1_i + g*f2_i }   (OFF Z, line L58)
  N-bar  (Nb, L248-252)     = #{ c in C : exists g, sporAgr(f1,f2,g,c) >= a }
                              (the SPORADIC / cluster class -- the object the
                               conjecture supplies; NOT total agreement.)
  |Gamma| (STATUS_high_degree T1) = #{ g in F_p : exists c in C, agr(c,f1+g f2) >= a }
                              (the LIVE CHALLENGES; TOTAL agreement.)
  Reduction (T1): N-bar <= |Gamma| . Lambda0 ,  Lambda0 = max_g |Lambda(C,>=a,f1+g f2)|.
    (Legitimate union bound: sporAgr<=totAgr, so sporadic-live => total-live at that g,
     so the N-bar codeword set is a subset of the union of the per-challenge total lists.)

EXACT METHOD (p-independent, complete for a>=k):  a codeword with (sporadic or total)
agreement >= a >= k contains a k-subset K of its agreement set; interpolating the line
word on K recovers it as the code-line c(g) = interp(f1|K) + g*interp(f2|K).  Enumerate
all k-subsets K; for each, histogram the per-coordinate agreement challenges g_i and keep
g with multiplicity reaching a; verify the actual (sporadic / total) agreement.  This is
EXACT (every high-agreement codeword is found) whenever a >= k and a > k gives >=1
witness coordinate outside K.  See validate() for a brute-force cross-check.

NON-TRIVIALITY (covering-radius fact): a coset-leader f2 has wt(f2) <= n-k, and
sporAgr <= wt(f2); so N-bar is identically 0 unless a <= n-k.  With a >= k this needs
k <= a <= n-k, i.e. rho <= 1/2 with room only for rho < 1/2.  Hence the sporadic object
is genuinely nontrivial at rho=1/4,1/8,1/16 (reported), and boundary-degenerate at
rho=1/2 past-Johnson (a > n-k => N-bar==0; reported as a finding, |Gamma| still measured).

HONESTY: measure SPORADIC N-bar and |Gamma|, NEVER the raw total-agreement codeword
count (that number is printed separately, labeled DIAG-totcount, NOT N-bar).  The OPEN
generator (high deg AND high wt, coset leader, far from C) is the headline; adv680
indicator + near-codeword are run as LABELED CARVE-OUT CONTROLS.  n<=64 CANNOT separate
poly(n) from O(1) -- accessible-scale evidence on the right object, not an asymptotic
separation.
"""
import sys, os, random, time, math
from itertools import combinations
from math import comb, log2
from collections import Counter, defaultdict
import numpy as np

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

# ---------------- field / domain helpers (self-contained) ----------------
def is_prime(x):
    if x < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if x % q == 0: return x == q
    d = x-1; r = 0
    while d % 2 == 0: d //= 2; r += 1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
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
    raise RuntimeError("no generator of order n")

def _Pmatrix(dom_arr, T, p, use_obj):
    """Lagrange basis on subset T: interp(vals)[z] = sum_j vals[T[j]] * P[j,z]."""
    xs = [int(dom_arr[i]) for i in T]; k = len(xs); n = len(dom_arr)
    dtype = object if use_obj else np.int64
    P = np.empty((k, n), dtype=dtype)
    for j in range(k):
        num = np.ones(n, dtype=dtype); den = 1
        for l in range(k):
            if l == j: continue
            num = (num * ((dom_arr - xs[l]) % p)) % p
            den = (den * ((xs[j]-xs[l]) % p)) % p
        dinv = pow(int(den) % p, -1, p)
        P[j] = (num * dinv) % p
    return P

def poly_degree(dom, w, p):
    """degree of the interpolating polynomial of word w on mu_n (inverse DFT support)."""
    n = len(dom); ninv = pow(n % p, -1, p); deg = -1
    for j in range(n):
        c = 0
        for x in range(n):
            c = (c + w[x]*pow(pow(dom[x],j,p), -1, p)) % p
        c = c*ninv % p
        if c != 0: deg = j
    return deg

def nearest_codeword(dom, k, p, f, use_obj):
    """max-agreement codeword to f (exhaustive over k-subsets). Returns (u*, maxagr)."""
    n = len(dom)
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

def coset_leader(dom, k, p, f, use_obj):
    """min-weight rep of f+C = f - nearest_codeword(f); (leader, dist=weight, m2=agr)."""
    u, agr = nearest_codeword(dom, k, p, f, use_obj)
    lead = [(int(f[x]) - u[x]) % p for x in range(len(f))]
    return lead, len(f)-agr, agr

# ---------------- THE core: exact |Gamma| and sporadic N-bar ----------------
def gamma_nbar_exact(dom, k, a, p, f1, f2, use_obj=None, want_lambda0=True):
    """Return dict with:
        nGamma   = |Gamma|  (live challenges, TOTAL agr >= a)          [RIGHT object]
        Nbar     = sporadic cluster count (distinct codewords, OFF-Z agr >= a) [RIGHT object]
        totcount = distinct codewords with TOTAL agr >= a (DIAGNOSTIC, NOT N-bar)
        Lambda0  = max over live g of #distinct total-agr codewords at g (for reduction)
        blow_tot / blow_sp = persistent-blowup flags (should be False for a far f2)
    a = t+1.  Exact & p-independent for a>=k (see module docstring)."""
    n = len(dom)
    if use_obj is None: use_obj = p.bit_length() > 30
    dtype = object if use_obj else np.int64
    dom_arr = np.array([int(x) for x in dom], dtype=dtype)
    F1 = np.array([int(x) % p for x in f1], dtype=dtype)
    F2 = np.array([int(x) % p for x in f2], dtype=dtype)
    offZ = np.array([int(f2[x]) % p != 0 for x in range(n)], dtype=bool)
    Gamma = set()
    Nbar = set()
    totset = set()
    perg_tot = defaultdict(set) if want_lambda0 else None
    blow_tot = False; blow_sp = False
    allidx = np.arange(n)
    for T in combinations(range(n), k):
        P = _Pmatrix(dom_arr, T, p, use_obj)
        aT = (F1[list(T)] @ P) % p           # interp(f1|T)  (length n)
        bT = (F2[list(T)] @ P) % p           # interp(f2|T)
        A = (aT - F1) % p                     # c1 - f1
        B = (bT - F2) % p                     # c2 - f2
        inT = np.zeros(n, dtype=bool); inT[list(T)] = True
        out = ~inT
        bnonzero_line = bool(np.count_nonzero(bT != 0) > 0)
        # ---------- TOTAL agreement -> Gamma, totcount, Lambda0 ----------
        base_tot = k + int(np.count_nonzero(out & (B == 0) & (A == 0)))
        cand = out & (B != 0)
        gt = Counter()
        ci = allidx[cand]
        for i in ci:
            g = ((-int(A[i])) * pow(int(B[i]) % p, -1, p)) % p
            gt[g] += 1
        if base_tot >= a and bnonzero_line:
            blow_tot = True                   # whole code-line total-agrees on >=a persistent coords
        for g, cnt in gt.items():
            if base_tot + cnt >= a:
                cv = (aT + g*bT) % p
                gw = (F1 + g*F2) % p
                if int(np.count_nonzero(cv == gw)) >= a:
                    Gamma.add(g)
                    cvt = tuple(int(x) for x in cv)
                    totset.add(cvt)
                    if want_lambda0: perg_tot[g].add(cvt)
        # ---------- SPORADIC agreement (OFF Z) -> N-bar ----------
        base_sp = int(np.count_nonzero(inT & offZ)) + \
                  int(np.count_nonzero(out & offZ & (B == 0) & (A == 0)))
        cand_sp = out & offZ & (B != 0)
        gs = Counter()
        for i in allidx[cand_sp]:
            g = ((-int(A[i])) * pow(int(B[i]) % p, -1, p)) % p
            gs[g] += 1
        if base_sp >= a and bnonzero_line:
            blow_sp = True
        for g, cnt in gs.items():
            if base_sp + cnt >= a:
                cv = (aT + g*bT) % p
                gw = (F1 + g*F2) % p
                sp = int(np.count_nonzero(offZ & (cv == gw)))
                if sp >= a:
                    Nbar.add(tuple(int(x) for x in cv))
    Lambda0 = max((len(s) for s in perg_tot.values()), default=0) if want_lambda0 else None
    # On a persistent blowup (a single code-line agreeing on >=a persistent coords for ALL
    # gamma) the live/cluster count SATURATES at p (every challenge live; p distinct family
    # codewords).  This is exactly the near-codeword carve-out (translation-discharged by
    # mcaBadFrac_translate); it is NOT the open family (which never blows up -- see docstring).
    nG   = p if blow_tot else len(Gamma)
    nN   = p if blow_sp  else len(Nbar)
    nTot = p if blow_tot else len(totset)
    if blow_tot: Lambda0 = None            # per-challenge lists ill-defined under blowup
    return dict(nGamma=nG, Nbar=nN, totcount=nTot,
                Lambda0=Lambda0, blow_tot=blow_tot, blow_sp=blow_sp,
                gammas=(Gamma if not blow_tot else None))

# ---------------- fast pure-Python core: many f1 sharing one f2 ----------------
def batch_inv(vals, p):
    """Montgomery batch inverse: inverses of a list of NONZERO residues in 1 modinv + O(m) mults."""
    m = len(vals)
    if m == 0: return []
    pref = [1]*(m+1)
    for i in range(m): pref[i+1] = pref[i]*vals[i] % p
    inv_all = pow(pref[m], -1, p)
    out = [0]*m
    for i in range(m-1, -1, -1):
        out[i] = pref[i]*inv_all % p
        inv_all = inv_all*vals[i] % p
    return out

def gamma_nbar_multi(dom, k, a, p, f1_list, f2, want_lambda0=True):
    """Same objects as gamma_nbar_exact, but evaluates a LIST of f1 against a fixed f2,
    sharing the per-subset Lagrange matrix and b_T = interp(f2|T) (the dominant cost).
    Pure-Python big-int (faster than numpy object dtype for large p).  Returns list of dicts."""
    n = len(dom)
    F2 = [int(f2[x]) % p for x in range(n)]
    offZ = [F2[x] != 0 for x in range(n)]
    F1s = [[int(f1[x]) % p for x in range(n)] for f1 in f1_list]
    Gs   = [set() for _ in f1_list]
    Ns   = [set() for _ in f1_list]
    Ts   = [set() for _ in f1_list]
    Pgs  = [defaultdict(set) for _ in f1_list]
    bt   = [False]*len(f1_list)
    bs   = [False]*len(f1_list)
    rng = range(n)
    for T in combinations(rng, k):
        xs = [dom[T[j]] for j in range(k)]
        # Lagrange basis rows L[j][x]
        Lrows = []
        for j in range(k):
            den = 1
            for l in range(k):
                if l != j: den = den * ((xs[j]-xs[l]) % p) % p
            dinv = pow(den, -1, p)
            xj_others = [xs[l] for l in range(k) if l != j]
            row = [0]*n
            for x in rng:
                dx = dom[x]; num = dinv
                for xl in xj_others: num = num * ((dx-xl) % p) % p
                row[x] = num
            Lrows.append(row)
        bvals = [F2[T[j]] for j in range(k)]
        bT = [ sum(bvals[j]*Lrows[j][x] for j in range(k)) % p for x in rng ]
        b_nonzero = any(bT)
        B = [ (bT[x]-F2[x]) % p for x in rng ]
        inT = [False]*n
        for j in range(k): inT[T[j]] = True
        offZ_out = [(not inT[x]) and offZ[x] for x in rng]   # off-Z, outside T
        base_sp0 = sum(1 for x in rng if inT[x] and offZ[x])
        for fi in range(len(F1s)):
            F1 = F1s[fi]
            avals = [F1[T[j]] for j in range(k)]
            aT = [ sum(avals[j]*Lrows[j][x] for j in range(k)) % p for x in rng ]
            A = [ (aT[x]-F1[x]) % p for x in rng ]
            # ---- TOTAL agreement ----
            base_tot = k; gt = {}
            nzB = []; nzA = []
            for x in rng:
                if inT[x]: continue
                Bx = B[x]
                if Bx == 0:
                    if A[x] == 0: base_tot += 1
                else:
                    nzB.append(Bx); nzA.append(A[x])
            for Ax, Binv in zip(nzA, batch_inv(nzB, p)):
                g = ((-Ax) * Binv) % p
                gt[g] = gt.get(g, 0) + 1
            if base_tot >= a and b_nonzero: bt[fi] = True
            for g, cnt in gt.items():
                if base_tot + cnt >= a:
                    tot = 0
                    for x in rng:
                        if (aT[x] + g*bT[x]) % p == (F1[x] + g*F2[x]) % p: tot += 1
                    if tot >= a:
                        Gs[fi].add(g)
                        cv = tuple((aT[x] + g*bT[x]) % p for x in rng)
                        Ts[fi].add(cv)
                        if want_lambda0: Pgs[fi][g].add(cv)
            # ---- SPORADIC agreement (off Z) ----
            base_sp = base_sp0; gs = {}
            nzB = []; nzA = []
            for x in rng:
                if not offZ_out[x]: continue
                Bx = B[x]
                if Bx == 0:
                    if A[x] == 0: base_sp += 1
                else:
                    nzB.append(Bx); nzA.append(A[x])
            for Ax, Binv in zip(nzA, batch_inv(nzB, p)):
                g = ((-Ax) * Binv) % p
                gs[g] = gs.get(g, 0) + 1
            if base_sp >= a and b_nonzero: bs[fi] = True
            for g, cnt in gs.items():
                if base_sp + cnt >= a:
                    sp = 0
                    for x in rng:
                        if offZ[x] and (aT[x] + g*bT[x]) % p == (F1[x] + g*F2[x]) % p: sp += 1
                    if sp >= a:
                        Ns[fi].add(tuple((aT[x] + g*bT[x]) % p for x in rng))
    out = []
    for fi in range(len(F1s)):
        L0 = None if bt[fi] else max((len(s) for s in Pgs[fi].values()), default=0)
        out.append(dict(nGamma=(p if bt[fi] else len(Gs[fi])),
                        Nbar=(p if bs[fi] else len(Ns[fi])),
                        totcount=(p if bt[fi] else len(Ts[fi])),
                        Lambda0=L0, blow_tot=bt[fi], blow_sp=bs[fi]))
    return out

def rand_codeword_fast(dom, k, p, rnd):
    """a uniform-random codeword of RS[dom,k] (interpolate random values on first k coords)."""
    n = len(dom); T = tuple(range(k))
    dom_arr = np.array([int(x) for x in dom], dtype=object)
    P = _Pmatrix(dom_arr, T, p, True)
    V = np.array([rnd.randrange(p) for _ in range(k)], dtype=object)
    return [int(x) for x in (V @ P) % p]

def cheap_coset_rep(dom, k, p, v):
    """Coset representative of v+C that is 0 on the first k coords (no enumeration).
    f2 = v - interp(v|_{0..k-1}); high degree, weight<=n-k, same coset as v (=> far from C
    whenever v is far, e.g. random v ~ covering radius).  Distance confirmed exactly at
    small n via nearest_codeword; construction reused at large n."""
    n = len(dom); T = tuple(range(k))
    dom_arr = np.array([int(x) for x in dom], dtype=object)
    P = _Pmatrix(dom_arr, T, p, True)
    V = np.array([int(v[i]) % p for i in range(k)], dtype=object)
    c0 = (V @ P) % p
    return [(int(v[x]) - int(c0[x])) % p for x in range(n)]

# ---------------- brute-force reference (validation only) ----------------
def brute_reference(dom, k, a, p, f1, f2):
    """Enumerate ALL p^k codewords and ALL p challenges. Only for tiny (k<=2) cells."""
    n = len(dom)
    # basis of RS[k]: monomials x^0..x^{k-1} evaluated on dom
    basis = [[pow(dom[x], j, p) for x in range(n)] for j in range(k)]
    F1 = [int(f1[x]) % p for x in range(n)]
    F2 = [int(f2[x]) % p for x in range(n)]
    offZ = [F2[x] != 0 for x in range(n)]
    Gamma = set(); Nbar = set(); tot = set()
    # all coefficient vectors
    def gen(coefs):
        if len(coefs) == k:
            c = [0]*n
            for x in range(n):
                s = 0
                for j in range(k): s += coefs[j]*basis[j][x]
                c[x] = s % p
            yield c
            return
        for v in range(p):
            yield from gen(coefs+[v])
    for c in gen([]):
        sp_live = False
        for g in range(p):
            totagr = 0; spagr = 0
            for x in range(n):
                if c[x] == (F1[x] + g*F2[x]) % p:
                    totagr += 1
                    if offZ[x]: spagr += 1
            if totagr >= a:
                Gamma.add(g); tot.add(tuple(c))
            if spagr >= a:
                sp_live = True
        if sp_live:
            Nbar.add(tuple(c))
    return dict(nGamma=len(Gamma), Nbar=len(Nbar), totcount=len(tot))

def validate():
    pr("="*80); pr("VALIDATION: k-subset method vs brute force (all p^k codewords, all p gammas)")
    # tiny cells: n=8 rho=1/4 (k=2), several f2 including open + carve-out
    for (n,k,a,p) in [(8,2,3,41),(8,2,3,73)]:
        assert (p-1)%n==0 and is_prime(p)
        dom = mu_n(n,p); rnd = random.Random(7)
        cases = []
        # open-family: random coset leader
        v = [rnd.randrange(p) for _ in range(n)]
        lead,dist,m2 = coset_leader(dom,k,p,v,use_obj=False)
        cases.append(("open_leader", [rnd.randrange(p) for _ in range(n)], lead))
        # carve-out control: adv680 indicator
        A = set(rnd.sample(range(n), a)); ind = [1 if x in A else 0 for x in range(n)]
        cases.append(("adv680_ind*ctrl", [(-int(dom[x]))%p for x in range(n)], ind))
        # near-codeword control
        u = nearest_codeword(dom,k,p,[rnd.randrange(p) for _ in range(n)],False)[0]
        nc = list(u); nc[0]=(nc[0]+1)%p
        cases.append(("nearcw_w1_ctrl", [0]*n, nc))
        f1s = [f1 for _,f1,_ in cases]
        for name,f1,f2 in cases:
            fast = gamma_nbar_exact(dom,k,a,p,f1,f2,use_obj=False)
            mult = gamma_nbar_multi(dom,k,a,p,[f1],f2)[0]
            ref  = brute_reference(dom,k,a,p,f1,f2)
            ok = all(fast[q]==ref[q]==mult[q] for q in ('nGamma','Nbar','totcount'))
            pr(f"  n={n} k={k} a={a} p={p} {name:<16} "
               f"fast(|G|={fast['nGamma']},Nbar={fast['Nbar']},tot={fast['totcount']}) "
               f"multi(|G|={mult['nGamma']},Nbar={mult['Nbar']},tot={mult['totcount']}) "
               f"ref(|G|={ref['nGamma']},Nbar={ref['Nbar']},tot={ref['totcount']})  "
               f"{'OK' if ok else '*** MISMATCH ***'}")
            if not ok: raise SystemExit("VALIDATION FAILED")
    pr("  validation PASSED (brute == numpy-core == fast-multi-core)\n")

# ---------------- generator battery ----------------
def odd_part_leader(n, k, p, dom, rnd, delta_star, use_obj):
    """Descent-note e_o: parent error of relative weight ~delta_star on mu_{2n},
    odd decimation to mu_n (=> high degree, wt/n ~ 2delta*), then reduce to coset leader."""
    n2 = 2*n
    # find prime multiple domain: need mu_{2n} in same field; use same p if 2n | p-1 else emulate
    if (p-1) % n2 == 0:
        dom2 = mu_n(n2, p)
        # pair fibers: y and -y map to y^2; -y = y * (element of order 2) = y*dom2[n]
        # dom2[i]^2 for i and i+n coincide (since dom2[i+n] = -dom2[i]); child domain = dom2[i]^2, i<n
        eparent = [0]*n2
        w_parent = max(2, int(round(delta_star*n2)))
        supp = rnd.sample(range(n2), min(w_parent, n2))
        for x in supp: eparent[x] = rnd.randrange(1, p)
        # odd part on child index i (i<n): e_o(X_i) with X_i=dom2[i]^2
        #   e(y)=e_even(X)+y e_odd(X); e_odd(X_i) = (e(y)-e(-y))/(2y), y=dom2[i]
        eo = [0]*n
        for i in range(n):
            y = dom2[i]; ym = dom2[i+n]  # = -y
            val = ((eparent[i] - eparent[i+n]) * pow((2*y) % p, -1, p)) % p
            eo[i] = val
        # child domain ordering: X_i = dom2[i]^2 ; must match `dom` (mu_n).  Reindex eo onto dom.
        childX = [pow(dom2[i],2,p) for i in range(n)]
        pos = {childX[i]: i for i in range(n)}
        eo_on_dom = [eo[pos[dom[x]]] for x in range(n)]
        lead = cheap_coset_rep(dom, k, p, eo_on_dom)
        return lead, sum(1 for x in range(n) if lead[x] % p != 0)
    else:
        # fallback: emulate a "generic constant-fraction error" directly on mu_n
        w = min(max(k+1, int(round(2*delta_star*n))), n-1)
        supp = rnd.sample(range(n), w); v = [0]*n
        for x in supp: v[x] = rnd.randrange(1, p)
        lead = cheap_coset_rep(dom, k, p, v)
        return lead, sum(1 for x in range(n) if lead[x] % p != 0)

def build_battery(dom, k, a, p, rnd, use_obj, delta_star=0.4, full=True):
    """Returns list of (name, kind, f2).  kind in {OPEN, CTRL}.
    full=False -> reduced battery (a few OPEN + key controls) for expensive large-n cells."""
    n = len(dom); bat = []
    nrand = 4 if full else 2
    nodd  = 3 if full else 1
    # ---- OPEN family: high-degree high-weight coset leaders (far from C) ----
    for s in range(nrand):                 # random-word coset reps (generic high-in-both)
        v = [rnd.randrange(p) for _ in range(n)]
        bat.append((f"open_randleader_{s}", "OPEN", cheap_coset_rep(dom, k, p, v)))
    for s in range(nodd):                  # descent-note odd-part-of-sparse-parent, coset-reduced
        lead, dist = odd_part_leader(n, k, p, dom, rnd, delta_star, use_obj)
        bat.append((f"open_oddpart_{s}", "OPEN", lead))
    wts = [int(round(0.5*n)), int(round(0.6*n)), (n-k)-1, n-k] if full else [int(round(0.6*n))]
    for wtarget in sorted(set(wts)):       # controlled-weight reps (2delta* .. cover.radius)
        if not (k < wtarget <= n-1): continue
        supp = rnd.sample(range(n), wtarget); v = [0]*n
        for x in supp: v[x] = rnd.randrange(1, p)
        bat.append((f"open_wt{wtarget}", "OPEN", cheap_coset_rep(dom, k, p, v)))
    # ---- CARVE-OUT CONTROLS (NOT the open family) ----
    A = set(rnd.sample(range(n), a)); bat.append(("ctrl_adv680_ind", "CTRL",
                                                  [1 if x in A else 0 for x in range(n)]))
    for wt in ((1, 2) if full else (1,)):  # near-codeword (small weight off a codeword)
        cw = rand_codeword_fast(dom, k, p, rnd)
        nc = list(cw)
        for x in rnd.sample(range(n), wt): nc[x] = (nc[x]+rnd.randrange(1,p))%p
        bat.append((f"ctrl_nearcw_w{wt}", "CTRL", cheap_coset_rep(dom, k, p, nc)))
    if full:
        bat.append(("ctrl_antipodal", "CTRL", [1 if x < n//2 else (p-1) for x in range(n)]))
    return bat

def f1_pool(dom, k, a, p, rnd, use_obj, ntry=3):
    """Line base points f1.  Use NON-codeword (far) words so gamma=0 is not trivially live
    (f1 in C makes the codeword c=f1 agree fully at gamma=0 -> a spurious +1 that is the
    fixed-word L-bar contribution, not the challenge structure).  Random words are ~covering-
    radius far from C generically; also a coset representative.  Plus f1=zero kept LAST as a
    labeled reference exposing exactly that trivial +1."""
    n = len(dom)
    pool = []
    pool.append(("f1_cosetrep", cheap_coset_rep(dom,k,p,[rnd.randrange(p) for _ in range(n)])))
    for i in range(max(1,ntry)):
        pool.append((f"f1_rand{i}", [rnd.randrange(p) for _ in range(n)]))
    pool.append(("f1_zeroCW*", [0]*n))   # codeword: gamma=0 trivially live (reference)
    return pool

# ---------------- per-cell run ----------------
def phase_label(n,k,a,p):
    w = a-k; rho=k/n
    K = min(2*a, n)
    thr = (1/(2*(w/n)))*(1+log2(K)) if w>0 else float('inf')
    return dict(w=w, rho=rho, aJ=(rho**0.5)*n, nk=n-k, thr=thr,
                inphase=(log2(p)>thr), pastJ=((n-a) > (1-rho**0.5)*n))

def run_cell(n, k, a, p, seed=1, full_battery=True, templates=None, tag="", nf1=5, full_bat=True):
    use_obj = p.bit_length() > 30
    rnd = random.Random(seed); dom = mu_n(n, p)
    ph = phase_label(n,k,a,p)
    annealed = comb(n,a)*(p**(k+1-a)) if a>=k+1 else float('inf')  # E_{f2}[N-bar] ~ A(a) (B8)
    pr("="*100)
    pr(f"CELL {tag}  n={n} k={k} a=t+1={a}  rho={ph['rho']:.3f}  w=a-k={ph['w']}  "
       f"n-k(cov.rad)={ph['nk']}  Johnson_a={ph['aJ']:.2f}")
    pr(f"  p={p} (~2^{log2(p):.1f})  in-phase thr~2^{ph['thr']:.1f} -> "
       f"{'IN-PHASE(mean-dead)' if ph['inphase'] else 'OUT(gas-alive)'}  |  "
       f"past-Johnson={ph['pastJ']}  |  a<=n-k(sporadic nontrivial)={a<=ph['nk']}  a>=k={a>=k}")
    pr(f"  annealed E[N-bar]=C(n,a)p^(k+1-a) ~ {float(annealed):.2e}  (B8: mean gas; held ~const across ladder)")
    if a > ph['nk']:
        pr(f"  NOTE: a={a} > n-k={ph['nk']} => sporadic N-bar is FORCED 0 (covering-radius bound); "
           f"only |Gamma| is nontrivial here.")
    subs = comb(n,k)
    pr(f"  C(n,k)={subs:,} k-subsets per (f1,f2) evaluation")
    rows = []
    bat = build_battery(dom,k,a,p,rnd,use_obj,full=full_bat) if full_battery else \
          [(nm,knd,f2) for (nm,knd,f2) in templates]
    f1list = f1_pool(dom,k,a,p,rnd,use_obj,ntry=nf1)
    confirm_dist = (comb(n,k) <= 60000)   # exact dist(f2,C) affordable only for small C(n,k)
    for name, kind, f2 in bat:
        d2 = poly_degree(dom, f2, p)
        wt2 = sum(1 for x in range(n) if int(f2[x])%p != 0)
        # exact distance to C (far-from-code confirmation) only where C(n,k) small enough
        if confirm_dist:
            _, m2agr = nearest_codeword(dom,k,p,f2,use_obj); dist2 = n - m2agr
            dstr = f"d(f2,C)={dist2}"
        else:
            dstr = f"d(f2,C)<={wt2}"   # <= weight (coset rep); far-ness validated at small n
        # one enumeration per f2, all f1 shared (fast pure-python multi-core)
        res = gamma_nbar_multi(dom,k,a,p,[f1 for _,f1 in f1list], f2)
        best = None
        for (f1n,_), r in zip(f1list, res):
            r = dict(r); r['f1'] = f1n
            if best is None or (r['nGamma'],r['Nbar']) > (best['nGamma'],best['Nbar']):
                best = r
        # reduction check  N-bar <= |Gamma| . Lambda0  (skip under blowup: Lambda0 ill-defined)
        if best['Lambda0'] is None:
            red_ok = "N/A(blowup)"
        else:
            red_ok = best['Nbar'] <= best['nGamma']*max(1,best['Lambda0'])
        flag = ""
        if best['blow_tot'] or best['blow_sp']:
            flag = " [BLOWUP=>f2 near-code carve-out, translation-discharged; NOT open worst-case]"
        lam0s = "  -" if best['Lambda0'] is None else f"{best['Lambda0']:>3}"
        pr(f"  [{kind}] {name:<20} deg={d2:>3} wt={wt2:>3}(={wt2/n:.2f}n) {dstr:<12} "
           f"|Gamma|={best['nGamma']:>6} Nbar={best['Nbar']:>5} "
           f"DIAG-totcount={best['totcount']:>6} Lam0={lam0s} "
           f"[Nbar<=|G|Lam0:{red_ok}] f1={best['f1']}{flag}")
        rows.append(dict(name=name, kind=kind, deg=d2, wt=wt2, red_ok=red_ok, **best))
    # worst OPEN (exclude blowups = secretly-near-code)
    opens = [r for r in rows if r['kind']=="OPEN" and not (r['blow_tot'] or r['blow_sp'])]
    ctrls = [r for r in rows if r['kind']=="CTRL"]
    wG = max(opens, key=lambda r: r['nGamma']) if opens else None
    wN = max(opens, key=lambda r: r['Nbar']) if opens else None
    if wG:
        pr(f"  >>> OPEN worst |Gamma|={wG['nGamma']} (Nbar={wG['Nbar']}, deg={wG['deg']}, "
           f"wt={wG['wt']}={wG['wt']/n:.2f}n) via {wG['name']}")
        pr(f"  >>> OPEN worst Nbar   ={wN['Nbar']} (|Gamma|={wN['nGamma']}) via {wN['name']}")
    if ctrls:
        cg = max(ctrls, key=lambda r: r['nGamma'])
        pr(f"  --- CTRL worst |Gamma|={cg['nGamma']} (Nbar={cg['Nbar']}) via {cg['name']} "
           f"[carve-out, NOT open-family evidence]")
    return dict(n=n,k=k,a=a,p=p, rows=rows,
                open_maxG=(wG['nGamma'] if wG else 0),
                open_maxN=(wN['Nbar'] if wN else 0),
                worstGrow=wG, worstNrow=wN)

def growth_fit(ladder, label):
    """ladder: list of dicts with n, open_maxG, open_maxN.  Report log-log slope + R^2."""
    pr("-"*100)
    pr(f"GROWTH FIT [{label}]  (n | OPEN worst |Gamma| | OPEN worst N-bar)")
    ns = [d['n'] for d in ladder]
    for d in ladder:
        n=d['n']
        pr(f"   n={n:>3}: |Gamma|={d['open_maxG']:>5}  N-bar={d['open_maxN']:>5}  "
           f"|G|/n={d['open_maxG']/n:.3f}  |G|/(n log2 n)={d['open_maxG']/(n*log2(n)):.4f}  "
           f"N/n={d['open_maxN']/n:.3f}")
    def fit(ys):
        xs=[math.log(d['n']) for d in ladder]
        yv=[math.log(max(1,y)) for y in ys]
        m=len(xs); mx=sum(xs)/m; my=sum(yv)/m
        sxx=sum((x-mx)**2 for x in xs); sxy=sum((xs[i]-mx)*(yv[i]-my) for i in range(m))
        syy=sum((y-my)**2 for y in yv)
        sl=sxy/sxx if sxx>0 else float('nan')
        r2=(sxy*sxy/(sxx*syy)) if sxx>0 and syy>0 else float('nan')
        return sl, r2
    slG,r2G = fit([d['open_maxG'] for d in ladder])
    slN,r2N = fit([d['open_maxN'] for d in ladder])
    pr(f"   |Gamma| ~ n^alpha : alpha={slG:.3f}  R^2={r2G:.4f}   "
       f"(alpha~1 => Theta(n); alpha~0 => O(1); alpha>=2 => super-linear/uptick)")
    pr(f"   N-bar   ~ n^alpha : alpha={slN:.3f}  R^2={r2N:.4f}")
    pr(f"   [SCALE CAVEAT: {len(ns)} points, n<=64 CANNOT separate poly(n) from O(1).]")
    return slG,r2G,slN,r2N

# ---------------- primes: hold the annealed mean E[N-bar] ~ const across the ladder ----
# E[N-bar] = C(n,a) p^(k+1-a) = C(n,a) p^-(w-1).  To pin it at ~1/mult set p ~ (mult C(n,a))^(1/(w-1)).
# This keeps the MEAN gas fixed & mean-dead as n grows (so a change in the WORST case is real,
# not a dilution artifact), and stays int64-small (fast, exact) -- unlike the exp-in-n Lambda_max
# threshold.  p-robustness (below) confirms the worst case has plateaued (in-phase).
def cell_prime(n, k, a, mult=3):
    w = a-k
    if w <= 1:
        base = comb(n,a)*mult
    else:
        base = int(round((comb(n,a)*mult) ** (1.0/(w-1))))
    return find_prime_1modn(n, max(base, 4*n))

def run_ladder(cells, label, seed=1):
    """cells: list of (n,k,a). First cell = full battery; rest = reduced (open+controls, nf1=3)."""
    pr("#"*100); pr(f"# LADDER  {label}   (fixed k, fixed excess w=a-k; per-n IN-PHASE prime)")
    pr("#"*100)
    R = []
    for i,(n,k,a) in enumerate(cells):
        p = cell_prime(n,k,a)
        R.append(run_cell(n,k,a,p,seed=seed, full_battery=True,
                          tag=label, nf1=(5 if i==0 else 3), full_bat=(i==0)))
    growth_fit(R, label)
    return R

if __name__ == "__main__":
    t0 = time.time()
    validate()

    # ===== Fixed-k ladders: hold code dimension k and list excess w=a-k FIXED, grow n.
    #       Per-n prime at the in-phase threshold (annealed mean held ~const, mean-dead).
    #       Rate rho=k/n falls as n grows (labeled); this is the accessible growth probe
    #       (fixed-RATE ladders need C(n,rho*n) subsets = infeasible past n~16-32).

    # LADDER A: k=2, w=2 -> a=4.  n in {16,32,64}.  smallest dimension, deepest reach (cheap).
    RA = run_ladder([(16,2,4),(32,2,4),(64,2,4)], "k=2 w=2 (rho=1/8,1/16,1/32)")

    # LADDER B: k=4, w=2 -> a=6.  n in {16,32} (n=16 is rho=1/4, deployed-ish; n=64 k=4 too slow).
    RB = run_ladder([(16,4,6),(32,4,6)], "k=4 w=2 (n=16:rho=1/4, 32:1/8)")

    # P-ROBUSTNESS: at fixed n=32,k=4,a=6 sweep p from gas-alive up through mean-dead, showing
    # the worst-case OPEN |Gamma| PLATEAU (the quenched in-phase value we report on the ladder).
    pr("#"*100); pr("# P-ROBUSTNESS (n=32,k=4,a=6): OPEN worst |Gamma| vs p  (gas-alive -> plateau)")
    pr("#"*100)
    base = comb(32,6)*3
    for multp in (0.02, 0.1, 0.5, 1, 3, 20, 200):
        p2 = find_prime_1modn(32, max(4*32, int(base*multp)))
        dom2 = mu_n(32,p2); rnd=random.Random(1); use_obj=p2.bit_length()>30
        mean = comb(32,6)*(p2**(4+1-6))
        bat = build_battery(dom2,4,6,p2,rnd,use_obj,full=False)
        f1s = [f1 for _,f1 in f1_pool(dom2,4,6,p2,rnd,use_obj,ntry=2)]
        best=None
        for nm,knd,f2 in bat:
            if knd!="OPEN": continue
            for r in gamma_nbar_multi(dom2,4,6,p2,f1s,f2):
                if r['blow_tot'] or r['blow_sp']: continue
                if best is None or (r['nGamma'],r['Nbar'])>(best['nGamma'],best['Nbar']): best=r
        pr(f"   p=2^{log2(p2):5.1f} (E[Nbar]~{float(mean):8.2e}): "
           f"OPEN worst |Gamma|={best['nGamma']:>7} Nbar={best['Nbar']:>6} "
           f"|Gamma|/p={best['nGamma']/p2:.2e}")

    # rho=1/2 DEGENERACY note (a>n-k forces sporadic N-bar=0; |Gamma| still measured)
    pr("#"*100); pr("# rho=1/2 SPORADIC DEGENERACY  (deployed rate): a past-Johnson > n-k => N-bar==0")
    pr("#"*100)
    for (n,k) in [(16,8)]:
        a = round(0.6*n)   # deployed past-Johnson agreement
        p = find_prime_1modn(n, 2**20)
        run_cell(n,k,a,p,seed=1, full_battery=True, tag="rho=1/2 (deployed)", nf1=4)

    pr(f"\n[total wall time {time.time()-t0:.1f}s]")
