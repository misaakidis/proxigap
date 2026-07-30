"""R84 -- WHY does the near-flip band-vanishing exponent collapse from q to ~2?

For each near-flip band-killer c (a same-fibre difference with c_fold weight 2 mod 2), classify
each band row r=1..q as CHAR-0-FREE (S_r(c) = 0 exactly over Z, so mod p costs nothing) or a
GENUINE mod-p condition.  The count of genuine conditions is the effective exponent alpha.

Key split (exact): S_r(c) = sum_{y<h} g^{ry}[c(y) + (-1)^r c(y+h)], so
  EVEN r sees c_fold(y) = c(y)+c(y+h);  ODD r sees c_antifold(y) = c(y)-c(y+h).
A near-flip has SMALL c_fold (weight 2 mod 2) but is otherwise antipodal, so we test how many
rows are char-0-free and where the genuine conditions concentrate.
"""
import itertools, collections, math, cmath
from fractions import Fraction

def is_prime(x):
    if x<2: return False
    if x%2==0: return x==2
    d=3
    while d*d<=x:
        if x%d==0: return False
        d+=2
    return True
def proot(n,p):
    for g in range(2,p):
        if pow(g,n,p)==1 and pow(g,n//2,p)!=1: return g
    return None

def char0_zero(c,n,r):
    """is S_r(c) = 0 EXACTLY over C? (c real integer vector)"""
    s=sum(c[x]*cmath.exp(2j*cmath.pi*r*x/n) for x in range(n) if c[x])
    return abs(s)<1e-9

def near_flip_killers(n,q,t,p):
    h=n//2; g=proot(n,p)
    pw=[[pow(g,(r*i)%n,p) for i in range(n)] for r in range(1,q+1)]
    fib=collections.defaultdict(list)
    for M in itertools.combinations(range(n),t):
        fib[tuple(sum(pw[r][i] for i in M)%p for r in range(q))].append(M)
    out=[]
    for mem in fib.values():
        if len(mem)<2: continue
        for A,B in itertools.combinations(mem,2):
            c=[0]*n
            for a in A: c[a]+=1
            for b in B: c[b]-=1
            cf=[(c[y]+c[y+h])&1 for y in range(h)]
            w=sum(cf)
            out.append((c,w))
    return out

if __name__=='__main__':
    print("=== EFFECTIVE EXPONENT: char-0-free rows vs genuine mod-p conditions ===",flush=True)
    print("  for each killer, count band rows with S_r(c)=0 EXACTLY (free) vs != 0 (genuine).",flush=True)
    print("  cell           p    weight-class  #killers  <genuine rows>  <char0-free>  q",flush=True)
    for (n,q,t) in [(16,4,4),(16,4,6),(32,4,6),(32,4,8),(16,3,6)]:
        p=n+1
        while not(is_prime(p) and (p-1)%n==0 and proot(n,p)): p+=1
        ks=near_flip_killers(n,q,t,p)
        if not ks: 
            print("  n=%d q=%d t=%d: no killers at p=%d"%(n,q,t,p),flush=True); continue
        byw=collections.defaultdict(list)
        for c,w in ks:
            genuine=sum(1 for r in range(1,q+1) if not char0_zero(c,n,r))
            free=q-genuine
            byw[w].append((genuine,free))
        for w in sorted(byw):
            gs=[x[0] for x in byw[w]]; fs=[x[1] for x in byw[w]]
            print("  n=%2d q=%d t=%d  %4d  wt=%d          %5d      %.2f          %.2f       %d"
                  %(n,q,t,p,w,len(byw[w]),sum(gs)/len(gs),sum(fs)/len(fs),q),flush=True)
        print(flush=True)
