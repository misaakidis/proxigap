"""Exact two-fold adaptive FRI calculation over F_17 on mu_8.

Validates the finite theorem in RSB_SIMPLE_GLASSES_STARK_20261026.md section 17.
Runtime: seconds with numpy; no long scratch computation is required.
Enumerates all 83,521 intermediate words for each tested incoming state,
checks every affine terminal-coincidence root count, and maximizes over all
76,224 syndromes farther than two positions from RS_<4 on mu_8.
For t >= 5 the claimed worst-case value is
1 - (1 - 1/q)^2 + (1 - 1/q)^2 * 2^(-t).
This is an interactive, binding-oracle toy protocol, not Fiat-Shamir security
or a reduction from a large-domain STARK. All displayed fractions are exact.
"""
import numpy as np
from fractions import Fraction
from itertools import product
q=17
omega=9
w4=omega*omega%q
inv2=pow(2,-1,q)
words=np.array(list(product(range(q),repeat=4)),dtype=np.int64)
x4=np.array([pow(w4,i,q) for i in range(4)],dtype=np.int64)
lines=np.array([[(a+b*x)%q for x in x4] for a,b in product(range(q),repeat=2)],dtype=np.int64)
e0=(words[:,0]+words[:,2])*inv2%q
e1=(words[:,1]+words[:,3])*inv2%q
o0=(words[:,0]-words[:,2])*inv2%q
o1=(words[:,1]-words[:,3])*inv2*pow(w4,-1,q)%q
de=(e0-e1)%q;do=(o0-o1)%q
all_roots=(de[:,None]+do[:,None]*np.arange(q))%q
rootcounts=np.count_nonzero(all_roots==0,axis=1)
assert np.all(rootcounts==np.where(do!=0,1,np.where(de==0,q,0)))
def fold(v,g,w):
    h=len(v)//2
    return np.array([((int(v[i])+int(v[i+h]))*inv2+g*(int(v[i])-int(v[i+h]))*inv2*pow(pow(w,i,q),-1,q))%q for i in range(h)],dtype=np.int64)
def best(v,t):
    eq=words==v
    s0=eq[:,0].astype(np.int64)+eq[:,2]
    s1=eq[:,1].astype(np.int64)+eq[:,3]
    total=s0+s1;mx=np.maximum(s0,s1)
    # Score = q * 4^t * acceptance, after optimizing final constant.
    scores=rootcounts*total**t+(q-rootcounts)*mx**t
    brute=int(np.max(scores))
    ell=int(np.max(np.count_nonzero(lines==v,axis=1)))
    ve0=(int(v[0])+int(v[2]))*inv2%q
    ve1=(int(v[1])+int(v[3]))*inv2%q
    vo0=(int(v[0])-int(v[2]))*inv2%q
    vo1=(int(v[1])-int(v[3]))*inv2*pow(w4,-1,q)%q
    if ve0==ve1 and vo0==vo1:
        predicted=q*4**t
    elif vo0!=vo1:
        predicted=max(q*ell**t,4**t+(q-1)*2**t)
    else:
        predicted=max(q*ell**t,3**t+(q-1)*2**t)
    assert brute==predicted,(v,t,brute,predicted)
    return brute,ell
# Evaluate all four-entry intermediate commitments for every tested incoming word.
rng=np.random.default_rng(5032)
checks=0
for v in rng.integers(0,q,size=(50,4)):
    for t in (1,2,4,8):
        best(v,t);checks+=1
# Initial words and their exact distances from RS_<4 on mu_8.
x8=np.array([pow(omega,i,q) for i in range(8)],dtype=np.int64)
initial_code=(words @ np.array([[pow(int(x),j,q) for x in x8] for j in range(4)],dtype=np.int64))%q
for degree in range(4,8):
    f0=np.array([pow(int(x),degree,q) for x in x8],dtype=np.int64)
    distance=8-int(np.max(np.count_nonzero(initial_code==f0,axis=1)))
    for t in (4,8):
        total=0
        for g0 in range(q):
            score,_=best(fold(f0,g0,omega),t)
            total+=score;checks+=1
        actual=Fraction(total,q*q*4**t)
        B=Fraction(1,2)**t;C=Fraction(3,4)**t;r=Fraction(1,q)
        expected={4:r*C+(1-r)*B,
                  5:r+(1-r)*(r*C+(1-r)*B),
                  6:r+(1-r)*B,
                  7:r+(1-r)*(r+(1-r)*B)}[degree]
        assert actual==expected
        print(f'x^{degree}, distance={distance}/8, t={t}: optimal acceptance={actual} ({float(actual):.8f})')
