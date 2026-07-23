#!/usr/bin/env python3
"""e2_sporadic_hunt.py -- CORRECT counterexample hunt using the ACTUAL N-bar object.

N-bar (cluster class, LineDecoding.lean lines 53-59, 248-252):
    N-bar(f1,f2) = |{ c in C : exists gamma, sporAgr(f1,f2,gamma,c) >= t+1 }|,
    sporAgr = agreement of c with f1+gamma f2 ONLY on supp(f2) = univ \\ Z(f2).
    persAgr = agreement on Z(f2) (challenge-independent) -> the OTHER class, bounded by L-bar.

The bridge (mcaErrorLE_of_lineKernel_main) lets us pick, per non-scalar line, the BEST
codeword translate (w,v in C): bound N-bar(f1-w, f2-v).  Translating f2 by v MOVES Z(f2),
converting blowup agreement into persistent (harmless) agreement.  So the true adversary must
make N-bar super-poly for EVERY translate (w,v).

This script computes the CORRECT sporadic N-bar, and searches translates, so the B10
'blowup' (which my total-agreement count mis-measured as |F|) is scored honestly.
"""
import sys, random, time
from itertools import combinations
from math import comb, log2
import numpy as np
from experiments.e2_hunt_fast import (mu_n, find_prime_1modn, _Pmatrix, nearest_codeword,
                                      coset_leader, rand_codeword, poly_degree, excess_e2)

def pr(*a, **k):
    print(*a, **k); sys.stdout.flush()

def compute_Nbar_spor(dom, k, m, p, f1, f2, use_obj=None, return_info=False):
    """CORRECT N-bar: codewords with SPORADIC cluster (agreement on supp(f2)) >= t+1 = m."""
    from collections import Counter
    n = len(dom)
    if use_obj is None: use_obj = p.bit_length() > 30
    dtype = object if use_obj else np.int64
    supp = [x for x in range(n) if int(f2[x]) % p != 0]
    if len(supp) < m:            # sporAgr <= |supp| < m -> no cluster possible
        return (0, False, len(supp)) if return_info else 0
    dom_arr = np.array([int(x) for x in dom], dtype=dtype)
    F1 = np.array([int(x) % p for x in f1], dtype=dtype)
    F2 = np.array([int(x) % p for x in f2], dtype=dtype)
    supp_arr = np.array(supp)
    cluster = set(); blowup = False; blow_lines = 0
    for T in combinations(supp, k):
        P = _Pmatrix(dom_arr, T, p, use_obj)
        a = (F1[list(T)] @ P) % p
        b = (F2[list(T)] @ P) % p
        A = (a - F1) % p; B = (b - F2) % p
        # restrict to supp \ T
        Tset = set(T)
        outsupp = [x for x in supp if x not in Tset]
        Ao = np.array([A[x] for x in outsupp], dtype=dtype)
        Bo = np.array([B[x] for x in outsupp], dtype=dtype)
        zeroB = (Bo == 0)
        pers = k + int(np.count_nonzero(zeroB & (Ao == 0)))   # sporadic-persistent within supp
        if pers >= m:
            if int(np.count_nonzero(b != 0)) > 0:
                blowup = True; blow_lines += 1
            else:
                cluster.add(tuple(int(x) for x in a))
            continue
        need = max(1, m - pers)
        nz = ~zeroB
        Anz = Ao[nz]; Bnz = Bo[nz]
        gammas = [((-int(Anz[i])) * pow(int(Bnz[i]) % p, -1, p)) % p for i in range(len(Anz))]
        for g_, c_ in Counter(gammas).items():
            if c_ >= need:
                cv = (a + g_*b) % p
                gword = (F1 + g_*F2) % p
                # sporadic agreement = agreement on supp only
                spor = int(np.count_nonzero(cv[supp_arr] == gword[supp_arr]))
                if spor >= m:
                    cluster.add(tuple(int(x) for x in cv))
    val = p if blowup else len(cluster)
    return (val, blowup, len(supp)) if return_info else val

def translate_candidates(dom, k, m, p, f, rnd, ntry=3):
    """codewords v in C to try as translates of f (to move Z(f-v) / reduce weight)."""
    n = len(dom)
    cands = [("0", [0]*n)]
    u, agr = nearest_codeword(dom, k, p, f)          # global nearest -> min-weight leader
    cands.append(("near", u))
    # constant codewords (shift by scalar) -- moves an indicator's zero-set
    for s in set([1, p-1]):
        cands.append((f"const{s}", [s]*n))
    for _ in range(ntry):
        cands.append(("rand", rand_codeword(dom, k, p, rnd)))
    return cands

