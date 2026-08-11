import math, cmath
def order(g,p):
    o=1;x=g%p
    while x!=1: x=(x*g)%p;o+=1
    return o
# the s-family: r(s) = (alpha_s - beta_s)/(alpha_s + beta_s), alpha_s=int_out |f|^s, beta_s=int_in |f|^s
def ab(s,n=400000):
    A=B=0.0
    for i in range(n):
        x=(i+0.5)/n
        v=1+2*math.cos(2*math.pi*x)
        w=abs(v)**s
        if 1/3<x<2/3: B+=w
        else: A+=w
    return A/n,B/n
print("the s-family: independence saving per coordinate is r(s) = (a_s-b_s)/(a_s+b_s)")
for s in [0,0.5,1,1.5,2,3,5,10]:
    a,b=ab(s)
    print(f"  s={s:5.1f}:  alpha_s={a:9.4f}  beta_s={b:8.4f}   r(s)={(a-b)/(a+b):.5f}   -log2 r = {-math.log2((a-b)/(a+b)):6.3f} bits/coord")
print("  r(0)=1/3 (measures), r(1)=1/C=0.6964 (the wall), r(s)->1 as s->inf == the RIGID CORE\n")

print("Z(t) = sum_c eps(c)|sigma_c|^{it} : |G| UNIMODULAR terms. sqrt-cancellation?")
u=16;m=8
print(f"{'p':>7} {'|G|':>5} {'sqrt|G|':>8} " + " ".join(f"|Z({t})|".rjust(9) for t in [0,0.5,1,2,4]))
for p in [3889,9377,20161,28001]:
    if any(p%d==0 for d in range(3,int(p**.5)+1,2)) or (p-1)%u: continue
    om=next(c for c in range(2,p) if order(c,p)==u)
    pw=[pow(om,j,p) for j in range(m)]
    seen=set(); L=[]
    for c in range(1,p):
        if c in seen: continue
        seen|={(c*pow(om,k,p))%p for k in range(u)}
        s=1.0
        for j in range(m): s*=1+2*math.cos(2*math.pi*((c*pw[j])%p)/p)
        L.append(s)
    nG=len(L); row=[]
    for t in [0,0.5,1,2,4]:
        Z=sum(cmath.exp(1j*t*math.log(abs(v)))*(1 if v>0 else -1) for v in L)
        row.append(abs(Z))
    print(f"{p:>7} {nG:>5} {math.sqrt(nG):>8.1f} " + " ".join(f"{r:9.1f}" for r in row))
print("\n(ratios |Z(t)|/sqrt|G| -- square-root cancellation would keep these O(1))")
