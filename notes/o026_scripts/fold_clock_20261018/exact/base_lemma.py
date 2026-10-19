"""Base lemma data: for every G subset of mu_16 and every 0 < a < |G|, is e_a(G) = 0 in Z[zeta_16]?  Each vanishing (G,a) is tested against
three proved mechanisms: (A) G antipodal and a odd; (B) G a union of mu_{2^j}-cosets (j>=1) and 2^j does not divide a; (C) G = kappa/G with both
square roots of kappa in G and a = |G|/2; and against their product closure: G = G1 u G2 (disjoint) with E_G = E_G1 E_G2 and
e_a(G) = sum_i e_i(G1) e_{a-i}(G2) vanishing termwise by (A)-(C) on the factors (recursively).  Reports the unexplained (G,a) up to rotation."""
import itertools
N=16; m=N//2
def zmul(a,b):
    c=[0]*m
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    k=i+j
                    if k>=m: c[k-m]-=x*y
                    else: c[k]+=x*y
    return c
def zunit(i):
    c=[0]*m; i%=N
    if i>=m: c[i-m]=-1
    else: c[i]=1
    return c
def es(G):
    e=[[0]*m for _ in range(len(G)+1)]; e[0][0]=1
    for i in G:
        u=zunit(i)
        for k in range(len(e)-1,0,-1): e[k]=[x+y for x,y in zip(e[k],zmul(e[k-1],u))]
    return e
def antipodal(G): S=set(G); return all(((i+m)%N) in S for i in G)
def coset_union(G,j):   # union of cosets of mu_{2^j}: step N/2^j
    S=set(G); step=N>>j; return all(((i+step)%N) in S for i in G)
def reflection(G,a):
    S=set(G)
    if 2*a!=len(G): return False
    for kap in range(N):           # G = kappa/G  <=>  i in G => kap - i in G ; both roots of kappa: kap even, roots kap/2 and kap/2+8
        if kap%2: continue
        if all(((kap-i)%N) in S for i in G) and (kap//2)%N in S and (kap//2+m)%N in S: return True
    return False
def basic(G,a):
    if antipodal(G) and a%2==1: return "A"
    for j in range(1,5):
        if coset_union(G,j) and a%(1<<j)!=0: return "B%d"%j
    if reflection(G,a): return "C"
    return None
from functools import lru_cache
@lru_cache(maxsize=None)
def explained(G,a):
    G=tuple(sorted(G))
    if basic(G,a): return True
    # product closure: split G into two nonempty parts; e_a(G) = sum_i e_i(G1) e_{a-i}(G2); need every term zero by recursion (sufficient, not necessary)
    n=len(G)
    if n<=2: return False
    for r in range(1,n//2+1):
        for G1 in itertools.combinations(G,r):
            G2=tuple(x for x in G if x not in G1)
            if all((i==0 or i==len(G1) or explained(G1,i)) and (a-i==0 or a-i==len(G2) or explained(G2,a-i)) or
                   (0<i<len(G1) and explained(G1,i)) or (0<a-i<len(G2) and explained(G2,a-i))
                   for i in range(max(0,a-len(G2)),min(a,len(G1))+1)):
                # careful: term i vanishes iff e_i(G1)=0 or e_{a-i}(G2)=0 (with e_0=1, e_full=product nonzero)
                ok=True
                for i in range(max(0,a-len(G2)),min(a,len(G1))+1):
                    z1=(0<i<len(G1)) and explained(G1,i); z2=(0<a-i<len(G2)) and explained(G2,a-i)
                    if not (z1 or z2): ok=False; break
                if ok: return True
    return False
vanish=[]; unexplained=[]
for g in range(2,N):
    for G in itertools.combinations(range(N),g):
        if G[0]!=0: continue                     # one representative per rotation (G containing 0) -- rotation preserves vanishing
        e=es(G)
        for a in range(1,g):
            if not any(e[a]):
                vanish.append((G,a))
                if not explained(G,a): unexplained.append((G,a))
print("mu_16: vanishing (G,a) with 0 in G: %d; unexplained by A/B/C and products: %d" % (len(vanish),len(unexplained)))
from collections import Counter
print("by |G|:", sorted(Counter(len(G) for G,a in vanish).items()))
print("unexplained examples:", unexplained[:12])
# --- structure of the exotic patterns: complement duality e_a(G) = (-1)^a h_a(G^c) (E_G E_{G^c} = 1 - z^16); test the complements H (|H| = 7)
# for the balanced pairwise-sum histogram, and look for defective symmetries (H minus/plus one point antipodal, coset or reflection)
from collections import Counter
seen=set(); rows=[]
for G,a in unexplained:
    H=tuple(sorted(set(range(N))-set(G)))
    key=min(tuple(sorted((x-H[0])%N for x in H)), tuple(sorted((-x+H[0])%N for x in H)))   # up to rotation and inversion
    if key in seen: continue
    seen.add(key)
    if a==2:
        hist=Counter((i+j)%N for i in H for j in H if i<=j)
        bal=all(hist[k]==hist[(k+m)%N] for k in range(m))
        def sym(S):
            S=tuple(sorted(S)); return ("anti" if antipodal(S) else "")+("".join("B%d"%j for j in range(1,4) if coset_union(S,j)))+("refl" if any(all(((kap-i)%N) in set(S) for i in S) for kap in range(N)) else "")
        defect=[(x,sym(tuple(y for y in H if y!=x))) for x in H if sym(tuple(y for y in H if y!=x))]
        rows.append((H,bal,defect))
print("exotic patterns up to rotation/inversion: %d; all are complements H of size 7 with balanced pairwise-sum histogram: %s" % (len(rows), all(b for _,b,_ in rows)))
for H,bal,defect in rows[:8]: print("  H =",H," H minus one point symmetric:",defect)
