import math, cmath
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u=16;m=8
print("Mean-square identity:  (1/2T) int_{-T}^{T}|Z(t)|^2 dt -> sum over EXACT magnitude coincidences")
print("  = |G| if all |sigma_c| distinct.  i.e. sqrt-cancellation holds in RMS over t, unconditionally.\n")
print(f"{'p':>7} {'|G|':>5} {'distinct |s|?':>13} {'RMS avg |Z|^2 (T=200)':>22} {'/|G|':>7} {'near-coinc sign corr':>20}")
for p in [3889,9377,20161,28001]:
    if any(p%d==0 for d in range(3,int(p**.5)+1,2)) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); S=[]
    for c in range(1,p):
        if c in seen: continue
        seen|={(c*pow(om,k,p))%p for k in range(u)}
        v=1.0
        for j in range(m): v*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        S.append(v)
    nG=len(S)
    L=[math.log(abs(v)) for v in S]; E=[1 if v>0 else -1 for v in S]
    distinct = len(set(round(x,9) for x in L))==nG
    # RMS over t grid
    T=200.0; K=4000; acc=0.0
    for i in range(K):
        t=-T+2*T*(i+0.5)/K
        Z=sum(E[k]*cmath.exp(1j*t*L[k]) for k in range(nG))
        acc+=abs(Z)**2
    rms=acc/K
    # near-coincidence sign correlation: pairs within delta in log-magnitude
    idx=sorted(range(nG), key=lambda k:L[k]); delta=1.0/T
    npair=0; scorr=0
    for a in range(nG):
        for b in range(a+1,nG):
            ia,ib=idx[a],idx[b]
            if L[ib]-L[ia]>delta: break
            npair+=1; scorr+=E[ia]*E[ib]
    print(f"{p:>7} {nG:>5} {str(distinct):>13} {rms:>22.1f} {rms/nG:>7.3f} {f'{scorr}/{npair}':>20}")
print("\n(RMS/|G| ~ 1 confirms the identity; near-coinc sign corr is the residual object)")
