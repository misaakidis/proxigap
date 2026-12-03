# Cubic lines in Poonen-Rubinstein form.  Fold reduction: two antipodal triples {+-a, c}, {+-b, d} and a free triple
# {y1,y2,y3}; points (A=a^2 -> d), (B=b^2 -> c), (z_i=y_i^2 -> y_i) lie on one Mobius graph, i.e.
# CR(A,B,z1,zi) = CR(d,c,y1,yi), i = 2,3.  On the circle CR = s13 s24 / (s14 s23), s_ij = sin(pi (e_i - e_j)/n).
# Identity: s13 s24 * t14 t23 = t13 t24 * s14 s23 (four sines each side).
import itertools, math, pickle, os, sys
from collections import Counter
src=open('cubicsym.py').read(); exec(src.split("for n in (16,32,64):")[0])
def cache(n):
    f=f'cubiclines_{n}.pkl'
    if os.path.exists(f): return pickle.load(open(f,'rb'))
    L=[sorted(sorted(T) for T in cfg) for cfg in lines(n)]; pickle.dump(L,open(f,'wb')); return L
def fold(cfg,n):
    anti=[T for T in cfg if any(((x+n//2)%n) in T for x in T)]; free=[T for T in cfg if T not in anti][0]
    (a,c),(b,d)=[([x for x in T if (x+n//2)%n in T][0],[x for x in T if (x+n//2)%n not in T][0]) for T in anti]
    return a,b,c,d,free
def kcls(k,n):  # |sin(pi k/n)| class
    k%=n; return min(k,n-k)
def identity_args(cfg,n,i):
    a,b,c,d,y=fold(cfg,n)
    P=[2*a,2*b,2*y[0],2*y[i]]      # z-side exponents in units of 1/n turn... (z = y^2 has exponent 2e)
    Q=[d,c,y[0],y[i]]
    s=lambda E,p,q: E[p]-E[q]
    lhs=[s(P,0,2),s(P,1,3),s(Q,0,3),s(Q,1,2)]
    rhs=[s(Q,0,2),s(Q,1,3),s(P,0,3),s(P,1,2)]
    return lhs,rhs
def check(lhs,rhs,n):
    f=lambda ks: math.prod(math.sin(math.pi*k/n) for k in ks)
    return abs(f(lhs)-f(rhs))<1e-9
def trivial(lhs,rhs,n):
    return sorted(kcls(k,n) for k in lhs)==sorted(kcls(k,n) for k in rhs)
def ctype(lhs,rhs,n):
    # 32 signed monomials zeta_{2n}^{sum eps k}; group labels by position mod n (antipodal classes)
    mons=[]
    for side,ks,sg0 in (('L',lhs,1),('R',rhs,-1)):
        for eps in itertools.product((1,-1),repeat=4):
            pos=sum(e*k for e,k in zip(eps,ks))%(2*n); sg=sg0*math.prod(eps)
            mons.append(((side,eps),sg,pos))
    g={}
    for lab,sg,pos in mons: g.setdefault(pos%n,[]).append((lab,sg*(-1 if pos>=n else 1)))
    assert all(sum(s for _,s in grp)==0 for grp in g.values())
    return frozenset(frozenset(l for l,_ in grp) for grp in g.values() if len(grp)>0)
seen=set()
for n in (16,32,64):
    L=cache(n); bad=0; triv=Counter(); types=set()
    for cfg in L:
        for i in (1,2):
            lhs,rhs=identity_args(cfg,n,i)
            if not check(lhs,rhs,n): bad+=1
            triv[trivial(lhs,rhs,n)]+=1
            types.add(ctype(lhs,rhs,n))
    new=len(types-seen); seen|=types
    print(f"n={n}: configurations {len(L)}, identities failing {bad}, trivial (same sine multiset) {triv[True]}, non-trivial {triv[False]}; raw cancellation partitions {len(types)}, new {new}")
