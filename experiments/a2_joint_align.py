import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import a2_second_moment as M
import random
from math import comb, log2
from collections import Counter

def joint_sweep(n,k,m,p,seed=7,S=250):
    """The heavy-tail mechanism: plant f1 near codeword c0 AND f2 near codeword v on a
    COMMON j-subset (rest randomized). Sweep the common-alignment j. Measure Nbar law,
    over-dispersion E[N^2]/mu, and max. Leader line = j small (both far). Blowup = j>=m."""
    M.build_inv(p); dom=M.mu_n(n,p)
    subsets,cache=M.build_lagrange_cache(dom,k,p)
    w=m-k; d0=1
    while d0<=w: d0*=2
    lam0=comb(n//d0,(n//d0)//2)
    thr=(1/(2*(w/n)))*(1+log2(min(2*m,n)))
    print("="*100)
    print(f"JOINT-ALIGN n={n} k={k} m={m} p={p} log2p={log2(p):.2f} "
          f"{'IN-PHASE' if log2(p)>thr else 'OUT(gas)'} Lambda0={lam0}")
    print(f"  plant BOTH f1~c0, f2~v on a COMMON j-subset; j<k..>m. (leader=small j; blowup=j>=m)")
    print(f"  {'commonj':>8}{'samp':>6}{'meanNbar':>10}{'E[N^2]':>11}{'maxNbar':>9}{'E2/mu':>8}{'Var/mu':>8}  Nbar-hist")
    r=random.Random(seed)
    for j in range(k-1, min(n,m+4)+1):
        nb=[]
        for _ in range(S):
            c0=M.interp_on_dom([r.randrange(p) for _ in range(n)],tuple(range(k)),cache[tuple(range(k))],p)
            vv=M.interp_on_dom([r.randrange(p) for _ in range(n)],tuple(range(k)),cache[tuple(range(k))],p)
            common=set(r.sample(range(n),j))
            f1=[c0[x] if x in common else (c0[x]+r.randrange(1,p))%p for x in range(n)]
            f2=[vv[x] if x in common else (vv[x]+r.randrange(1,p))%p for x in range(n)]
            nb.append(M.nbar_exact(f1,f2,m,subsets,cache,p))
        st=M.stats(nb); h=dict(sorted(Counter(nb).items()))
        # compress hist
        hs=" ".join(f"{kk}:{vv}" for kk,vv in list(h.items())[:8])
        print(f"  {j:>8}{st['N']:>6}{st['mu']:>10.3f}{st['E2']:>11.2f}{st['mx']:>9}"
              f"{st['ratio']:>8.2f}{st['fisher']:>8.2f}  {hs}")
    print("")

if __name__=="__main__":
    joint_sweep(16,5,8,97,seed=7,S=250)      # gas alive: mechanism visible
    joint_sweep(16,5,8,10337,seed=8,S=250)   # in-phase: does blowup persist? (algebraic, not gas)
