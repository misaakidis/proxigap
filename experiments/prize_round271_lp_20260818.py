#!/usr/bin/env python3
"""R271: run the queued LP computation. Signed-Johnson design problem:
+-free w-subsets of N classes, pairwise sharing <= w-3 elements (pi = 2 shape).
Compute: packing bound vs Hoffman/ratio (LP-grade, exact spectrum) vs search lower bound."""
import itertools, random, time
import numpy as np

def run_scale(N, w, share_max, anneal_iters=60000, do_eig=True):
    t0=time.time()
    subs=[]
    for cls in itertools.combinations(range(N), w):
        for sgn in itertools.product((0,1), repeat=w):
            subs.append(frozenset((c,s) for c,s in zip(cls,sgn)))
    n=len(subs)
    t = w - (w - share_max - 1) + ... if False else None
    # packing bound: shadows of size share_max+1
    from math import comb
    tt = share_max + 1
    pack = comb(N, tt)*2**tt // comb(w, tt)
    print(f"[N={N} w={w} share<={share_max}] universe {n} | packing bound {pack}")
    # conflict adjacency (share >= share_max+1)
    if do_eig:
        A = np.zeros((n,n), dtype=np.float32)
        sets = [set(s) for s in subs]
        arr = [np.array(sorted(s)) for s in subs]
        # faster: encode each subset as bitmask over 2N slots
        masks = np.array([sum(1 << (2*c+s) for c,s in ss) for ss in subs], dtype=np.int64)
        # popcount of AND via numpy
        for i in range(n):
            inter = masks & masks[i]
            # popcount
            cnt = np.zeros(n, dtype=np.int8)
            x = inter.copy()
            while x.any():
                cnt += (x & 1).astype(np.int8)
                x >>= 1
            row = (cnt > share_max)
            row[i] = False
            A[i] = row
        d = A[0].sum()
        reg = np.allclose(A.sum(1), d)
        ev = np.linalg.eigvalsh(A)
        lmin = ev[0]; lmax = ev[-1]
        hoff = n * (-lmin) / (d - lmin)
        print(f"    conflict graph: degree {int(d)} (regular: {reg}) | lambda_min {lmin:.2f} | "
              f"HOFFMAN/LP bound: {hoff:.1f}  [{time.time()-t0:.0f}s]")
    else:
        hoff=None
    # annealing lower bound (independent set in conflict graph = compatible family)
    rng=random.Random(1)
    sets=[set(s) for s in subs]
    def compat(i,j): return len(sets[i]&sets[j])<=share_max
    best=0
    for restart in range(12):
        order=list(range(n)); rng.shuffle(order)
        fam=[]
        for i in order:
            if all(compat(i,j) for j in fam): fam.append(i)
        # local moves
        for it in range(anneal_iters//12):
            i=rng.randrange(n)
            conf=[j for j in fam if not compat(i,j)]
            if not conf and i not in fam: fam.append(i)
            elif len(conf)==1 and rng.random()<0.4:
                fam.remove(conf[0])
                fam.append(i)
                for k2 in rng.sample(range(n), 200):
                    if k2 not in fam and all(compat(k2,j) for j in fam): fam.append(k2)
        best=max(best,len(fam))
    print(f"    search lower bound: {best}")
    return pack, hoff, best

print("=== scale 1: N=8, w=5, share<=2 (the R270 model) ===")
run_scale(8, 5, 2)
print("\n=== scale 2: N=10, w=5, share<=2 ===")
run_scale(10, 5, 2)
print("\n=== scale 3: N=10, w=6, share<=3 ===")
run_scale(10, 6, 3, do_eig=True)
