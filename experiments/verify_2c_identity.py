"""
Verify the reformulation:  T_red(z) = Sum_{M: |M|=m, p(M)=z} 2^{c(M)},
where c(M) = # full mu_4-cosets fully contained in M, computed by DIRECT enumeration of m-sets M
(no seed sum). Cross-checks seed_reduced against a completely independent M-side computation, and
reports max_{z!=0} of Sum 2^{c(M)} vs Lam0.
"""
import numpy as np, itertools, math
from crystallization_probe import roots_of_unity
from collections import defaultdict

def run(n, m, p, chunk=1_500_000):
    B = n // 4
    Lam0 = math.comb(B, m // 4)
    x = roots_of_unity(n, p); x2 = (x * x) % p
    cid = np.array([k % B for k in range(n)], dtype=np.int64)
    # For each mu_4-coset b in 0..B-1, its 4 element indices:
    coset_members = [np.where(cid == b)[0] for b in range(B)]
    S2c = defaultdict(int)   # z-> sum 2^{c(M)}
    G = defaultdict(int)
    it = itertools.combinations(range(n), m)
    while True:
        blk = list(itertools.islice(it, chunk))
        if not blk:
            break
        a = np.array(blk, dtype=np.int64)          # (rows, m)
        s1 = x[a].sum(1) % p; s2 = x2[a].sum(1) % p
        key = s1 * p + s2
        # count full cosets in each M: build membership bool (rows, n)
        R = a.shape[0]
        mem = np.zeros((R, n), dtype=bool)
        rows = np.repeat(np.arange(R), m)
        mem[rows, a.ravel()] = True
        c = np.zeros(R, dtype=np.int64)
        for b in range(B):
            mm = coset_members[b]
            full = mem[:, mm].all(axis=1)
            c += full.astype(np.int64)
        w = (1 << c)  # 2^{c(M)}
        order = np.argsort(key, kind='stable')
        ks = key[order]; ws = w[order]
        uniq, idx, cnts = np.unique(ks, return_index=True, return_counts=True)
        wsum = np.add.reduceat(ws, idx)
        for u, cc, ws_ in zip(uniq.tolist(), cnts.tolist(), wsum.tolist()):
            S2c[u] += int(ws_); G[u] += cc
    def maxnz(d):
        best=0; bz=None
        for u,v in d.items():
            if u==0: continue
            if v>best: best=v; bz=(u//p,u%p)
        return best,bz
    m2,z2 = maxnz(S2c); mg,zg = maxnz(G)
    print(f"n={n} m={m} p={p} Lam0={Lam0}: "
          f"max_z!=0 Sum2^c={m2} at {z2} (margin {Lam0-m2}, {'VIOL' if m2>Lam0 else 'ok'}); "
          f"max G_m={mg} (margin {Lam0-mg}, {'VIOL' if mg>Lam0 else 'ok'})")
    return m2, mg, Lam0

if __name__ == "__main__":
    for (n,m,p) in [(16,8,1153),(16,12,1153),(16,12,1201),(16,8,97),(16,12,241)]:
        run(n,m,p)
