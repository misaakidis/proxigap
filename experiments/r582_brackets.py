import itertools, cmath
def ej(coefs, Zf, j):
    pts=[coefs[i]*Zf(i) for i in range(len(coefs))]
    s=0
    for C in itertools.combinations(pts,j):
        p=1
        for v in C: p*=v
        s+=p
    return s
for h in [4,8,16]:
    n=2*h; Z=lambda a: cmath.exp(2j*cmath.pi*(a%n)/n); Zh=lambda a: cmath.exp(2j*cmath.pi*(a%h)/h)
    b1=b2=both=tot=0
    for eps in itertools.product([1,-1],repeat=h):
        tot+=1
        ea=[eps[2*d] for d in range(h//2)]; eb=[eps[2*d+1] for d in range(h//2)]
        A1,A2,A3=ej(ea,Zh,1),ej(ea,Zh,2),ej(ea,Zh,3)
        B1,B2,B3=ej(eb,Zh,1),ej(eb,Zh,2),ej(eb,Zh,3)
        br1=A3+Zh(1)*A1*B2          # the "1" bracket
        br2=A2*B1+Zh(1)*B3          # the "zeta" bracket
        if abs(br1)<1e-9: b1+=1
        if abs(br2)<1e-9: b2+=1
        if abs(br1)<1e-9 and abs(br2)<1e-9: both+=1
    print("h=%2d : %5d words | bracket1 = 0 in %4d | bracket2 = 0 in %4d | BOTH in %d"%(h,tot,b1,b2,both))
print("\n  (halves of length < 3 force e_3(A)=e_3(B)=0, so the brackets become pure PRODUCTS)")
