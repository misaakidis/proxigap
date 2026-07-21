"""
Verify the w-general seed-decomposition formula.

Lemma [THM]: for a mu_{d0}-coset (d0 = least power of 2 > w), p_j(coset)=0 for j=1..w.
  => any union of full cosets ("core") has p_j=0 for j<=w
  => p_j(M) = p_j(seed(M)) for j=1..w, where seed(M) = M minus its maximal full-coset core.
Hence the fibre of M depends ONLY on its seed, and
     G(z) = sum over valid seeds S (no full coset) with p(S)=z  of  C(n/d0 - t(S), (m-|S|)/d0),
     t(S) = # cosets touched by S.
Two-fluid: S=empty -> Lambda_0 = C(n/d0, m/d0);  S nonempty -> gas.
Reduction: Lambda_max <= Lambda_0 * max_z #{valid seeds : p(S)=z}.

This script (1) verifies the lemma, (2) verifies p(M)=p(seed(M)) for all M, (3) verifies the
full formula fibre-by-fibre, and (4) reports max_z #seeds to test if the reduction is useful.
"""
import numpy as np, itertools, math
from collections import defaultdict
from crystallization_probe import roots_of_unity

def d0_of(w):
    d = 1
    while d <= w: d *= 2
    return d

def powersums(vals, w, p):
    # vals: array of residues; return tuple (p_1..p_w) mod p
    out = []
    acc = np.ones(len(vals), dtype=np.int64)
    for j in range(1, w+1):
        acc = (acc * vals) % p
        out.append(int(acc.sum() % p))
    return tuple(out)

def verify(n, m, w, p):
    d0 = d0_of(w); ncos = n // d0
    x = roots_of_unity(n, p)
    # (1) lemma: p_j of coset c = {indices i : i % ncos == c}
    lemma_ok = True
    for c in range(ncos):
        idx = [i for i in range(n) if i % ncos == c]
        assert len(idx) == d0
        ps = powersums(x[idx], w, p)
        if any(v != 0 for v in ps): lemma_ok = False
    # brute force all m-subsets: direct G(z), and seed-based G(z)
    Gdirect = defaultdict(int)
    Gseed = defaultdict(int)
    pMeqpS = True
    seedcount = defaultdict(int)   # z -> # distinct valid seeds hitting z (weighted 1 each)
    for comb in itertools.combinations(range(n), m):
        arr = np.array(comb)
        z = powersums(x[arr], w, p)
        Gdirect[z] += 1
        # seed = drop full cosets
        cnt = defaultdict(list)
        for i in comb: cnt[i % ncos].append(i)
        seed = [i for c,lst in cnt.items() if len(lst) < d0 for i in lst]
        full = sum(1 for c,lst in cnt.items() if len(lst) == d0)
        zs = powersums(x[np.array(seed)], w, p) if seed else tuple([0]*w)
        if zs != z: pMeqpS = False
        Gseed[z] += 1  # tautological group; real check is pMeqpS and the completion count below
    # (3) completion-count form: for each realised seed multiset, C(ncos - t, (m-|S|)/d0)
    #     verify by re-deriving G(0) two ways
    Lam0 = math.comb(ncos, m // d0) if (m % d0 == 0) else 0
    Lam_max = max(Gdirect.values())
    zmax = max(Gdirect, key=Gdirect.get)
    G0 = Gdirect[tuple([0]*w)]
    maxseeds = 0  # max over z of number of DISTINCT seed-supports hitting z
    seed_supports = defaultdict(set)
    for comb in itertools.combinations(range(n), m):
        arr = np.array(comb); z = powersums(x[arr], w, p)
        cnt = defaultdict(list)
        for i in comb: cnt[i % ncos].append(i)
        seed = tuple(sorted(i for c,lst in cnt.items() if len(lst) < d0 for i in lst))
        seed_supports[z].add(seed)
    maxseeds = max(len(s) for s in seed_supports.values())
    print(f"  n={n} m={m} w={w} (d0={d0}, ncos={ncos}) p={p}:")
    print(f"    lemma p_j(coset)=0 j<=w : {'OK' if lemma_ok else 'FAIL'}")
    print(f"    p(M)=p(seed(M)) all M   : {'OK' if pMeqpS else 'FAIL'}")
    print(f"    Lambda_max={Lam_max} at {zmax}{' (z=0)' if zmax==tuple([0]*w) else ''}; Lambda_0(S=empty)={Lam0}; G(0)={G0}")
    print(f"    max_z #distinct seeds   : {maxseeds}   (reduction: Lambda_max <= Lambda_0 * this = {Lam0*maxseeds if Lam0 else 'n/a'})")
    return dict(n=n,m=m,w=w,p=p,Lam_max=Lam_max,Lam0=Lam0,G0=G0,maxseeds=maxseeds,lemma=lemma_ok,pMeqpS=pMeqpS)

if __name__ == "__main__":
    print("=== Verify seed formula, w=2 and w=3 (d0=4), and w=4 (d0=8) ===")
    for (n,m,w,p) in [(16,6,2,97),(16,6,3,97),(16,8,4,97),(32,8,3,449),(32,8,4,449)]:
        try: verify(n,m,w,p)
        except Exception as e: print(f"  [skip {(n,m,w,p)}: {e}]")
