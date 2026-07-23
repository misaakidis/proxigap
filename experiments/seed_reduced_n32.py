"""Optimized reduced-vs-literal for n=32, m=8 (and n=16 recheck), fully vectorized."""
import numpy as np, itertools, math
from crystallization_probe import roots_of_unity

def analyze(n, m, p, chunk=1_500_000):
    assert m % 4 == 0
    B = n // 4
    Lam0 = math.comb(B, m // 4)
    x = roots_of_unity(n, p); x2 = (x * x) % p
    cid = np.array([k % B for k in range(n)], dtype=np.int64)
    combB = [math.comb(B, j) for j in range(B + 1)]
    # per (freecos f, j) reduced weight = C(f, j)
    combf = np.array([[math.comb(f, j) if f >= j else 0 for j in range(B + 1)]
                      for f in range(B + 1)], dtype=np.int64)

    # accumulators keyed by z = s1*p+s2
    from collections import defaultdict
    Tfull = defaultdict(int); Tred = defaultdict(int); Gm = defaultdict(int)

    for s in range(1, m + 1):
        if (m - s) % 4 != 0:
            continue
        j = (m - s) // 4
        wfull = combB[j]
        it = itertools.combinations(range(n), s)
        while True:
            blk = list(itertools.islice(it, chunk))
            if not blk:
                break
            a = np.array(blk, dtype=np.int64)
            s1 = x[a].sum(1) % p; s2 = x2[a].sum(1) % p
            key = s1 * p + s2
            cc = np.sort(cid[a], axis=1)
            distinct = 1 + (np.diff(cc, axis=1) != 0).sum(axis=1)
            freecos = B - distinct
            wred = combf[freecos, j]
            # group by key
            order = np.argsort(key, kind='stable')
            ks = key[order]; wr = wred[order]
            uniq, idx, cnts = np.unique(ks, return_index=True, return_counts=True)
            # sum of wred per group via reduceat
            wr_cum = np.add.reduceat(wr, idx)
            for u, c, wsum in zip(uniq.tolist(), cnts.tolist(), wr_cum.tolist()):
                Tfull[u] += c * wfull
                Tred[u] += int(wsum)
                if s == m:
                    Gm[u] += c
    def maxnz(d):
        best = 0; bz = None
        for u, v in d.items():
            if u == 0:
                continue
            if v > best:
                best = v; bz = (u // p, u % p)
        return best, bz
    mf, zf = maxnz(Tfull); mr, zr = maxnz(Tred); mg, zg = maxnz(Gm)
    print(f"n={n} m={m} p={p}  Lam0=C({B},{m//4})={Lam0}")
    print(f"   G_m    max = {mg:6d} at {zg}  margin={Lam0-mg:+d} {'VIOL' if mg>Lam0 else 'ok'}")
    print(f"   T_red  max = {mr:6d} at {zr}  margin={Lam0-mr:+d} {'VIOL' if mr>Lam0 else 'ok'}")
    print(f"   T_full max = {mf:6d} at {zf}  margin={Lam0-mf:+d} {'VIOL' if mf>Lam0 else 'ok'}")
    return dict(n=n,m=m,p=p,Lam0=Lam0,Gm=mg,Tred=mr,Tfull=mf,zr=zr,zf=zf)

if __name__ == "__main__":
    import sys
    cells = [(32,8,4129),(32,8,4289),(32,8,4481)]
    for (n,m,p) in cells:
        analyze(n,m,p); print()
