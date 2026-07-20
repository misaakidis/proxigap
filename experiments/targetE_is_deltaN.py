"""IDEA 2: is Target E's LO the same object as delta_N at kappa = 3?

Target E (targetE_fold_LO_litcheck.md):
  atoms sqrt(A_i) in mu_{2^v};  alphabet (eps,delta) in {+-1}^3 x {+-1}^3;
  condition on (A,B) with sum A = sum B;
  LO := fraction of sign patterns with sum eps_i sqrt(A_i) = sum delta_j sqrt(B_j),
        BEYOND THE DIAGONAL.       Needs LO <= C/s.

delta_N (fold_moment_recursion 18.1):
  atoms r_i = rep(c_i) = sqrt(c_i) in mu_n;  delta in {+-1}^{2 kappa};
  condition sum c_i = sum c'_i  (i.e. sum r_i^2 = sum r'^2_i);
  S = #{delta : sum delta_j rho_j = 0};  non-diagonal.

CLAIM: same object, with LO = E[S | Sol, non-diag] / 4^kappa at kappa = 3.
CHECK: compute both from the same enumeration and compare, then compare the
required bound C/s against the annealed rate 1/p.
"""
import sys, itertools
sys.path.insert(0, "experiments")
from collections import Counter
from vacuity import Harness

def setup(p,n):
    g=next(a for a in range(2,p) if pow(a,n,p)==1 and all(pow(a,n//q,p)!=1 for q in {2}))
    h=n//2
    return [pow(g,j,p) for j in range(h)], [pow(g,2*j,p) for j in range(h)], h

def both(p,n,kap):
    R,C,h=setup(p,n)
    signs=list(itertools.product([1,-1],repeat=kap))
    tuples=list(itertools.product(range(h),repeat=kap))
    cache={t:Counter([sum(s*R[i] for s,i in zip(sg,t))%p for sg in signs]) for t in tuples}
    csum={t:sum(C[i] for i in t)%p for t in tuples}
    nd_S=0; nd_pairs=0
    for t in tuples:
        for t2 in tuples:
            if csum[t]!=csum[t2]: continue
            if sorted(t)==sorted(t2): continue
            nd_S+=sum(cache[t][x]*cache[t2].get(x,0) for x in cache[t]); nd_pairs+=1
    ES = nd_S/nd_pairs if nd_pairs else 0.0
    LO = ES/4**kap                       # Target E's "fraction of sign patterns"
    return ES, LO, nd_pairs, nd_S

H=Harness("Target E LO == delta_N at kappa=3",
          informative="non-diagonal sign completions exist (nd_S > 0)")
H.expect("p=97,n=16,k=3")
print(f"{'p':>5}{'n':>4}{'k':>3}{'nd pairs':>10}{'nd S':>8}{'E[S|Sol,nd]':>13}"
      f"{'LO':>10}{'annealed 1/p':>13}{'Target E needs C/s':>19}  ratio LO/(C/s)")
for (p,n,kap) in [(97,16,3),(193,32,3),(97,16,2),(193,16,3)]:
    if (p-1)%n: continue
    ES,LO,npair,ndS = both(p,n,kap)
    s=n
    need=1.0/s
    H.row(f"p={p},n={n},k={kap}", informative=(ndS>0), ok=(LO<=need),
          data={"LO":f"{LO:.5f}","need":f"{need:.4f}"})
    print(f"{p:>5}{n:>4}{kap:>3}{npair:>10}{ndS:>8}{ES:>13.5f}{LO:>10.5f}"
          f"{1/p:>13.5f}{need:>19.4f}  {LO/need:8.3f}"
          + ("" if ndS>0 else "   <-- VACUOUS"))
raise SystemExit(H.report(verbose=False))
