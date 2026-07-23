#!/usr/bin/env python3
"""badgamma_hunt.py -- the HARMFUL count: exact bad-challenge enumeration.

The cluster-class N-bar (LineDecoding sporAgr) is |F| for pair-agreeing 'blowup' lines
(the 680 template) but those challenges are HARMLESS (excluded from mcaBadFrac by the
PairAgreesOn clause). The quantity that actually bounds MCA soundness is

    BADGAMMA(f1,f2) = #{ gamma : exists S, |S|>=(1-delta)n, AgreesOn(f1+gamma f2, C) on S,
                                 and NOT PairAgreesOn(f1,f2) on S }

and the HARMFUL cluster codewords are those c that sporadic-cluster with a NON-pair-agreeing
witness. We enumerate these EXACTLY and p-independently (every bad gamma has a codeword
agreeing on |S|>=m>k points, so c = interp on a k-subset of S; Case-A/persistent blowup
families are pair-agreeing hence excluded automatically).

Sweeps e2 and structure; scales n. If BADGAMMA / poly(n) grows across 16->32->64 that is a
real counterexample (security). If it stays O(1)/O(n), it is evidence the harmful gas is dead.
"""
import sys, random, time
from itertools import combinations
from math import comb, log2
import numpy as np
from experiments.e2_hunt_fast import (mu_n, find_prime_1modn, _Pmatrix, nearest_codeword,
                                      rand_codeword, poly_degree, excess_e2)

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

def pair_agrees_on(dom_arr, f1, f2, S, k, p, use_obj):
    """exists codewords c1=f1 on S and c2=f2 on S (both interpolable on S)."""
    S = list(S)
    if len(S) <= k: return True
    dtype = object if use_obj else np.int64
    base = tuple(S[:k])
    P = _Pmatrix(dom_arr, base, p, use_obj)
    F1 = np.array([int(f1[x]) % p for x in range(len(f1))], dtype=dtype)
    F2 = np.array([int(f2[x]) % p for x in range(len(f2))], dtype=dtype)
    c1 = (F1[list(base)] @ P) % p
    c2 = (F2[list(base)] @ P) % p
    ok1 = all(int(c1[x]) == int(F1[x]) for x in S)
    ok2 = all(int(c2[x]) == int(F2[x]) for x in S)
    return ok1 and ok2

def bad_and_harmful(dom, k, m, p, f1, f2, use_obj=None):
    """returns (num_bad_gamma, num_harmful_codewords). Exact, p-independent.
    delta = (n-m)/n so (1-delta)n = m: S must have size >= m."""
    from collections import Counter, defaultdict
    n = len(dom)
    if use_obj is None: use_obj = p.bit_length() > 30
    dtype = object if use_obj else np.int64
    dom_arr = np.array([int(x) for x in dom], dtype=dtype)
    F1 = np.array([int(x) % p for x in f1], dtype=dtype)
    F2 = np.array([int(x) % p for x in f2], dtype=dtype)
    bad_gammas = set()
    harmful_words = set()
    # enumerate k-subsets of univ (agreement set S of a bad witness has >=m>k pts, so a k-subset of S exists)
    for T in combinations(range(n), k):
        P = _Pmatrix(dom_arr, T, p, use_obj)
        a = (F1[list(T)] @ P) % p
        b = (F2[list(T)] @ P) % p
        A = (a - F1) % p; B = (b - F2) % p
        mask_out = np.ones(n, dtype=bool); mask_out[list(T)] = False
        Bz = B[mask_out]; Az = A[mask_out]
        outidx = np.arange(n)[mask_out]
        zeroB = (Bz == 0)
        # candidate gammas: sporadic (B!=0 -> gamma=-A/B); Case-A persistent handled below
        pers = k + int(np.count_nonzero(zeroB & (Az == 0)))
        # collect gamma -> the codeword c = a + gamma b, then its agreement set S
        cand_g = defaultdict(int)
        nz = ~zeroB
        Anz = Az[nz]; Bnz = Bz[nz]
        gl = [((-int(Anz[i])) * pow(int(Bnz[i]) % p, -1, p)) % p for i in range(len(Anz))]
        for g_ in gl: cand_g[g_] += 1
        for g_, cnt in cand_g.items():
            # full agreement of c=a+g b with line word
            cv = (a + g_*b) % p
            gword = (F1 + g_*F2) % p
            S = frozenset(x for x in range(n) if int(cv[x]) == int(gword[x]))
            if len(S) >= m:
                if not pair_agrees_on(dom_arr, f1, f2, S, k, p, use_obj):
                    bad_gammas.add(g_)
                    harmful_words.add(tuple(int(x) for x in cv))
        # Case A (pers>=m): the whole line clusters, but its witness set (>= m pers pts) has
        # a=f1 and b=f2 there -> PairAgreesOn -> harmless. Skip (never bad).
    return len(bad_gammas), len(harmful_words)

