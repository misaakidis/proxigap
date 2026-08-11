from itertools import combinations
from math import comb
import random
u=16; half=8
def mul(A,B):
    C=[0]*(2*half-1)
    for i,ai in enumerate(A):
        if ai:
            for j,bj in enumerate(B):
                if bj: C[i+j]+=ai*bj
    R=[0]*half
    for i,c in enumerate(C): R[i if i<half else i-half]+= c if i<half else -c
    return R
def mono(e):
    e%=2*half; R=[0]*half
    if e<half: R[e]=1
    else: R[e-half]=-1
    return R
def sig(S):
    out=[[0]*half for _ in range(len(S)+1)]; out[0][0]=1
    for i in S:
        z=mono(i)
        for j in range(len(S),0,-1): out[j]=[x+y for x,y in zip(out[j],mul(out[j-1],z))]
    return out
def sub(x,y): return [p-q for p,q in zip(x,y)]
def add(x,y): return [p+q for p,q in zip(x,y)]
def iszero(x): return all(c==0 for c in x)
def divlam(c):
    t=c[0]-sum(c[1:])
    if t%2: return None
    q=[0]*half; q[0]=t//2
    for i in range(1,half): q[i]=q[i-1]+c[i]
    return q

# enumerate defect-4 subsets: A = {b, b+8} ∪ Q
subs=[A for A in combinations(range(u),6)]
def split(A):
    A=set(A); P=set(i for i in A if (i+half)%u in A); return sorted(P),sorted(A-P)
d4=[A for A in subs if len(split(A)[1])==4]
print("defect-4 subsets:",len(d4))

ok1=ok2=ok3=ok4=True
for A in d4:
    P,Q=split(A)
    b=[i for i in P if i<half][0]; beta=mono(2*b)
    e=sig(Q)  # e[0..4]
    S=sig(sorted(A))
    # (1) W_{3,1} = e1*beta^2 - e3*beta + (e2 e3 - e1 e4)
    W31=sub(mul(S[3],S[2]),mul(S[4],S[1]))
    pred=add(sub(mul(e[1],mul(beta,beta)), mul(e[3],beta)), sub(mul(e[2],e[3]),mul(e[1],e[4])))
    ok1 &= iszero(sub(W31,pred))
    # (2) W_{4,2} = (e1 e2 - e3) beta^2 - e1 e4 beta + e3 e4
    W42=sub(mul(S[4],S[3]),mul(S[5],S[2]))
    pred2=add(sub(mul(sub(mul(e[1],e[2]),e[3]),mul(beta,beta)), mul(mul(e[1],e[4]),beta)), mul(e[3],e[4]))
    ok2 &= iszero(sub(W42,pred2))
    # (3) W31 ≡ -lambda*T(Q) mod lambda^2 :  divide (W31 + lambda*T) by lambda twice
    T=sum(Q)
    lamT=[T,-T]+[0]*(half-2)     # lambda*T = (1-x)*T
    c=add(W31,lamT)
    q1=divlam(c); ok3 &= (q1 is not None) and (divlam(q1) is not None)
    # (4) exact expansion: e1 = sum_m (-1)^m S_m lambda^m, S_m = sum_i C(q_i,m)
    lam=[1,-1]+[0]*(half-2)
    acc=[0]*half; lp=[0]*half; lp[0]=1
    for m in range(0,16):
        Sm=sum(comb(qi,m) for qi in Q)
        acc=add(acc,[((-1)**m)*Sm*c2 for c2 in lp]); lp=mul(lp,lam)
    ok4 &= iszero(sub(acc,e[1]))
print("W31 quadratic identity:", ok1)
print("W42 quadratic identity:", ok2)
print("W31 = -lambda*T(Q) mod lambda^2:", ok3)
print("exact digit expansion e1 = sum (-1)^m S_m lam^m:", ok4)

# (5) among the 4480, how many have T(Q) odd (killed at layer 2)?
odd=sum(1 for A in d4 if sum(split(A)[1])%2==1)
print("defect-4 with T(Q) odd (layer-2 kill): %d / %d"%(odd,len(d4)))
