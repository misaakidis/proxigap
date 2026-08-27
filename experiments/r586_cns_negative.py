# R586: complex-base / CNS check (run pre-round, recorded in R586 note).
# Question: is the uniformiser q = 1-zeta (|N(q)|=2, digits {0,1}) a canonical number
# system base for ZZ[zeta_{2^k}]?  Tests all 2h associates beta = +-zeta^a (1-zeta).
# RESULT: n=4 (ZZ[i]): four associates are CNS, 80/80 terminate -- the classical
# Knuth/Penney twindragon bases.  n=8 and n=16: best 0/80 -- NO associate is a CNS.
# Structural reading: |N(beta)| = 2 digits cannot cover h expanding conjugate directions;
# only degree 2 (n=4) balances the budget.  See R586 section on the complex-base record.
import random
# base beta = s * zeta^a * (1-zeta).  Dividing by beta = divide by (1-zeta), then multiply by
# s*zeta^{-a}  (s = +-1).  divq is closed form.
def make(h):
    def mulz(a,k):
        b=a[:]
        for _ in range(k%(2*h)):
            c=[0]*h
            for i in range(h-1): c[i+1]=b[i]
            c[0]-=b[h-1]
            b=c
        return b
    def divq(a):
        S=sum(a[1:])
        if (a[0]-S)%2: return None
        b0=(a[0]-S)//2; b=[b0]*h; acc=b0
        for i in range(1,h):
            acc+=a[i]; b[i]=acc
        return b
    return mulz,divq
for h in [2,4,8]:
    mulz,divq=make(h); rng=random.Random(3); res=[]
    for s in (1,-1):
        for a in range(2*h):
            ok=0; tot=80
            for _ in range(tot):
                v=[rng.randint(-15,15) for _ in range(h)]
                st=0
                while any(v):
                    d=sum(v)%2
                    v=v[:]; v[0]-=d
                    w=divq(v)
                    if w is None: st=-1; break
                    w=mulz(w,(2*h-a)%(2*h))
                    if s<0: w=[-x for x in w]
                    v=w; st+=1
                    if st>1500: st=-1; break
                if st>=0: ok+=1
            res.append(((s,a),ok,tot))
    res.sort(key=lambda r:-r[1])
    print("h=%d (n=%2d): best bases (sign, zeta^a)(1-zeta) -> terminated/%d : %s"
          %(h,2*h,res[0][2],[(k,v) for k,v,_ in res[:5]]))