def best_translate_Nbar(dom, k, m, p, f1, f2, rnd, wtries=3, vtries=3):
    """min over translates (w,v) of N-bar(f1-w, f2-v). This is what the theorem may use."""
    n = len(dom)
    vc = translate_candidates(dom, k, m, p, f2, rnd, vtries)
    best = None; bestraw = None
    for vn, v in vc:
        f2v = [(int(f2[x]) - v[x]) % p for x in range(n)]
        if all(x % p == 0 for x in f2v):   # f2-v in C: line degenerate, skip (f2 in C handled sep)
            continue
        wc = translate_candidates(dom, k, m, p, f1, rnd, wtries)
        for wn, w in wc:
            f1w = [(int(f1[x]) - w[x]) % p for x in range(n)]
            nb = compute_Nbar_spor(dom, k, m, p, f1w, f2v)
            if best is None or nb < best[0]:
                best = (nb, f"v={vn},w={wn}")
    return best

def gen_battery(dom, k, m, p, rnd):
    """high-degree structured generators, swept over e2 (leader weight)."""
    n = len(dom); bat = []
    u0 = rand_codeword(dom, k, p, rnd)
    for w_err in sorted(set([m, m+1, (n+m)//2, n-1, n-2, n-k, n-k-1])):
        if not (1 <= w_err <= n): continue
        supp = rnd.sample(range(n), w_err); f2 = [0]*n
        for x in supp: f2[x] = rnd.randrange(1, p)   # random high-deg supported on w_err pts
        bat.append((f"randsupp_w{w_err}", f2))
    A = rnd.sample(range(n), m); bat.append(("ind_mset", [1 if x in A else 0 for x in range(n)]))
    for s in sorted(set([m, m+2, (m+n)//2, n-1])):
        if m <= s <= n-1:
            A = rnd.sample(range(n), s); bat.append((f"ind_s{s}", [1 if x in A else 0 for x in range(n)]))
    bat.append(("antipodal", [1 if x < n//2 else (p-1) for x in range(n)]))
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
    for _ in range(ntry):
        pool.append(("rand", [rnd.randrange(p) for _ in range(n)]))
    # adversarial: f1 = codeword on the same supp structure as f2 (force common near-codeword set)
    return pool

def run(n, k, m, p, seed=1, tag=""):
    rnd = random.Random(seed); dom = mu_n(n, p)
    w = m-k; rho=k/n; dJ=1-rho**0.5; delta=(n-m)/n; t=m-1
    K=min(2*m,n); thr=(1/(2*(w/n)))*(1+log2(K)); inph=log2(p)>thr
    pr("="*96)
    pr(f"n={n} k={k} m={m} w={w} rho={rho:.3f} delta={delta:.3f} J={dJ:.3f} "
       f"{'PAST-J' if delta>dJ else '<J'} t={t} p~2^{log2(p):.1f} thr={thr:.1f} "
       f"{'IN-PHASE' if inph else 'OUT'} {tag}")
    pr(f"  {'f2 type':<15}{'d2':>4}{'e2':>4}{'|supp|':>7}{'Nbar_raw':>10}{'Nbar_best':>11}{'via':>16}")
    rows = []
    for name, f2 in gen_battery(dom, k, m, p, rnd):
        d2 = poly_degree(dom, f2, p)
        e2, m2 = excess_e2(dom, k, p, f2)
        # raw N-bar maximized over an f1 pool (adversarial base), no translation
        raw = -1
        for f1n, f1 in f1_pool(dom, k, m, p, rnd):
            v = compute_Nbar_spor(dom, k, m, p, f1, f2)
            if v > raw: raw = v; rawf1 = f1
        # best over translates for the WORST f1 (does the theorem's translate rescue it?)
        bt = best_translate_Nbar(dom, k, m, p, rawf1, f2, rnd)
        supp = sum(1 for x in range(n) if f2[x] % p != 0)
        pr(f"  {name:<15}{d2:>4}{e2:>4}{supp:>7}{raw:>10}{bt[0]:>11}{bt[1]:>16}")
        rows.append((name, d2, e2, supp, raw, bt[0], bt[1]))
    mxraw = max(rows, key=lambda r: r[4])
    mxbest = max(rows, key=lambda r: r[5])
    pr(f"  >>> worst RAW N-bar={mxraw[4]} (f2={mxraw[0]}, e2={mxraw[2]})")
    pr(f"  >>> worst BEST-TRANSLATE N-bar={mxbest[5]} (f2={mxbest[0]}, e2={mxbest[2]}, via {mxbest[6]})")
    return rows, mxbest

if __name__ == "__main__":
    t0 = time.time()
    R = {}
    R[16] = run(16, 5, 8, 10337, tag="n16 in-phase")
    R[32] = run(32, 5, 8, find_prime_1modn(32, 2**27), tag="n32 in-phase")
    R[64] = run(64, 4, 7, find_prime_1modn(64, 2**52), tag="n64 in-phase (k4)")
    pr("="*96); pr("GROWTH of the (best-translate) worst N-bar across scales:")
    for n in sorted(R):
        _, mx = R[n]
        pr(f"  n={n:>3}: bestNbar={mx[5]:>5}  f2={mx[0]:<14} e2={mx[2]:>3}  /n={mx[5]/n:.3f}")
    pr(f"[total {time.time()-t0:.1f}s]")
