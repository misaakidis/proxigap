#!/usr/bin/env python3
"""
NS1003 section 68 -- the two-point depth-1 law, machine-checked.

Depth >= 1 (2 | e_j(T)) is a property of the fold alone: modulo 2, zeta^{v+h} = -zeta^v = zeta^v, so
ebar_j(T) = ebar_j(V) in A = F_2[u]/(u^h - 1) = F_2[z]/(z^h), the j-subset-sum distribution of the fold V mod 2.
For V = Z/h \\ {a, b}, d = a - b, e = v_2(d) (e = log2 h - 1 for d = h/2), b = v_2(j+1), the complement expansion
ebar_j(V) = sum_i ebar_i(H) h_{j-i}({a,b}) with the exact orders  ord ebar_i(H) = h - 2^{v_2 i}  and
ord h_m({a,b}) = 2^e (2^{v_2(m+1)} - 1) (m+1 even, e + v_2(m+1) < log2 h; a period sum z^{h-2^e}.unit or 0 beyond)
gives the exact order of ebar_j(V):
    j even                      : 0                 (a unit; never divisible)
    e + b <  log2 h             : 2^e (2^b - 1)     (the i = 0 term alone at its order)
    e + b =  log2 h             : h - 2^e           (one period sum)
    e + b >= log2 h + 1         : zero, i.e. 2 | e_j(T)  for EVERY section over V.
So:  2 | e_j(T)  <=>  v_2(j+1) + v_2(a-b) >= log2 h + 1   (h >= 8) -- one more than the shallow criterion of
section 67, and the antipodal coset (e = log2 h - 1) is the fold with the lowest threshold, b >= 2.
Checks: every (a, b, j) at h = 8, 16, 32, 64 exhaustively (fold records by a bitmask DP in F_2[Z/h]), a sample of
600 folds at h = 128; and, at h = 16, that the divisibility is section-independent (exact records, random sections).
Validation only; the proof is in the note.
"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ns1003y_ground_state import erec

def v2(x): return (x & -x).bit_length() - 1

def fold_records_mod2(V, h):
    """P[j] = ebar_j(V) as an h-bit mask over Z/h (bit r = coefficient of u^r)."""
    full = (1 << h) - 1
    P = [1] + [0] * len(V)
    for idx, v in enumerate(V):
        for j in range(idx, -1, -1):
            r = P[j]
            rot = ((r << v) | (r >> (h - v))) & full if v else r
            P[j + 1] ^= rot
    return P

def z_order(mask, h):
    """largest k with f in z^k A, via Lucas: the z^m coefficient is sum_{i superset m} f_i mod 2."""
    if mask == 0: return None
    for m in range(h):
        s = 0; i = m
        while True:                       # enumerate supersets of m within [0, h)
            if mask >> i & 1: s ^= 1
            i = (i + 1) | m
            if i >= h: break
        if s: return m
    return None

def predicted(h, a, b, j):
    k = h.bit_length() - 1
    if j % 2 == 0: return 0
    e = v2((a - b) % h); bb = v2(j + 1)
    if e + bb >= k + 1: return None
    if e + bb == k: return h - 2 ** e
    return 2 ** e * (2 ** bb - 1)

def check_exhaustive(h, folds=None):
    n_div = n_tot = 0
    pairs = folds if folds is not None else itertools.combinations(range(h), 2)
    for a, b in pairs:
        V = [x for x in range(h) if x not in (a, b)]
        P = fold_records_mod2(V, h)
        for j in range(1, len(V)):
            got = z_order(P[j], h); exp = predicted(h, a, b, j)
            assert got == exp, (h, a, b, j, got, exp)
            n_tot += 1; n_div += (exp is None)
    print(f"h = {h}: {n_tot} fold records, orders exactly as predicted; {n_div} divisible by 2", flush=True)

def check_sections(h, nsec, rng):
    bad = 0
    for a, b in itertools.combinations(range(h), 2):
        V = [x for x in range(h) if x not in (a, b)]
        for _ in range(nsec):
            s = set(rng.sample(V, rng.randrange(0, len(V) + 1)))
            T = [x + h if x in s else x for x in V]
            E = erec(T, h)
            for j in range(1, len(V)):
                div = all(c % 2 == 0 for c in E[j])
                if div != (predicted(h, a, b, j) is None): bad += 1
    assert bad == 0
    print(f"h = {h}: {nsec} random sections per fold, divisibility by 2 matches the fold law on every record", flush=True)

if __name__ == "__main__":
    rng = random.Random(5)
    for h in (8, 16, 32, 64): check_exhaustive(h)
    check_exhaustive(128, folds=[tuple(sorted(rng.sample(range(128), 2))) for _ in range(600)])
    check_sections(16, 8, rng)
    print("PASS: the two-point depth-1 law  2 | e_j(T) <=> v_2(j+1) + v_2(a-b) >= log2 h + 1, with exact orders")
