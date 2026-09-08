#!/usr/bin/env python3
"""
NS1003 section 69 -- the depth-2 locus for two removed points, exactly, at h = 16, 32, 64, 128: (DR') is refuted
and replaced by  4 | e_j(T)  ==>  j = h/2 - 1 and 16 | (a - b).

By section 63(a), for a fold V with 2 | e_j(V) and a section s,  4 | e_j(T_s)  <=>  sum_{v in s} wbar_v = tau,
where wbar_v = u^v ebar_{j-1}(V \\ v) (the section map L_V) and tau = (e_j(V)/2) mod 2, both in A = F_2[u]/(u^h - 1).
So "some section over V has depth 2 on layer j" is exactly "tau lies in the F_2-span of the wbar_v" -- a finite
linear-algebra question, decided here for every two-point fold V = Z/h \\ {0, 2^e} (only e matters, by translation
and Galois dilation) on every divisible layer (v_2(j+1) + e >= log2 h + 1, section 68):
   tau in im L_V  <=>  j = h/2 - 1 (the middle layer) and e >= 4, i.e. 16 | (a - b)   (h >= 32; at h = 16 the rigid
   family itself has M(16) = 24 < 2h and nothing has depth 2).  So (DR') of section 63 -- depth 2 only over
   antipodal-coset folds -- is FALSE from h = 64 on: the folds {0,16} at h = 64 and {0,16}, {0,32} at h = 128 carry
   depth-2 sections, verified below by the exact valuation of e_j(T_s) for a solved section (138; 266, 282 -- all
   below 3h, and below the rigid family's 5h/2 - 6).
Also recorded: min_v ord_z(wbar_v) = 2^{v_2(j+1)} - 2 on every divisible layer, and the orders of tau (0 on the
layers v_2(j+1) = 2, which are divisible only for the antipodal coset -- section 58's v(e_j) = h -- so there the
obstruction is by order alone).  Validation of an exact finite statement; the symbolic proof is open.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec, val
from ns1003al_two_point_law import fold_records_mod2, z_order, v2

def solve(vectors, target):
    """a combination of the vectors equal to target (F_2), as an index bitmask; assumes solvable."""
    basis = {}
    for i, vec in enumerate(vectors):
        comb = 1 << i
        for p in sorted(basis, reverse=True):
            if vec >> p & 1: vec ^= basis[p][0]; comb ^= basis[p][1]
        if vec:
            p = vec.bit_length() - 1
            for q in list(basis):
                if basis[q][0] >> p & 1: basis[q] = (basis[q][0] ^ vec, basis[q][1] ^ comb)
            basis[p] = (vec, comb)
    t, comb = target, 0
    for p in sorted(basis, reverse=True):
        if t >> p & 1: t ^= basis[p][0]; comb ^= basis[p][1]
    assert t == 0
    return comb

def reduce_against(basis, t):
    for p in sorted(basis, reverse=True):
        if t >> p & 1: t ^= basis[p]
    return t

def span(vectors):
    basis = {}
    for r in vectors:
        r = reduce_against(basis, r)
        if r:
            p = r.bit_length() - 1
            for q in list(basis):
                if basis[q] >> p & 1: basis[q] ^= r
            basis[p] = r
    return basis

def run(h):
    k = h.bit_length() - 1; full = (1 << h) - 1
    hits = []; verified = []
    for e in range(2, k):
        W = (0, 2 ** e); V = [x for x in range(h) if x not in W]
        E = erec(V, h)
        recs = {v: fold_records_mod2([x for x in V if x != v], h) for v in V}
        for j in range(1, len(V)):
            divisible = all(c % 2 == 0 for c in E[j])
            assert divisible == (j % 2 == 1 and v2(j + 1) + e >= k + 1), (h, e, j)     # section 68
            if not divisible: continue
            b = v2(j + 1)
            tau = sum(1 << r for r, c in enumerate(E[j]) if (c // 2) % 2)
            wv = []
            for v in V:
                r = recs[v][j - 1]
                wv.append(((r << v) | (r >> (h - v))) & full if v else r)
            omin = min(z_order(x, h) for x in wv if x)
            assert omin == 2 ** b - 2, (h, e, j, omin)
            if b == 2: assert z_order(tau, h) == 0, (h, e, j)
            basis = span(wv)
            member = reduce_against(basis, tau) == 0
            if member: hits.append((e, j, len(basis)))
            assert member == (e >= 4 and j == h // 2 - 1), (h, e, j, member)
            if member and e < k - 1 and h <= 128:            # direct verification: solve for a section, exact valuation
                comb = solve(wv, tau)
                s = [V[i] for i in range(len(V)) if comb >> i & 1]
                ET = erec([x + h if x in s else x for x in V], h)
                vs = val(ET[j], h)
                assert all(c % 4 == 0 for c in ET[j]) and 2 * h <= vs < 3 * h, (h, e, vs)
                verified.append((e, len(s), vs))
    print(f"h = {h}: every divisible layer of every two-point fold tested; tau in im L_V exactly at (e, j, rank) = {hits}"
          f" -- the middle layer, 16 | d{'' if hits else ' (none: M(16) = 24 < 32)'}; min ord wbar = 2^b - 2 throughout; "
          f"non-antipodal depth-2 sections verified by exact valuation (e, |s|, v): {verified}", flush=True)

if __name__ == "__main__":
    for h in (16, 32, 64, 128): run(h)
    print("PASS: for two removed points, depth 2 occurs exactly on the middle layer over the folds with 16 | (a - b) "
          "(h = 16..128, every section, by linear algebra); (DR') is refuted from h = 64 on")