def gen_battery(dom, k, m, p, rnd):
    n = len(dom); bat = []
    u0 = rand_codeword(dom, k, p, rnd)
    for w_err in sorted(set([m, m+1, (n+m)//2, n-1, n-k, n-k-1])):
        if not (1 <= w_err <= n): continue
        supp = rnd.sample(range(n), w_err); f2 = [0]*n
        for x in supp: f2[x] = rnd.randrange(1, p)
        bat.append((f"randsupp_w{w_err}", f2))
    A = rnd.sample(range(n), m); bat.append(("ind_mset", [1 if x in A else 0 for x in range(n)]))
    for s in sorted(set([m, m+2, (m+n)//2, n-1])):
        if m <= s <= n-1:
            A = rnd.sample(range(n), s); bat.append((f"ind_s{s}", [1 if x in A else 0 for x in range(n)]))
    bat.append(("antipodal", [1 if x < n//2 else (p-1) for x in range(n)]))
    # the exact 680 pairing that gives the |F| blowup: f1 = (-x) (x) f2, f2 = indicator
    A = set(rnd.sample(range(n), m)); f2i = [1 if x in A else 0 for x in range(n)]
    f1i = [(-int(dom[x])) % p if x in A else 0 for x in range(n)]
    bat.append(("680_blowup*", f2i, f1i))       # 3-tuple: carries its own adversarial f1
    q = n//4
    for nc in sorted(set([q//2, q-1, q])):
        if not (1 <= nc <= q): continue
        cos = rnd.sample(range(q), nc); A = set()
        for i in cos:
            for tt in range(4): A.add((i+tt*q) % n)
        if len(A) >= m: bat.append((f"cosetind_{nc}", [1 if x in A else 0 for x in range(n)]))
    return bat

def f1_pool(dom, k, m, p, rnd, ntry=4):
    n = len(dom)
    pool = [("zero", [0]*n), ("negdom", [(-int(dom[x])) % p for x in range(n)])]
    for _ in range(ntry): pool.append(("rand", [rnd.randrange(p) for _ in range(n)]))
    return pool

def run(n, k, m, p, seed=1, tag=""):
    rnd = random.Random(seed); dom = mu_n(n, p)
    w = m-k; rho=k/n; dJ=1-rho**0.5; delta=(n-m)/n; t=m-1
    K=min(2*m,n); thr=(1/(2*(w/n)))*(1+log2(K)); inph=log2(p)>thr
    pr("="*96)
    pr(f"n={n} k={k} m={m} w={w} rho={rho:.3f} delta={delta:.3f} J={dJ:.3f} "
       f"{'PAST-J' if delta>dJ else '<J'} t={t} p~2^{log2(p):.1f} thr={thr:.1f} "
       f"{'IN-PHASE' if inph else 'OUT'} {tag}")
    pr(f"  {'f2 type':<15}{'d2':>4}{'e2':>4}{'badGam':>8}{'harmful':>9}{'bestf1':>9}")
    rows = []
    for item in gen_battery(dom, k, m, p, rnd):
        if len(item) == 3:
            name, f2, f1fix = item
            d2 = poly_degree(dom, f2, p); e2, _ = excess_e2(dom, k, p, f2)
            bg, hw = bad_and_harmful(dom, k, m, p, f1fix, f2); bf1 = "adv*"
        else:
            name, f2 = item
            d2 = poly_degree(dom, f2, p); e2, _ = excess_e2(dom, k, p, f2)
            bg = hw = -1; bf1 = ""
            for f1n, f1 in f1_pool(dom, k, m, p, rnd):
                b, h = bad_and_harmful(dom, k, m, p, f1, f2)
                if b > bg: bg, hw, bf1 = b, h, f1n
        pr(f"  {name:<15}{d2:>4}{e2:>4}{bg:>8}{hw:>9}{bf1:>9}")
        rows.append((name, d2, e2, bg, hw))
    mx = max(rows, key=lambda r: r[3])
    pr(f"  >>> worst BADGAMMA={mx[3]} (harmful codewords={mx[4]}) at f2={mx[0]} (d2={mx[1]}, e2={mx[2]})")
    return rows, mx

if __name__ == "__main__":
    t0 = time.time()
    R = {}
    R[16] = run(16, 5, 8, 10337, tag="n16 in-phase")
    R[32] = run(32, 5, 8, find_prime_1modn(32, 2**27), tag="n32 in-phase")
    R[64] = run(64, 4, 7, find_prime_1modn(64, 2**52), tag="n64 in-phase (k4)")
    pr("="*96); pr("GROWTH of worst HARMFUL bad-challenge count across scales:")
    for n in sorted(R):
        _, mx = R[n]
        pr(f"  n={n:>3}: badGam={mx[3]:>4} harmful={mx[4]:>4}  f2={mx[0]:<13} e2={mx[2]:>3}  badGam/n={mx[3]/n:.3f}")
    pr(f"[total {time.time()-t0:.1f}s]")