print(f'{checks} incoming-word/query-count cases checked against all {len(words)} intermediate commitments; affine root counts checked for every intermediate word.')
# Complete syndrome census: canonical high coefficients c4,...,c7.
# Remove every syndrome of an error vector of weight at most two.
near=set()
near.add((0,0,0,0))
invn=pow(8,-1,q)
def error_signature(positions,values):
    return tuple(sum(v*pow(int(x8[p]),-j,q) for p,v in zip(positions,values))*invn%q for j in range(4,8))
for pos in range(8):
    for v in range(1,q): near.add(error_signature((pos,),(v,)))
for a in range(8):
    for b in range(a+1,8):
        for va,vb in product(range(1,q),repeat=2): near.add(error_signature((a,b),(va,vb)))
assert len(near)==1+8*(q-1)+28*(q-1)**2==7297
far=np.ones(q**4,dtype=bool)
for c in near: far[((c[0]*q+c[1])*q+c[2])*q+c[3]]=False
assert np.count_nonzero(far)==76224
A=(words[:,0,None]+words[:,1,None]*np.arange(q))%q
Bsy=(words[:,2,None]+words[:,3,None]*np.arange(q))%q
for t in (5,8,16):
    table=np.zeros((q,q),dtype=np.int64)
    for a,b in product(range(q),repeat=2):
        if a==b==0: score=q*4**t
        else:
            ell=3 if a and b in (a%q,-a%q,a*pow(w4,-1,q)%q,-a*pow(w4,-1,q)%q) else 2
            rare=4**t+(q-1)*2**t if b else 3**t+(q-1)*2**t
            score=max(q*ell**t,rare)
        # Independent finite maximization over all intermediate words for
        # every last-stage syndrome, rather than only using the formula.
        representative=(a*x4**2+b*x4**3)%q
        brute,_=best(representative,t)
        assert brute==score
        table[a,b]=brute
    scores=table[A,Bsy].sum(axis=1)
    maxscore=int(np.max(scores[far]))
    expected=(2*q-1)*4**t+(q-1)**2*2**t
    assert maxscore==expected
    print(f'ALL {np.count_nonzero(far)} far syndromes, t={t}: optimum {Fraction(maxscore,q*q*4**t)}')


def check_four_query_switch():
    """An explicit F_97 adaptive switch beats the monomial at t=4."""
    from itertools import combinations
    q=97
    omega=next(x for x in range(2,q) if pow(x,8,q)==1 and pow(x,4,q)!=1)
    i=omega*omega%q
    xs=[pow(omega,j,q) for j in range(8)]
    # H maps an error vector to coefficients c4,...,c7 of its interpolant.
    H=[[pow(x,-d,q)*pow(8,-1,q)%q for x in xs] for d in range(4,8)]
    c=[1,0,0,1]
    for a,b in combinations(range(8),2):
        det=(H[0][a]*H[1][b]-H[0][b]*H[1][a])%q
        assert det
        ua=(c[0]*H[1][b]-c[1]*H[0][b])*pow(det,-1,q)%q
        ub=(H[0][a]*c[1]-H[1][a]*c[0])*pow(det,-1,q)%q
        assert any((ua*H[j][a]+ub*H[j][b]-c[j])%q for j in range(4))
    # No error of support at most two has this syndrome: distance > 1/4.
    ys=np.array([pow(i,j,q) for j in range(4)],dtype=np.int64)
    lines=np.array([[(a+b*int(y))%q for y in ys] for a in range(q) for b in range(q)])
    inv2=pow(2,-1,q)
    def fold(v,beta):
        return [((int(v[j])+int(v[j+2]))*inv2+beta*(int(v[j])-int(v[j+2]))*inv2*pow(pow(i,j,q),-1,q))%q for j in range(2)]
    t=4
    p=Fraction(1,q)+Fraction(q-1,q)*Fraction(1,2)**t
    C=Fraction(3,4)**t
    actual=Fraction(0)
    counts={2:0,3:0,4:0}
    for alpha in range(q):
        v=(ys**2+alpha*ys**3)%q
        matches=np.count_nonzero(lines==v,axis=1)
        ell=int(np.max(matches));counts[ell]+=1
        if ell==3:
            w=lines[int(np.argmax(matches))].copy()
        else:
            w=v.copy()
            if alpha==0: w[0]=(int(w[0])+1)%q
        s0=int(w[0]==v[0])+int(w[2]==v[2]);s1=int(w[1]==v[1])+int(w[3]==v[3])
        for beta in range(q):
            u=fold(w,beta)
            best=max(s0*int(u[0]==c)+s1*int(u[1]==c) for c in range(q))
            actual+=Fraction(best,4)**t/(q*q)
    assert counts=={2:q-4,3:4,4:0}
    expected=p+Fraction(4,q)*(C-p)-Fraction(1,q*q)*(1-C)
    assert actual==expected
    monomial=1-Fraction(q-1,q)**2+Fraction(q-1,q)**2*Fraction(1,2)**t
    assert actual>monomial
    print(omega,i,counts,actual,monomial,actual-monomial)


check_four_query_switch()
