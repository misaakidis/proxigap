"""
Enumerate the (1,1) translate-cluster and test the decomposition law
     G_m(1,1)  =  {subsets containing the element 1}  +  {subsets not containing 1}
     {containing 1}  <->  {(m-1)-subsets of mu_n\{1} with p1=p2=0}  (= condensate one size down)
and measure how the activity scales in n (n=16,32,64): coset-bounded (like Lambda_0) or growing?

If G_m(1,1) tracks the size-(m-1) z=0 condensate and stays poly, the cluster activities inherit
the dim-H / coset-counting bound -> the Kotecky-Preiss sum over translate-clusters is a sum of
coset counts, and the route has a real chance of closing.
"""
import numpy as np, itertools, math
from crystallization_probe import roots_of_unity

def count_fibre(n, m, p, target, chunk=1_000_000):
    """Return (total in fibre target, #those containing element index 0 (the identity 1))."""
    x = roots_of_unity(n, p); x2 = (x*x) % p
    t1, t2 = target
    tot = 0; with1 = 0
    it = itertools.combinations(range(n), m)
    while True:
        blk = list(itertools.islice(it, chunk))
        if not blk: break
        a = np.array(blk, dtype=np.int64)
        s1 = x[a].sum(1) % p; s2 = x2[a].sum(1) % p
        hit = (s1 == t1) & (s2 == t2)
        if hit.any():
            tot += int(hit.sum())
            # contains element index 0 iff first column is 0 (combinations are sorted ascending)
            with1 += int((a[hit, 0] == 0).sum())
    return tot, with1

def cond_z0_excl1(n, mm, p, chunk=1_000_000):
    """#(mm)-subsets of mu_n \ {index 0} with p1=p2=0."""
    x = roots_of_unity(n, p); x2 = (x*x) % p
    idx = list(range(1, n))               # exclude element 1 = index 0
    tot = 0
    it = itertools.combinations(idx, mm)
    while True:
        blk = list(itertools.islice(it, chunk))
        if not blk: break
        a = np.array(blk, dtype=np.int64)
        s1 = x[a].sum(1) % p; s2 = x2[a].sum(1) % p
        tot += int(((s1 == 0) & (s2 == 0)).sum())
    return tot

def run(n, m, p):
    tot, with1 = count_fibre(n, m, p, (1, 1))
    cond = cond_z0_excl1(n, m-1, p)
    # size-(m-1) z=0 condensate reference (4 | m-1 => C(n/4,(m-1)/4))
    Lam0_prev = math.comb(n//4, (m-1)//4) if ((m-1) % 4 == 0) else None
    print(f"  n={n:3d} m={m} p={p:5d}:  G_m(1,1)={tot:4d}   of which contain '1': {with1:4d}"
          f"   | (m-1) z=0 count excl 1: {cond:4d}   {'MATCH' if with1==cond else 'DIFFER'}"
          f"   | C(n/4,(m-1)/4)={Lam0_prev}")
    return dict(n=n,m=m,p=p,tot=tot,with1=with1,cond=cond,Lam0_prev=Lam0_prev)

if __name__ == "__main__":
    print("=== Decomposition law: does (1,1) = {1} u (size m-1 condensate)? ===")
    for (n,m,p) in [(16,5,97),(16,5,193),(32,5,1153),(32,5,2113),(32,6,1153),(32,6,2113)]:
        run(n,m,p)
    print("\n=== Scaling in n at fixed m (challenge-regime prime, A<~1) ===")
    # m=5: n=16 (C=4368), 32 (201376), 64 (7624512) -- pick p with A<~1
    for (n,m,p) in [(16,5,313),(32,5,2113),(64,5,8017)]:
        try: run(n,m,p)
        except Exception as e: print(f"  [n={n} m={m} p={p}: {e}]")
