# Max number of pairs {x, i(x)} inside mu_L for a Mobius involution i that is neither a reflection x -> c/x nor x -> -x.
# An involution is fixed by two swapped pairs (1 <-> y1), (x2 <-> y2); rotation lets x1 = 1.
import numpy as np, sys
L=int(sys.argv[1]); Z=np.exp(2j*np.pi*np.arange(L)/L)
best=(0,None); hist={}
for j1 in range(1,L):            # 1 <-> y1
    y1=Z[j1]
    for k2 in range(1,L):
        if k2==j1: continue
        x2=Z[k2]
        Y2=Z[np.arange(L)]       # all candidate partners of x2
        # involution swapping a<->b and c<->d: i(z) = (p z + q)/(r z - p) with p,q,r solving i(a)=b, i(c)=d
        # linear: p(a+b) + q - r a b = 0 ; p(c+d) + q - r c d = 0  -> fix r = 1 (r=0 is affine, handled separately)
        a,b,c=1.0+0j,y1,x2; d=Y2
        # p(a+b - c - d) = a b - c d  (subtract), q = a b - p(a+b)
        den=(a+b-c-d); ok=np.abs(den)>1e-12
        p=np.where(ok,(a*b-c*d)/np.where(ok,den,1),0); q=a*b-p*(a+b)
        for t in np.nonzero(ok & (np.arange(L)!=k2) & (np.arange(L)!=j1) & (np.arange(L)!=0))[0]:
            if t<k2: continue
            im=(p[t]*Z+q[t])/(Z-p[t]+1e-300)
            ang=np.angle(im)*L/(2*np.pi)
            hit=(np.abs(np.abs(im)-1)<1e-9)&(np.abs(ang-np.round(ang))<1e-7)&(np.abs(im-Z)>1e-9)
            cnt=int(hit.sum())//2
            prod=im[hit]*Z[hit]
            refl=cnt>0 and np.allclose(prod,prod[0])
            half=cnt>0 and np.allclose(im[hit],-Z[hit])
            if refl or half: continue
            hist[cnt]=hist.get(cnt,0)+1
            if cnt>best[0]: best=(cnt,(j1,k2,t))
print(f"L={L}: non-reflection involutions, pair-count histogram {dict(sorted(hist.items()))}, max {best}")
