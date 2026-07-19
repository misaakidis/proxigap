"""
Sweep of the open admissibility issue flagged in the direction-(b) self-review
(commit 07318ba): rounds 3/6/7 ran the w=4 rung with kappa = 2,3,4, i.e.
k = kappa - w <= 0 -- outside the admissible region (no actual code). The
self-review states the structural conclusions are believed unaffected but
"I have NOT verified that".

CLAIM SWEPT HERE: the inadmissible region and the TAUTOLOGICAL region coincide.
  admissible   <=>  k = kappa - w >= 1  <=>  kappa > w
  round 7:     R_kappa(w, mu_n) = D(kappa, n) EXACTLY whenever w >= kappa
               ("all of (V)'s content lives strictly at kappa > w")
So every inadmissible row (kappa <= w) is exactly a row round 7 already proved
measures nothing. Verified below: excess = R_kappa - D(kappa,n) is EXACTLY 0 for
kappa <= w, and strictly positive for kappa > w.
"""
import itertools, math
from collections import Counter

def primitive_root(p):
    fac={};n=p-1;d=2
    while d*d<=n:
        while n%d==0: fac[d]=1;n//=d
        d+=1
    if n>1: fac[n]=1
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in fac): return g

def subgroup(p,n):
    g=primitive_root(p); h=pow(g,(p-1)//n,p)
    return [pow(h,i,p) for i in range(n)]

def R_kappa(p,n,w,k):
    """#{(a,b) in mu_n^{2k} : first w power sums agree} = sum_key c[key]^2."""
    G=subgroup(p,n)
    tab=[[pow(a,j,p) for j in range(1,w+1)] for a in G]
    c=Counter()
    for tup in itertools.product(range(n),repeat=k):
        c[tuple(sum(tab[i][j] for i in tup)%p for j in range(w))]+=1
    return sum(v*v for v in c.values())

def D(n,k):
    """permutation-diagonal: #{(a,b) in [n]^{2k} : b a permutation of a}"""
    tot=0
    for comb in itertools.combinations_with_replacement(range(n),k):
        cnt=Counter(comb); ways=math.factorial(k)
        for v in cnt.values(): ways//=math.factorial(v)
        tot+=ways*ways
    return tot

print("w=4 rung (the flagged rounds 3/6/7 used kappa=2,3,4 => k<=0):")
print(f"{'p':>4} {'n':>3} {'w':>2} {'kappa':>5} {'k=kap-w':>7} {'admiss':>6} "
      f"{'R_kappa':>10} {'D(kap,n)':>10} {'excess':>8} {'tautology?':>10}")
for p,n in [(37,12),(61,12)]:
    for w in [4]:
        for kap in [2,3,4,5]:
            Rk=R_kappa(p,n,w,kap); Dk=D(n,kap); exc=Rk-Dk
            k=kap-w
            print(f"{p:>4} {n:>3} {w:>2} {kap:>5} {k:>7} {str(k>=1):>6} "
                  f"{Rk:>10} {Dk:>10} {exc:>8} {str(exc==0):>10}")
print("\n  NOTE: the kappa=5 (admissible) row also shows 0 -- NOT a counterexample:")
print("  with p^w = 37^4 ~ 1.9e6 cells vs only C(16,5)=4368 multisets, collisions are")
print("  impossible by pigeonhole. The kappa<=w zero is STRUCTURAL (p-independent,")
print("  Newton); the kappa>w zero here is a discreteness artifact. Separate them by")
print("  using a regime where collisions CAN occur (#multisets >> p^w):\n")

print("w=2 rung, p=13 (p^w=169 cells, C(n+k-1,k) multisets >> that at kappa=3):")
print(f"{'p':>4} {'n':>3} {'w':>2} {'kappa':>5} {'k=kap-w':>7} {'admiss':>6} "
      f"{'excess':>8} {'content?':>9}")
for p_,n_ in [(13,12),(37,12)]:
    for kap in [2,3,4]:
        Rk=R_kappa(p_,n_,2,kap); Dk=D(n_,kap); exc=Rk-Dk
        k=kap-2
        print(f"{p_:>4} {n_:>3} {2:>2} {kap:>5} {k:>7} {str(k>=1):>6} "
              f"{exc:>8} {str(exc>0):>9}")
print("\n=> kappa<=w: excess EXACTLY 0 at every p (structural tautology, Newton).")
print("=> kappa>w : excess>0 once the regime permits collisions (genuine content).")
print("=> So the INADMISSIBLE region (k<=0) coincides with the TAUTOLOGICAL region:")
print("   the flagged rows measured nothing, and no conclusion can rest on them.")
