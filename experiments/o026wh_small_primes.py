#!/usr/bin/env python3
"""Round note section 224: sporadic zeros are small-prime coincidences. Exact arithmetic in Z[zeta_32]; factorisations of norms; ideal
membership at the primes above l via factors of X^16 + 1 modulo l. Runtime about 5 min.

Shape: T = (5 antipodal pairs over U in mu_16) + (4 antipodal-free singles S), t = 14, N = 32, window e_7 (the middle window, lane L's
sporadic layer of section 198). Zero <=> e_2(U) e_3(S) = e_3(U) e_1(S); by the mirror law e_3(U) = e_5(U) conj(e_2(U)), e_3(S) = e_4(S) conj(e_1(S)),
so zero <=> the anti-real divisors (x)/(conj x) of e_2(U) and e_1(S) agree AND the root of unity e_3(U)e_1(S)/(e_2(U)e_3(S)) equals 1.
Signature of x: the anti-real part of its divisor at the odd primes (2 is ramified and self-conjugate).

CLAIMS (each an assert):
 V1 [T] of lane L's 10 496 sporadic sets (26 Aff(Z/32)-orbits), 2 176 have the shape 5 pairs + 4 singles; every one has nonzero matching
        signatures, and every one is found among the zeros of the signature-matching pairs.
 V2 [T] the signatures are supported on ONE small prime: the 2 176 sporadic sets use l = 17 (2 048) and l = 7 (128). Only 2 496 of the
        4 368 bulks have a nonzero signature (46 classes); 25 984 of the 29 120 single-sets do (428 classes).
 V3 [T] among the 38 528 disjoint signature-matching pairs, the root of unity is always an even power of zeta_32 (in mu_16) and nearly uniform
        there; 5 376 pairs give 1 (zeros): the 2 176 sporadic sets (close to the uniform share 38 528/16 = 2 408) and 3 200 other zeros outside the sporadic orbits
        (structured classes of section 220).
The prize is not proved.
"""
import itertools, json, sys, time, re
from collections import defaultdict, Counter

import itertools, json, sys, time, pickle
from collections import defaultdict, Counter
from sympy import factorint
from sympy.polys.galoistools import gf_factor_sqf, gf_rem
from sympy.polys.domains import ZZ
N = 32; H = 16; T0 = time.time()
def mul(a, b):
    r = [0] * H
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    k = i + j
                    if k < H: r[k] += x * y
                    else: r[k - H] -= x * y
    return r
def zeta(e):
    e %= N; v = [0] * H
    if e < H: v[e] = 1
    else: v[e - H] = -1
    return v
def esy(T, m):
    E = [[1] + [0] * (H - 1)] + [[0] * H for _ in range(m)]
    for x in T:
        z = zeta(x)
        for k in range(m, 0, -1): E[k] = [p + q for p, q in zip(E[k], mul(z, E[k - 1]))]
    return E
def norm(a):
    M = []; col = a[:]
    for i in range(H): M.append(col[:]); col = mul(col, zeta(1))
    n = H; A = [r[:] for r in M]; prev = 1; sign = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if A[i][k] != 0), None)
            if sw is None: return 0
            A[k], A[sw] = A[sw], A[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n): A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]
FACT = {}
def factors_mod(l):
    if l not in FACT:
        f16 = [1] + [0] * 15 + [1]; lc, fl = gf_factor_sqf(f16, l, ZZ); FACT[l] = [tuple(int(c) % l for c in f) for f in fl]
    return FACT[l]
def recip(f, l):
    g = list(reversed(f)); inv = pow(g[0], l - 2, l); return tuple((c * inv) % l for c in g)
def divides(f, a, l):
    pa = [c % l for c in reversed(a)]
    while pa and pa[0] == 0: pa = pa[1:]
    if not pa: return True
    r = gf_rem(pa, list(f), l, ZZ)
    return not any(r)
def signature(a):
    n = abs(norm(a))
    if n == 0: return None
    fac = factorint(n); sig = []
    for l, e in fac.items():
        if l == 2: continue
        fs = factors_mod(l); f = len(fs[0]) - 1
        flagged = [fi for fi in fs if divides(fi, a, l)]
        mult = 'exact' if e == f * len(flagged) else 'higher'
        conj = {fi: recip(fi, l) for fi in flagged}
        anti = sorted(fi for fi in flagged if conj[fi] not in flagged)
        if anti: sig.append((l, tuple(anti), mult))
    return tuple(sorted(sig))

