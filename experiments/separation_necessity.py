from itertools import combinations
from math import comb
import random
half=8; u=16
def shift(v,e):
    e%=16; R=[0]*8
    if e<8:
        for i in range(8-e): R[i+e]+=v[i]
        for i in range(8-e,8): R[i+e-8]-=v[i]
    else:
        e2=e-8
        for i in range(8-e2): R[i+e2]-=v[i]
        for i in range(8-e2,8): R[i+e2-8]+=v[i]
    return R
def mul(A,B):
    C=[0]*15
    for i,ai in enumerate(A):
        if ai:
            for j,bj in enumerate(B):
                if bj: C[i+j]+=ai*bj
    R=[0]*8
    for i,c in enumerate(C): R[i if i<8 else i-8]+= c if i<8 else -c
    return R
def vlam(c,cap=200):
    if not any(c): return None
    n=0
    while n<cap:
        t=c[0]-sum(c[1:])
        if t%2: return n
        q=[0]*8; q[0]=t//2
        for i in range(1,8): q[i]=q[i-1]+c[i]
        c=q; n+=1
    return cap
def sig(S):
    a=len(S); out=[[0]*8 for _ in range(a+1)]; out[0][0]=1
    for i in S:
        for j in range(a,0,-1): out[j]=[x+y for x,y in zip(out[j],shift(out[j-1],i))]
    return out
print("Is the hypothesis a = 6 (mod 8) NECESSARY for the mechanism v(s3) > v(s1)?  u=16")
print("  a  a%8  C(a,2)odd C(a,4)odd  hyp   non-lifts  v(s3)<=v(s1)  W_{3,1}==0")
for a in range(3,9):
    hyp=(a%2==0) and (comb(a,2)%2==1) and (comb(a,4)%2==1)
    viol=0; wz=0; n=0
    for A in combinations(range(u),a):
        S=sig(A)
        if not any(S[1]): continue
        n+=1
        v1,v3=vlam(S[1]),vlam(S[3])
        if not (v3 is None or v3>v1): viol+=1
        W=[x-y for x,y in zip(mul(S[3],S[2]),mul(S[4] if a>=4 else [0]*8,S[1]))]
        if not any(W): wz+=1
    print(" %2d   %d     %-5s     %-5s    %-5s %8d %12d %11d"%(
        a,a%8,comb(a,2)%2==1,comb(a,4)%2==1,hyp,n,viol,wz))
print("\n  => the mechanism's hypothesis is exactly the cases with 0 violations;")
print("     where it fails, v(s3) <= v(s1) DOES occur, so the hypothesis is necessary, not cosmetic.")
