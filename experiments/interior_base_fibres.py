import itertools, collections
from fractions import Fraction
u2=8; half=u2//2   # base rung mu_8 = Z[x]/(x^4+1)
def vec(exps):
    v=[0]*half
    for e in exps:
        e%=u2
        if e<half: v[e]+=1
        else: v[e-half]-=1
    return tuple(v)
def sigma(S,r):
    tot=[0]*half
    for T in itertools.combinations(S,r):
        w=vec([sum(T)]) if T else vec([0])
        for i in range(half): tot[i]+=w[i]
    return tuple(tot)
# exact ratio classes in Q(zeta_8): represent sigma_r as element, compare ratios by cross-multiplication
import numpy as np
def mul(a,b):  # multiply in Z[x]/(x^4+1)
    out=[0]*(2*half-1)
    for i,ai in enumerate(a):
        for j,bj in enumerate(b): out[i+j]+=ai*bj
    for d in range(2*half-2,half-1,-1):
        out[d-half]-=out[d]; out[d]=0
    return tuple(out[:half])
subs=list(itertools.combinations(range(u2),3))
print("base rung mu_8, 3-subsets:",len(subs),"  (a/2 = 3 = b' at rung 8)")
def fibres(num,den):
    # group S by the ratio sigma_num/sigma_den  (cross-multiplication classes)
    cls=collections.defaultdict(list)
    for S in subs:
        N=sigma(S,num); D=sigma(S,den)
        cls[(N,D)].append(S)          # exact pair; refine below by cross-mult equivalence
    # merge classes with equal ratio: N1*D2 == N2*D1
    keys=list(cls); merged=[]
    used=[False]*len(keys)
    for i,ki in enumerate(keys):
        if used[i]: continue
        grp=list(cls[ki]); used[i]=True
        for j in range(i+1,len(keys)):
            if used[j]: continue
            kj=keys[j]
            if mul(ki[0],kj[1])==mul(kj[0],ki[1]):
                grp+=cls[kj]; used[j]=True
        merged.append(len(grp))
    return max(merged)
print()
print("predicted interior counts = max char-0 fibre of the reduced ratio at the base rung:")
for label,(nu,de),measured in [("sigma_1  (i,k)=(2,0)",(1,0),3),
                               ("sigma_2  (i,k)=(4,0)",(2,0),2),
                               ("sigma_2/sigma_1  (i,k)=(4,2) and (3,1)",(2,1),5),
                               ("sigma_3/sigma_2  (i,k)=(5,3)",(3,2),3),
                               ("sigma_3/sigma_1  (i,k)=(5,1)",(3,1),2),
                               ("sigma_3/sigma_0 = product pin  [BOUNDARY]",(3,0),7)]:
    f=fibres(nu,de)
    print(f"   {label:42s} max fibre = {f}   measured = {measured}   {'MATCH' if f==measured else 'MISMATCH'}")