# lane L's 26 sporadic Aff(Z/32)-orbit representatives of the window (0, 7) at t = 14 (section 198 census)
REPS = json.loads('[[0, 1, 2, 3, 4, 5, 6, 7, 10, 17, 19, 21, 22, 23], [0, 1, 2, 3, 4, 5, 6, 9, 12, 18, 20, 21, 22, 24], [0, 1, 2, 8, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24], [0, 1, 2, 4, 6, 7, 8, 10, 11, 12, 15, 22, 23, 24], [0, 1, 2, 3, 5, 6, 7, 8, 9, 16, 18, 22, 23, 24], [0, 1, 2, 3, 4, 6, 7, 11, 12, 18, 20, 22, 23, 24], [0, 1, 3, 4, 6, 7, 8, 9, 11, 14, 15, 17, 19, 25], [0, 1, 2, 3, 4, 7, 10, 11, 12, 13, 16, 17, 19, 25], [0, 1, 2, 3, 4, 6, 8, 9, 12, 13, 14, 18, 20, 25], [0, 2, 3, 4, 5, 6, 7, 8, 10, 11, 14, 20, 21, 25], [0, 1, 3, 4, 5, 6, 7, 8, 9, 11, 16, 21, 23, 25], [0, 1, 2, 3, 4, 6, 7, 9, 12, 17, 19, 22, 23, 25], [0, 1, 2, 3, 5, 6, 7, 11, 14, 19, 21, 22, 23, 25], [0, 1, 2, 3, 6, 11, 16, 17, 18, 19, 21, 22, 23, 25], [0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 17, 22, 24, 25], [0, 1, 2, 3, 5, 6, 8, 9, 11, 16, 18, 22, 24, 25], [0, 1, 2, 3, 7, 13, 14, 15, 17, 19, 21, 23, 24, 25], [0, 1, 2, 3, 6, 8, 9, 15, 16, 18, 22, 23, 24, 25], [0, 1, 2, 3, 6, 10, 11, 12, 13, 16, 18, 19, 20, 26], [0, 1, 2, 3, 4, 5, 6, 8, 9, 12, 13, 18, 22, 26], [0, 1, 2, 3, 6, 12, 14, 16, 17, 18, 19, 20, 22, 26], [0, 1, 2, 3, 6, 11, 12, 16, 18, 19, 20, 22, 23, 26], [0, 2, 3, 4, 5, 6, 7, 10, 14, 19, 21, 22, 23, 26], [0, 1, 3, 5, 7, 12, 16, 17, 19, 20, 21, 22, 23, 26], [0, 1, 2, 7, 8, 12, 14, 16, 17, 20, 22, 23, 24, 26], [0, 1, 2, 3, 6, 9, 11, 12, 13, 18, 19, 23, 25, 26]]')
def split(T):
    st = set(T); pairs = tuple(sorted(x for x in T if x < 16 and x + 16 in st)); sing = tuple(sorted(x for x in T if (x + 16) % 32 not in st))
    return pairs, sing
if __name__ == "__main__":
    sigU = {}
    for U in itertools.combinations(range(16), 5):
        E = esy([2 * y for y in U], 3); sigU[U] = (signature(E[2]), E[2], E[3])
    sigS = {}
    for P in itertools.combinations(range(16), 4):
        for sg in itertools.product((0, 1), repeat=4):
            S = tuple(sorted(p + 16 * s for p, s in zip(P, sg))); E = esy(S, 3); sigS[S] = (signature(E[1]), E[1], E[3])
    print("signatures:", len(sigU), "bulks,", len(sigS), "single-sets", "%.0fs" % (time.time() - T0)); sys.stdout.flush()
    spor = {tuple(sorted((s * x + k) % 32 for x in T)) for T in REPS for s in range(1, 32, 2) for k in range(32)}
    assert len(spor) == 10496
    spor45 = [x for x in (split(T) for T in spor) if len(x[0]) == 5 and len(x[1]) == 4]; assert len(spor45) == 2176
    gU = defaultdict(list); gS = defaultdict(list)
    for U, v in sigU.items():
        if v[0]: gU[v[0]].append(U)
    for S, v in sigS.items():
        if v[0]: gS[v[0]].append(S)
    assert sum(len(v) for v in gU.values()) == 2496 and len(gU) == 46
    assert sum(len(v) for v in gS.values()) == 25984 and len(gS) == 428
    Z = [zeta(k) for k in range(32)]; dist = Counter(); zeros = set(); nmatch = 0
    for sg, Us in gU.items():
        for U in Us:
            e2U, e3U = sigU[U][1], sigU[U][2]
            for S in gS.get(sg, []):
                if any((x % 16) in U for x in S): continue
                nmatch += 1; lhs = mul(e3U, sigS[S][1]); rhs = mul(e2U, sigS[S][2])
                k = next((k for k in range(32) if mul(Z[k], rhs) == lhs), None); dist[k] += 1
                if k == 0: zeros.add((U, S))
    assert nmatch == 38528 and len(zeros) == 5376 and all(k is not None and k % 2 == 0 for k in dist)
    assert all(x in zeros and sigU[x[0]][0] == sigS[x[1]][0] for x in spor45)
    lp = Counter(tuple(l for l, _, _ in sigU[P][0]) for P, S in spor45); assert lp == Counter({(17,): 2048, (7,): 128}), lp
    print("V1 the 2176 sporadic sets of shape 5+4 all have matching nonzero signatures and are found among the zeros", "%.0fs" % (time.time() - T0))
    print("V2 primes of the sporadic signatures:", dict(lp))
    print("V3 root-of-unity ratio over 38528 matching pairs (exponent: count):", dict(sorted(dist.items())), "; zeros 5376 = 2176 sporadic + 3200 outside the sporadic orbits")
    print("ALL CHECKS PASSED. The prize is not proved.")
