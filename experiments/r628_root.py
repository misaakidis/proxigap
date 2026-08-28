# R628 SectionG -- THE ROOT CERTIFICATE IN CLOSED FORM, and the certificate-scale law.
#
# ROOT (g = 1) CERTIFICATE.  Summing all h equations of the digit-1 system:
#     columns:  sum_r deg[r][i] = C(m-1,2)  for every i   ->  cancels iff C(m-1,2) is EVEN
#     constant: sum_r (delta_r/2 + K_r) = C(m,3)/2 + Q(1)
# where Q = Etilde_3 div (y^h - 1) is the ALI quotient and Q(1) = #{triples with odd wrap} mod 2
# is its AUGMENTATION.  So:
#     THE ROOT KILL FIRES  <=>  C(m-1,2) even  AND  C(m,3)/2 + Q(1) odd.
#
# SCALE LAW.  For a co-ball member with ball scale a and defect pair gap 2^t (t >= a+1),
# the coarsest certificate sits at   g0 = 1 if t = a+1,  else g0 = 2^t.
from itertools import combinations
from collections import Counter, defaultdict
from math import comb

def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            if size==2:
                out.append(dict(a=a,beta=beta,P=tuple(B),M=tuple(B),degen=True,
                                S=tuple(sorted(set(range(h))-set(B)))))
            else:
                for hb in (0,1):
                    Hb=[x for x in B if ((x>>a)&1)==hb]
                    for P in combinations(Hb,2):
                        M=tuple(sorted(set(B)-set(P)))
                        out.append(dict(a=a,beta=beta,P=P,M=M,degen=False,
                                        S=tuple(sorted(set(range(h))-set(M)))))
    return out

def data(h,S):
    S=sorted(S); m=len(S)
    N=[0]*h; K=[0]*h; deg=[[0]*m for _ in range(h)]
    Q1=0; tot=0
    for T in combinations(range(m),3):
        cs=S[T[0]]+S[T[1]]+S[T[2]]; r=cs%h
        N[r]+=1; K[r]^=(cs//h)&1; Q1^=(cs//h)&1; tot+=1
        for i in T: deg[r][i]+=1
    return m,N,K,deg,Q1,tot

def rows_of(h,N,K,deg):
    return [([d&1 for d in deg[r]], ((N[r]//2)+K[r])&1) for r in range(h)]

def klass(h,rr,g,rho):
    vec=None; val=0
    for r in range(rho%g,h,g):
        col,c=rr[r]
        vec=col[:] if vec is None else [x^y for x,y in zip(vec,col)]
        val^=c
    return (not any(vec)), val

print("== (G1) the root certificate's closed form, checked against the direct class sum ==")
for h in (16,32,64):
    hab=habitat(h); bad=0; fires=0
    for Mm in hab:
        S=list(Mm['S']); m,N,K,deg,Q1,tot=data(h,S)
        assert all(v%2==0 for v in N) and tot==comb(m,3)
        rr=rows_of(h,N,K,deg)
        ker,val=klass(h,rr,1,0)
        pred_ker = (comb(m-1,2)%2==0)
        pred_val = ((comb(m,3)//2)+Q1)&1
        if (ker,val)!=(pred_ker,pred_val): bad+=1
        if ker and val: fires+=1
    print(f"  h={h:3d}: closed form matches on {len(hab)-bad}/{len(hab)};  root kill fires on {fires}/{len(hab)}")

print("== (G2) the certificate-scale law:  g0 = 1 if t = a+1, else 2^t ==")
for h in (16,32,64):
    hab=habitat(h); bad=[]; ok=0
    for Mm in hab:
        S=list(Mm['S']); a=Mm['a']; beta=Mm['beta']; p,pp=Mm['P']
        m,N,K,deg,Q1,tot=data(h,S); rr=rows_of(h,N,K,deg)
        d=pp-p; t=(d&-d).bit_length()-1
        best=None; gg=1
        while gg<=h and best is None:
            for rho in range(gg):
                k3,v3=klass(h,rr,gg,rho)
                if k3 and v3==1: best=(gg,rho); break
            gg*=2
        pred = 1 if (t==a+1 or Mm['degen']) else (1<<t)
        if best[0]==pred: ok+=1
        else: bad.append((a,t,Mm['degen'],best,pred))
    print(f"  h={h:3d}: scale law holds {ok}/{len(hab)}"+(f"; exceptions {bad[:5]}" if bad else ""))

print("== (G3) at the coarsest scale g0 > 1: the certifier positions vs R625's window rho = 3beta (mod 2^a) ==")
for h in (16,32,64):
    hab=habitat(h); agg=Counter()
    for Mm in hab:
        S=list(Mm['S']); a=Mm['a']; beta=Mm['beta']; p,pp=Mm['P']
        if Mm['degen']: continue
        d=pp-p; t=(d&-d).bit_length()-1
        if t==a+1: continue
        g0=1<<t
        m,N,K,deg,Q1,tot=data(h,S); rr=rows_of(h,N,K,deg)
        kers=[rho for rho in range(g0) if klass(h,rr,g0,rho)[0]]
        cert=[rho for rho in range(g0) if klass(h,rr,g0,rho)==(True,1)]
        inwin_k=all((r-3*beta)%(1<<a)==0 for r in kers)
        inwin_c=all((r-3*beta)%(1<<a)==0 for r in cert)
        agg[(len(kers),len(cert),inwin_k,inwin_c)]+=1
    print(f"  h={h:3d}: (#kernel classes, #certifiers, kernels in window 3beta mod 2^a, certifiers in window) -> {dict(agg)}")

print("== (G4) the DEEP quotient's depth  ord_{y=1}(Etilde_3) - h,  vs (a, t) ==")
def ord_at_1(S,h):
    d={}
    for T in combinations(S,3):
        s=sum(T); d[s]=d.get(s,0)+1
    c=[0]*(3*h)
    for e,v in d.items(): c[e]^=v&1
    o=0
    while any(c):
        if sum(c)%2: return o
        b=[0]*len(c)
        for i in range(len(c)-2,-1,-1): b[i]=c[i+1]^b[i+1]
        c=b; o+=1
    return None
for h in (16,32,64):
    tab=defaultdict(Counter)
    for Mm in habitat(h):
        a=Mm['a']; p,pp=Mm['P']; t=((pp-p)&-(pp-p)).bit_length()-1
        o=ord_at_1(list(Mm['S']),h)
        tab[(a,t)][(o-h) if o is not None else None]+=1
    print(f"  h={h:3d}: (a,t) -> excess order: "+"; ".join(f"({a},{t}):{dict(v)}" for (a,t),v in sorted(tab.items())))
