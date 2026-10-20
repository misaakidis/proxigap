"""Classify the N = 64 slice zeros (n64slice output) of e_15 on 30-subsets of mu_64.
F lines: cores S_e free over every S_o (s free odd points).  P/W lines: explicit pairs.
Orbits under G_0 = {k -> u k + b : u odd, b even} (the parity-preserving half of the affine group; G-orbits meet the slice in one
G_0-orbit).  Tie lemma (round note §197): free point, free antipodal pair, mirror pair of fixed product; then small-support subtori
v = 1_A (|A| <= 3) and v = 1_A - 1_C (|A| + |C| <= 3).  Parity-descent nonzero terms per component.  Two primes."""
import sys, itertools, time
from collections import Counter, defaultdict
import numpy as np
S = int(sys.argv[1]); fn = sys.argv[2]
P = (2013265921, 998244353); N = 64; J = 15
def root(q, n):
    x = 2
    while True:
        g = pow(x, (q - 1) // n, q)
        if pow(g, n // 2, q) == q - 1: return g
        x += 1
PW = {q: [pow(root(q, N), k, q) for k in range(N)] for q in P}
def esym(idx, q, kmax=J):
    e = [1] + [0] * kmax
    for i, k in enumerate(idx):
        x = PW[q][k]
        for m in range(min(i + 1, kmax), 0, -1): e[m] = (e[m] + x * e[m - 1]) % q
    return e
def deflate(e, x, q):        # e(T \ x) from e(T), degree <= J
    f = [1] + [0] * J
    for m in range(1, J + 1): f[m] = (e[m] - x * f[m - 1]) % q
    return f
def tmask(me, mo): return sum(1 << (2 * a) for a in range(32) if me >> a & 1) | sum(1 << (2 * b + 1) for b in range(32) if mo >> b & 1)
G0 = [(u, b) for u in range(1, N, 2) for b in range(0, N, 2)]
PERM = np.array([[(u * k + b) % N for k in range(N)] for u, b in G0], dtype=np.int64)
def canon(T):
    idx = np.array(sorted(T), dtype=np.int64); imgs = PERM[:, idx]                    # (|G0|, |T|)
    masks = (np.uint64(1) << imgs.astype(np.uint64)).sum(axis=1, dtype=np.uint64)   # distinct bits -> sum = or
    return int(masks.min()), int((masks == masks.min()).sum()), int((masks == sum(np.uint64(1) << np.uint64(k) for k in T)).sum())
def zero_both(sets_e):
    return all(all(e[J - t] == 0 for t in range(0, 1)) for e in sets_e)
def ties(T):
    T = sorted(T); out = Counter(); E = {q: esym(T, q) for q in P}
    for x in T:
        if all(deflate(E[q], PW[q][x], q)[J] == 0 and deflate(E[q], PW[q][x], q)[J - 1] == 0 for q in P): out['free point'] += 1
    for x, y in itertools.combinations(T, 2):
        ok_anti = (y - x) % N == 32; ok_m = True; ok_a = ok_anti
        for q in P:
            C = deflate(deflate(E[q], PW[q][x], q), PW[q][y], q); c = PW[q][(x + y) % N]
            if not (C[J - 1] == 0 and (C[J] + c * C[J - 2]) % q == 0): ok_m = False
            if ok_anti and not (C[J] == 0 and C[J - 2] == 0): ok_a = False
        if ok_a: out['free antipodal pair'] += 1
        if ok_m and not ok_anti: out['mirror pair'] += 1
    return out
def small_subtori(T):
    T = sorted(T); E = {q: esym(T, q) for q in P}; found = 0
    for sa in range(1, 4):                       # v = 1_A, |A| <= 3 (the complement covers |B| <= 3)
        for A in itertools.combinations(T, sa):
            ok = True
            for q in P:
                C = E[q]
                for x in A: C = deflate(C, PW[q][x], q)
                eA = esym(A, q, sa)
                if any(eA[j] * C[J - j] % q for j in range(sa + 1)): ok = False; break
            if ok: found += 1
    for sa in range(1, 4):
        for sc in range(1, 4 - sa):
            for A in itertools.combinations(T, sa):
                rest = [x for x in T if x not in A]
                for Cc in itertools.combinations(rest, sc):
                    ok = True
                    for q in P:
                        B = E[q]
                        for x in A + Cc: B = deflate(B, PW[q][x], q)
                        eA = esym(A, q, sa); eC = esym(Cc, q, sc); coef = defaultdict(int)
                        for j in range(sa + 1):
                            for l in range(sc + 1):
                                if j + l <= J: coef[j - l] = (coef[j - l] + eA[j] * eC[l] % q * B[J - j - l]) % q
                        if any(coef.values()): ok = False; break
                    if ok: found += 1
    return found
def descent(T):
    Te = [k // 2 for k in T if k % 2 == 0]; To = [(k - 1) // 2 for k in T if k % 2]; nz = [0, 0]
    for i in range(0, S + 1):
        if all(esym32(To, q)[i] * esym32(Te, q)[J - i] % q for q in P): nz[i % 2] += 1
    return tuple(nz)
PW32 = {q: [PW[q][2 * k] for k in range(32)] for q in P}
def esym32(idx, q):
    e = [1] + [0] * J
    for i, k in enumerate(idx):
        x = PW32[q][k]
        for m in range(min(i + 1, J), 0, -1): e[m] = (e[m] + x * e[m - 1]) % q
    return e


t0 = time.time(); fnc = sys.argv[3]
reps = []
for line in open(fnc):
    m, st, cnt, typ = line.split(); reps.append((int(m), int(st), int(cnt), typ))
tie_stat = Counter(); tie_sets = Counter(); iso = []; dsc_all = Counter(); src = Counter()
for m, st, cnt, typ in reps:
    T = [k for k in range(N) if m >> k & 1]
    t = ties(T); key = ','.join(sorted(t)) or 'none'
    tie_stat[key] += 1; tie_sets[key] += cnt; src[(typ, key)] += 1
    d = descent(T); dsc_all[d] += 1
    if not t:
        if small_subtori(T) == 0: iso.append((T, st, cnt, d))
print("s=%d: explicit zero orbits %d (sets %d)" % (S, len(reps), sum(r[2] for r in reps)))
print("   tie types: orbits %s; sets %s" % (dict(tie_stat), dict(tie_sets)))
print("   by source (P = keyed pair, W = antipodal odd 4-set): %s" % dict(src))
print("   isolated (no tie of support <= 2, no subtorus v = 1_A |A| <= 3, v = 1_A - 1_C |A|+|C| <= 3): %d orbits, %d sets" % (len(iso), sum(x[2] for x in iso)))
print("   descent nonzero terms (A: i = 0,2,4; B: i = 1,3) of isolated: %s; of all explicit orbits: %s" % (dict(Counter(x[3] for x in iso)), dict(dsc_all)))
for x in iso[:4]: print("   isolated example", x[0], "stab", x[1])
print("   (%.0f s)" % (time.time() - t0))
