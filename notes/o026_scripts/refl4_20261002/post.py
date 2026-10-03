import sys, glob
from collections import Counter
def load(out):
    hd=open(out).read().split(); n,M,q,g,k0,dfix,mid=map(int,hd[:7]); rep=list(map(int,hd[7:]))
    N=n//2; D=N-M; npr=n//M; mp=npr//2-1
    z=[pow(g,a,q) for a in range(n)]; x=z[M//2]; zj=pow(x,mp,q); kap=z[k0%n]
    lam=pow(pow(kap,N,q)*pow(x,mp,q)%q,q-2,q)
    def word(gm):
        r=[]
        for a in range(n):
            w=pow(z[a],M,q); chi=pow(z[a],N,q)
            if gm is None: s=(pow(w,mp,q)+zj)%q
            else: s=(sum(pow(x,i,q)*pow(w,mp-i,q) for i in range(mp+1))+gm*(pow(w,mp,q)+zj))%q
            r.append(chi*s%q)
        return r
    res={}  # (gamma, coeffs) -> E ; plus per-set info
    sets=[]; multi=0
    for fn in glob.glob(out+".*"):
        for ln in open(fn):
            t=ln.split(); mask=int(t[0],16)
            if t[1]=='1' or len(t)<3: multi+=1; sets.append((mask,None)); continue
            u=list(map(int,t[2:])); last=u[dfix+1]
            if last==0: gm=None; sc=pow(u[dfix],q-2,q) if u[dfix] else None
            else: sc=pow(last,q-2,q); gm=u[dfix]*sc%q
            if sc is None: sets.append((mask,'deg')); continue
            c=[0]*(D+1)
            for k in range(D//2):
                c[k]=(c[k]+u[k]*sc)%q; c[D-k]=(c[D-k]+u[k]*sc%q*lam%q*pow(kap,k,q))%q
            if mid: c[D//2]=u[D//2]*sc%q
            key=(gm,tuple(c))
            if key not in res:
                r=word(gm); E=frozenset(a for a in range(n) if sum(cc*pow(z[a],i,q) for i,cc in enumerate(c))%q!=r[a]); res[key]=E
            E=res[key]; S=set()
            for i in range(len(rep)):
                if not mask>>i&1: S.add(rep[i]); S.add((k0-rep[i])%n)
            # mask = agreement pairs; S = complement
            assert E<=S,(mask,sorted(E),sorted(S))
            sets.append((mask,key))
    return dict(n=n,M=M,q=q,k0=k0,N=N,D=D),res,sets,multi
def defect(E,n,P):
    E=set(E); full=set()
    for a in E:
        if all((a+t*(n//P))%n in E for t in range(P)): full.add(a)
    return len(E-full)
if __name__=="__main__":
    info,res,sets,multi=load(sys.argv[1]); n,M=info['n'],info['M']
    print(info,"hit sets",len(sets),"multi",multi,"distinct (gamma,c)",len(res))
    shapes=Counter()
    for (gm,c),E in res.items():
        even=all(c[i]==0 for i in range(1,len(c),2)); zero=all(v==0 for v in c)
        shapes[(len(E),'even' if even else 'NOT-EVEN','inf' if gm is None else 'fin',defect(E,n,M),defect(E,n,M//2),defect(E,n,2))]+=1
        if not even and len(sys.argv)>2: print("  non-even: gamma",gm,"E",sorted(E))
    for k,v in sorted(shapes.items()): print("  (|E|, parity, gamma, defect_M, defect_M/2, defect_2) =",k,":",v)
