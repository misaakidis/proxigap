"""STATE plan step 4 / §61: perturbation test of the inverse theorem. Pair-free witnesses (supports E with E ∩ -E empty,
i.e. spread at the first fold) on carrier lines (syndromes on one residue class mod M) versus perturbations of growing
density and random lines. Exact over F_p.  usage: python3 inverse_test.py N D a p M trials
"""
import sys, itertools, random
import numpy as np

N, D, a, p, M, trials = map(int, sys.argv[1:7])
e = D - a
g = next(g for g in range(2, p) if pow(pow(g, (p - 1) // N, p), N // 2, p) != 1)
w = pow(g, (p - 1) // N, p)
dom = [pow(w, i, p) for i in range(N)]
half = N // 2
subs = [E for E in itertools.combinations(range(N), e)]
pf = np.array([not any((i + half) % N in E for i in E) for E in subs])
L = np.zeros((len(subs), e + 1), dtype=np.int64)
for k, E in enumerate(subs):
    c = [1]
    for i in E:
        nc = [0] * (len(c) + 1)
        for t, co in enumerate(c):
            nc[t + 1] = (nc[t + 1] + co) % p; nc[t] = (nc[t] - dom[i] * co) % p
        c = nc
    L[k] = c


def mom(s):
    out = np.zeros((len(subs), a), dtype=np.int64)
    for r in range(a):
        acc = np.zeros(len(subs), dtype=np.int64)
        for i in range(e + 1):
            acc = (acc + L[:, i] * s[r + i]) % p
        out[:, r] = acc
    return out


def counts(su, sv):
    A, B = mom(su), mom(sv)
    ok = np.ones(len(subs), dtype=bool)
    for r1 in range(a):
        for r2 in range(r1 + 1, a):
            ok &= (A[:, r1] * B[:, r2] - A[:, r2] * B[:, r1]) % p == 0
    ca = np.all(A == 0, axis=1) & np.all(B == 0, axis=1)
    if ca.any(): return None
    zs, zpf = set(), set()
    for k in np.where(ok)[0]:
        rr = next((r for r in range(a) if B[k, r]), None)
        z = 'inf' if rr is None else int(-A[k, rr] * pow(int(B[k, rr]), p - 2, p) % p)
        zs.add(z)
        if pf[k]: zpf.add(z)
    return len(zs), len(zpf)


rng = random.Random(61)
print(f"N={N} D={D} a={a} e={e} p={p} M={M}: supports {len(subs)}, pair-free {int(pf.sum())}", flush=True)
for label, dens in (('carrier', 0), ('carrier+1', 1), ('carrier+2', 2), ('carrier+4', 4), ('random', D)):
    res = []
    for _ in range(trials):
        c0 = rng.randrange(M)
        su = [rng.randrange(1, p) if (j % M) == c0 else 0 for j in range(1, D + 1)]
        sv = [rng.randrange(1, p) if (j % M) == c0 else 0 for j in range(1, D + 1)]
        if label == 'random':
            su = [rng.randrange(p) for _ in range(D)]; sv = [rng.randrange(p) for _ in range(D)]
        else:
            off = [j for j in range(D) if ((j + 1) % M) != c0]
            for j in rng.sample(off, min(dens, len(off))):
                su[j] = rng.randrange(1, p)
            for j in rng.sample(off, min(dens, len(off))):
                sv[j] = rng.randrange(1, p)
        r = counts(su, sv)
        if r: res.append(r)
    tot = [x for x, _ in res]; pfc = [y for _, y in res]
    print(f"  {label:10s}: lines={len(res)} bad mean={np.mean(tot):.2f} max={max(tot)}; pair-free-witness challenges mean={np.mean(pfc):.2f} max={max(pfc)}", flush=True)
