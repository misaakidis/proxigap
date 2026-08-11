import math
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
u=16;m=8
C=1+2*(math.sqrt(3)/math.pi-1/3)
print("Is a parity-flipping, magnitude-preserving involution possible?")
print("Test A: optimal (sorted) matching cost between even-nu and odd-nu |sigma| lists.")
print("Test B: parity bias within magnitude bins (if ~0 in every bin, cancellation is LOCAL).\n")
for p in [3889,9377,20161]:
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); ev=[]; od=[]; allv=[]
    for t in range(1,p):
        if t in seen: continue
        seen|={(t*pow(om,k,p))%p for k in range(u)}
        s=1.0; nu=0
        for j in range(m):
            x=((t*pw[j])%p)/p
            s*=1+2*math.cos(2*math.pi*x)
            if 1/3<x<2/3: nu+=1
        (ev if nu%2==0 else od).append(abs(s))
        allv.append((abs(s),nu%2))
    Tr=sum(ev)-sum(od); nG=len(ev)+len(od)
    ev.sort(reverse=True); od.sort(reverse=True)
    k=min(len(ev),len(od))
    cost=sum(abs(ev[i]-od[i]) for i in range(k))+sum(ev[k:])+sum(od[k:])
    tot=sum(ev)+sum(od)
    print(f"p={p:>6}: |G|={nG:>5} (#even={len(ev)} #odd={len(od)}, diff={len(ev)-len(od)})  Tr={Tr:9.1f}")
    print(f"   sum|sigma|={tot:11.1f} (= |G|C^m pred {nG*C**m:11.1f})   sorted-matching cost={cost:9.1f}   cost/|Tr|={cost/abs(Tr):7.2f}   cost/sum|sigma|={cost/tot:.4f}")
    # Test B: parity bias per magnitude decile
    allv.sort()
    nb=6; bs=len(allv)//nb
    biases=[]
    for b in range(nb):
        chunk=allv[b*bs:(b+1)*bs] if b<nb-1 else allv[b*bs:]
        e=sum(1 for _,q in chunk if q==0); o=len(chunk)-e
        biases.append((e-o)/len(chunk))
    print(f"   parity bias by |sigma| sextile (low->high): {[f'{x:+.3f}' for x in biases]}")
