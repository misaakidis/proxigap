import itertools, cmath, random
# HORIZON word eps on mu_n : z_c = eps_c zeta^c, c<h.  Split by parity of c:
#   x = A + zeta*B  with A,B the horizon traces one level down (on mu_h)
# and  F(t) = F_A(t) * F_B(zeta t)
def test(h, trials=200):
    n=2*h; Z=lambda a: cmath.exp(2j*cmath.pi*(a%n)/n); Zh=lambda a: cmath.exp(2j*cmath.pi*(a%h)/h)
    rng=random.Random(0); bad=0
    for _ in range(trials):
        eps=[rng.choice([1,-1]) for _ in range(h)]
        ea=[eps[2*d] for d in range(h//2)]; eb=[eps[2*d+1] for d in range(h//2)]
        def ej(coefs, Zf, j):
            pts=[coefs[i]*Zf(i) for i in range(len(coefs))]
            s=0
            for C in itertools.combinations(pts,j):
                p=1
                for v in C: p*=v
                s+=p
            return s
        U=[eps[c]*Z(c) for c in range(h)]
        def EJ(j):
            s=0
            for C in itertools.combinations(U,j):
                p=1
                for v in C: p*=v
                s+=p
            return s
        # rung 1 : x = A + zeta B
        A1=ej(ea,Zh,1); B1=ej(eb,Zh,1)
        if abs(EJ(1)-(A1+Z(1)*B1))>1e-8: bad+=1
        # rung 2 : even part e2(A)+zeta_h e2(B) ; odd part e1(A)e1(B)
        A2=ej(ea,Zh,2); B2=ej(eb,Zh,2)
        if abs(EJ(2)-((A2+Zh(1)*B2)+Z(1)*(A1*B1)))>1e-8: bad+=1
        # rung 3 : even  e3(A)+zeta_h e1(A) e2(B) ; odd  e2(A)e1(B)+zeta_h e3(B)
        A3=ej(ea,Zh,3); B3=ej(eb,Zh,3)
        pred=(A3+Zh(1)*A1*B2) + Z(1)*(A2*B1+Zh(1)*B3)
        if abs(EJ(3)-pred)>1e-8: bad+=1
    return bad
for h in [4,8,16]:
    print("h=%2d : mismatches in the three split identities: %d"%(h,test(h)))
print("""
  rung1:  e1(U) = e1(A) + zeta*e1(B)
  rung2:  e2(U) = [e2(A) + zeta_h e2(B)]  + zeta*[e1(A) e1(B)]
  rung3:  e3(U) = [e3(A) + zeta_h e1(A)e2(B)] + zeta*[e2(A)e1(B) + zeta_h e3(B)]
  and {1, zeta} is a basis over Z[zeta_h], so each bracket must vanish separately.""")
