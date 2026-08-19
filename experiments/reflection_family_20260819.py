"""ANALYTIC PREDICTION under test:
   T closed under a reflection t -> c/t (c a square in mu_n) AND containing both fixed points
   +/- gamma (gamma^2 = c) has  e_m(T) = -c^{m/2} != c^{m/2},  hence  e_{m/2}(T) = 0.
   Count predicted:  (n/2) * C((n-2)/2, (m-2)/2)  minus overlaps  ~  (n/2) x crystal.
   => gap over the crystal ~ log2(n/2) BITS, GROWING.  At n=256 that is ~7 bits and T4 FAILS.
   Unless the distinct-gamma collapse cancels it.  Both measured here."""
import itertools, sys
import numpy as np
from math import comb, log2
exec(open('experiments/t4_extremal_search_20260819.py').read().split('random.seed')[0])

print("=== (1) is the middle-e family explained by REFLECTION symmetry? ===")
print(f"{'n':>4} {'m':>4} {'j=m/2':>6} | {'|e_j=0|':>9} {'refl-sym w/ poles':>18} {'frac':>7} "
      f"{'predicted (n/2)C':>17} {'crystal C(n/2,m/2)':>19} {'gap bits':>9}")
print("-"*104)
for n in [12, 16, 20, 24, 28]:
    m = n // 2
    if m % 2: continue
    j = m // 2
    p = find_p(n, 10**6); L = np.array(domain(n, p), dtype=np.int64)
    Lset = {int(x): i for i, x in enumerate(L)}
    fam = []
    it = itertools.combinations(range(n), m)
    while True:
        batch = list(itertools.islice(it, 300000))
        if not batch: break
        IDX = np.array(batch, dtype=np.int64); V = L[IDX]
        e = np.zeros((len(batch), m+1), dtype=np.int64); e[:, 0] = 1
        for t in range(m):
            x = V[:, t][:, None]; e[:, 1:] = (e[:, 1:] + x*e[:, :-1]) % p
        hit = np.nonzero(e[:, j] == 0)[0]
        for h in hit: fam.append(tuple(batch[h]))
        del IDX, V, e
    # reflection test: exists c with T closed under t -> c/t and both fixed points in T
    refl = 0
    for S in fam:
        vals = [int(L[i]) for i in S]; vs = set(vals)
        found = False
        for gidx in range(n):                       # gamma = L[gidx], c = gamma^2
            g = int(L[gidx]); c = (g*g) % p
            if g not in vs or (p - g) % p not in vs: continue
            if all((c * pow(v, p-2, p)) % p in vs for v in vals): found = True; break
        refl += found
    pred = (n//2) * comb((n-2)//2, (m-2)//2)
    cry = comb(n//2, m//2)
    print(f"{n:>4} {m:>4} {j:>6} | {len(fam):>9} {refl:>18} {refl/len(fam) if fam else 0:>6.1%} "
          f"{pred:>17} {cry:>19} {log2(len(fam)/cry) if fam and cry else 0:>9.2f}")
    sys.stdout.flush()

print()
print("=== (2) does the distinct-gamma collapse cancel the gain? ===")
print(f"{'n':>4} {'s0':>4} {'m':>4} {'j':>3} | {'family':>9} {'bad gamma':>10} {'distinct%':>10} "
      f"{'antipodal bad g':>16} {'GAP (bits)':>11} {'log2(n/2)':>10}")
print("-"*98)
for n in [12, 16, 20]:
    s0 = n//2; k = s0-2; m = n-s0; j = m//2
    p = find_p(n, 10**6)
    Ls, IDX, C, CX, e1 = setup(n, s0, p)
    w = lambda d: pow_mod_arr(Ls, d, p)
    g_mid = bad_gamma_count(w(s0+j-1), w(k), IDX, C, CX, e1, p)
    g_ant = bad_gamma_count(w(s0), w(s0-2), IDX, C, CX, e1, p)
    L = np.array(domain(n, p), dtype=np.int64); fam = 0
    for batch in iter(lambda it=itertools.combinations(range(n), m): list(itertools.islice(it,300000)), []):
        V = L[np.array(batch, dtype=np.int64)]
        e = np.zeros((len(batch), m+1), dtype=np.int64); e[:,0]=1
        for t in range(m):
            x = V[:,t][:,None]; e[:,1:] = (e[:,1:] + x*e[:,:-1]) % p
        fam += int((e[:, j] == 0).sum())
    print(f"{n:>4} {s0:>4} {m:>4} {j:>3} | {fam:>9} {g_mid:>10} {100*g_mid/fam if fam else 0:>9.1f}% "
          f"{g_ant:>16} {log2(g_mid/g_ant) if g_ant and g_mid else 0:>11.2f} {log2(n/2):>10.2f}")
    sys.stdout.flush()
