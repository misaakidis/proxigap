"""ROUND 478 — the valuation profile of a pair-free set, and the general kill.

Exact q-adic valuation in Z[x]/(x^h+1) via the u = x-1 basis:
    v(y) = min_{c_i != 0} ( i + h*v_2(c_i) ),   c_i = sum_k y_k C(k,i)
(the values i + h*v_2(c_i) are pairwise distinct for i < h, so the min is unique).

Tests: (1) the profile law   v(eps_r) = v(eps_1)  <=>  C(w-1, r-1) odd;
       (2) the general kill  "exactly one i in R has C(p_1, j_1-i) odd  =>  stratum empty",
           R = { i : C(w-1,2i) odd },  checked for SOUNDNESS against exhaustive counts.
"""
from itertools import combinations
from math import comb
import random

def val(y, h):
    c = [sum(y[k]*comb(k, i) for k in range(i, h)) for i in range(h)]
    best = None
    for i, ci in enumerate(c):
        if ci:
            v2 = 0; t = ci
            while t % 2 == 0: t //= 2; v2 += 1
            s = i + h*v2
            if best is None or s < best: best = s
    return best if best is not None else float('inf')

def esym_x(A, h):
    e = [[0]*h for _ in range(len(A)+1)]; e[0][0] = 1
    for a in A:
        for i in range(len(A), 0, -1):
            src = e[i-1]
            for k in range(h):
                if src[k]:
                    idx, sg = k+a, 1
                    while idx >= h: idx -= h; sg = -sg
                    e[i][idx] += sg*src[k]
    return e

def profile_law(n, w, cap=3000, seed=5):
    h = n//2
    pool = [tuple(sorted(C[i] + h*((mask >> i) & 1) for i in range(w)))
            for C in combinations(range(h), w) for mask in range(1 << w)]
    random.seed(seed)
    if len(pool) > cap: pool = random.sample(pool, cap)
    bad = 0
    for U in pool:
        e = esym_x(list(U), h)
        v = [val(e[r], h) for r in range(w+1)]
        for i in range(w//2):
            r = 2*i+1
            if (comb(w-1, r-1) % 2 == 1) != (v[r] == v[1]): bad += 1
    return len(pool), bad

def oddb(a, b): return 0 if (b < 0 or b > a) else int((b & ~a) == 0)

def kill_predicts_empty(m, j, t):
    w = 2*t; p1 = (m-w)//2; j1 = (j-1)//2
    if p1 < 0: return False
    R = [i for i in range(t) if comb(w-1, 2*i) % 2]
    return sum(oddb(p1, j1-i) for i in R) == 1

if __name__ == "__main__":
    for n in (16, 32):
        for w in (2, 4, 6, 8):
            if w > n//2: continue
            N, bad = profile_law(n, w)
            print(f"profile law  n={n:3d} w={w}: {N:5d} sets -> {'HOLDS' if bad == 0 else f'FAILS({bad})'}")
    meas = {("n=16", 6): {1:[56,0,0,0], 3:[56,240,96,0], 5:[56,0,0,0]},
            ("n=32", 14): {1:[11440,0,0,0,0,0,0,0], 3:[11440,10080,6528,0,0,0,0,0],
                           5:[11440,0,0,0,0,0,0,0], 7:[11440,70560,299648,280960,41728,11776,7168,0],
                           9:[11440,0,0,0,0,0,0,0], 11:[11440,10080,6528,0,0,0,0,0],
                           13:[11440,0,0,0,0,0,0,0]}}
    for (nm, m), tab in meas.items():
        fp = caught = tot = 0
        for j, row in tab.items():
            for t, cnt in enumerate(row):
                if t == 0: continue
                tot += 1
                if kill_predicts_empty(m, j, t):
                    if cnt > 0: fp += 1
                    else: caught += 1
        print(f"general kill {nm}: {tot} strata | false positives {fp} | emptiness caught {caught}")
