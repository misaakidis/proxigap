"""
Prime scan for n=32, m=8: for many primes p=1 mod 32, record
  maxG   = max_{z!=0} G_m(z)              (the Lambda_max=Lambda_0 object)
  maxTr  = max_{z!=0} T_red(z) = Sum_M 2^{c(M)}   (corrected reduced seed inequality (i))
  maxTf  = max_{z!=0} T_full(z)           (literal note inequality (i))
vs Lam0 = C(8,2)=28.  Reports how often each exceeds Lam0 and the argmax syndrome, to see whether
T_red>Lam0 is a sparse outlier-prime phenomenon (commensurate soft mode) or persistent.
"""
import numpy as np, itertools, math, sys
from crystallization_probe import roots_of_unity
from collections import defaultdict
from sympy import isprime

def scan_one(n, m, p, chunk=1_500_000):
    B = n // 4
    Lam0 = math.comb(B, m // 4)
    x = roots_of_unity(n, p); x2 = (x * x) % p
    cid = np.array([k % B for k in range(n)], dtype=np.int64)
    combB = [math.comb(B, j) for j in range(B + 1)]
    combf = np.array([[math.comb(f, j) if f >= j else 0 for j in range(B + 1)]
                      for f in range(B + 1)], dtype=np.int64)
    Tfull = defaultdict(int); Tred = defaultdict(int); G = defaultdict(int)
    for s in range(1, m + 1):
        if (m - s) % 4:
            continue
        j = (m - s) // 4; wfull = combB[j]
        it = itertools.combinations(range(n), s)
        while True:
            blk = list(itertools.islice(it, chunk))
            if not blk: break
            a = np.array(blk, dtype=np.int64)
            key = (x[a].sum(1) % p) * p + (x2[a].sum(1) % p)
            cc = np.sort(cid[a], axis=1)
            free = B - (1 + (np.diff(cc, axis=1) != 0).sum(axis=1))
            wred = combf[free, j]
            o = np.argsort(key, kind='stable'); ks = key[o]; wr = wred[o]
            uq, idx, cnt = np.unique(ks, return_index=True, return_counts=True)
            wsum = np.add.reduceat(wr, idx)
            for u, c_, ws_ in zip(uq.tolist(), cnt.tolist(), wsum.tolist()):
                Tfull[u] += c_ * wfull; Tred[u] += int(ws_)
                if s == m: G[u] += c_
    def mx(d):
        b=0; bz=None
        for u,v in d.items():
            if u and v>b: b=v; bz=(u//p,u%p)
        return b,bz
    g,zg = mx(G); tr,ztr = mx(Tred); tf,ztf = mx(Tfull)
    return Lam0,g,zg,tr,ztr,tf,ztf

if __name__ == "__main__":
    n, m = 32, 8
    # primes 1 mod 32 across a wide range
    ps = []
    k = 1
    while len(ps) < 24:
        cand = 32*k+1
        if isprime(cand) and cand > 1000:
            ps.append(cand)
        k += 1
    print(f"n={n} m={m} Lam0=C(8,2)=28. scanning {len(ps)} primes.")
    print(f"{'p':>7} {'p/n^2':>6} {'maxG':>5} {'maxTred':>8} {'maxTfull':>9}  argTred   flags")
    nviol_tr = nviol_g = 0
    for p in ps:
        Lam0,g,zg,tr,ztr,tf,ztf = scan_one(n,m,p)
        fl = []
        if g>Lam0: fl.append("G>L0"); nviol_g+=1
        if tr>Lam0: fl.append("Tred>L0"); nviol_tr+=1
        if tf>Lam0: fl.append("Tfull>L0")
        print(f"{p:>7} {p/n/n:6.2f} {g:>5} {tr:>8} {tf:>9}  {str(ztr):>9}  {' '.join(fl)}")
    print(f"\nprimes with G>Lam0: {nviol_g}/{len(ps)};  T_red>Lam0: {nviol_tr}/{len(ps)}")
