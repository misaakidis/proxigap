"""O026j -- THE E-LAW AND THE N-LAW: the two harmonics of the spine defect of an odd set, exactly, through its sub-halves.
E-law and N-law.  With sigma3' = 1 + c' (c' the coboundary), P = a'+a'', Q = a'', N_A = a'a'' = (P+Q)Q, Nm = P^2 + w'Q^2:
   gamma(a)_e * Nm = P^2 gamma'(P) + w' N_A + w'^2 Q^2 gamma'(Q) + w' (P+Q) c'(Q)          [E-law, exact]
   gamma(a)_o * Nm = c'(N_A) + c'(Q) c'(P+Q) + w' (P+Q) sigma3'(Q)                        [N-law numerator, exact]
   hence v'(gamma(a)_o) >= v'(N_A) + 1  (each term has depth >= v'(N_A)+1)."""
import sys, random; sys.path.insert(0,'/home/user/proxigap/experiments'); sys.path.insert(0,'.')
from o026b_spine_defect import ek, depth, add, superset_zeta, wmul, winv, sigma3, gamma
from collections import Counter
random.seed(12)
def dep(z): return next((j for j in range(len(z)) if z[j]), len(z))
def pf(n,p):
    X=[x for x in range(n) if random.random()<p]
    return [x for x in X if (x+n//2)%n not in X or x<(x+n//2)%n]
def s3w(f,h): return superset_zeta(sigma3(superset_zeta(f,h),h),h)     # sigma3 in w-basis
def gam_general(x,h):
    """gamma(x) = x^2 + sigma3(x)/x for any nonzero x (division exact since sigma3(x) = w^v u^v ...)."""
    al=dep(x)
    if al>=h: return None
    v=x[al:]+[0]*al; s=s3w(x,h); assert not any(s[:al]); q=wmul(s[al:]+[0]*al, winv(v,h), h)
    return add(wmul(x,x,h), q)
okE=okN=okNlaw=0; T=0; cases=Counter()
for H in (16,32,64):
    h=H//2; wp=[0,1]+[0]*(h-2)
    tries=0
    while tries<1500:
        A=pf(H,random.choice([0.1,0.3,0.5,0.7]))
        if len(A)%2==0 or len(A)<3: continue
        tries+=1; T+=1
        A1=sorted((x//2)%h for x in A if x%2==0); A2=sorted(((x-1)//2)%h for x in A if x%2)
        a1=superset_zeta(ek(A1,1,h),h); a2=superset_zeta(ek(A2,1,h),h)
        P=add(a1,a2); Q=a2; NA=wmul(a1,a2,h); Nm=add(wmul(P,P,h), wmul(wp,wmul(Q,Q,h),h))
        gA=gamma(ek(A,1,H),H); ge=gA[0::2][:h]; go=gA[1::2][:h]
        gP=gam_general(P,h); gQ=gam_general(Q,h) if any(Q) else [0]*h
        cQ=add(s3w(Q,h),Q); cNA=add(s3w(NA,h),NA); cPQ=add(s3w(a1,h),a1)   # c'(P+Q) = c'(a')
        rhsE=add(add(wmul(wmul(P,P,h),gP,h), wmul(wp,NA,h)), add(wmul(wmul(wp,wp,h),wmul(wmul(Q,Q,h),gQ,h),h), wmul(wp,wmul(a1,cQ,h),h)))
        okE += (wmul(ge,Nm,h)==rhsE)
        rhsN=add(add(cNA, wmul(cQ,cPQ,h)), wmul(wp,wmul(a1,s3w(Q,h),h),h))
        okN += (wmul(go,Nm,h)==rhsN)
        okNlaw += (dep(go) >= dep(NA)+1) if any(NA) else 1
        cases[(H,'alpha' if len(A1)%2 else 'beta')]+=1
print("E-law identity:",okE,"/",T,"  N-law identity:",okN,"/",T,"  v'(gamma_o) >= v'(N_A)+1:",okNlaw,"/",T, dict(cases))
