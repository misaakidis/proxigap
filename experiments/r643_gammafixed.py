# R643 -- THE MECHANISM: sporadic = Gamma-fixed origin.
#
#  (1) [P] For Gamma-invariant g (support a union of <3>-orbits): D(g) = g(1+g^2), and
#      g is a defect-eigenvector IFF |supp(g)| is EVEN: odd size makes 1+g^2 a non-unit
#      (v(D) > v(g), never eigen [P]); even size makes it an invariant unit, monomial mod
#      Ann(g) (the invariant sector is deep).  Verified exhaustively: 15/15 even unions at
#      conductor 8, 63/63 at conductor 16 (and 0 eigen among the odd-size ones).
#  (2) [P] THE NORM ORIGIN: at conductor 8 -- the unique level where sig3 is an involution
#      (ord(3 mod 2^k) = 2^{k-2}, = 2 iff k = 3) -- the norm q = w*sig3(w) = 1+x+x^3+x^4
#      (support {0}u{1,3}u{4}, the minimal mixed orbit union) satisfies D(q) = x^4 q via
#      q*(1 + q^2 + x^4) = q*Ev = 0  (v(q) = 2, v(Ev) = 6, 2+6 >= 8).
#  (3) [P] THE ASSEMBLY: Y = evens u oddlift(q) at conductor 16 has e2(Y) = 0 and
#      D(f_Y) = x^10 f_Y -- the eigenset tower's base is the norm, dressed by one comb level.
#      Birth chain: involution at 8 -> first eigenset at 16 -> first both-proper collision
#      at 32: the census timeline is ord(3)-numerology, not accident.
#  (4) The kill mechanism (direction): the lifts pretend 3^2 = 1 persists; 3^2 - 1 = 8, and
#      its Fermat-quotient digit is what the mod-4 (second Witt coordinate) layer reads --
#      invariance mod 2 cannot lift, quantified by v(tau^d - 1) = 2^{v2(d)}.
#
#  Run: python3 r643_gammafixed.py
from itertools import combinations

def rot(a,k,H):
    k%=H
    return ((a<<k)|(a>>(H-k)))&((1<<H)-1) if k else a
def mul(a,b,H):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=rot(b,i,H)
    return o
def sig3(a,H):
    o=0
    for i in range(H):
        if (a>>i)&1: o^=1<<((3*i)%H)
    return o
def e2m(S,H):
    e=0
    for x,y in combinations(S,2): e^=1<<((x+y)%H)
    return e
def sup(f,H): return [s for s in range(H) if (f>>s)&1]
def D(f,H): return sig3(f,H)^mul(mul(f,f,H),f,H)

def orbits(H):
    seen=set(); out=[]
    for s in range(H):
        if s in seen: continue
        o=set(); t=s
        while t not in o: o.add(t); t=(3*t)%H
        seen|=o; out.append(sorted(o))
    return out

for m in (8,16):
    obs=orbits(m); n=len(obs); good=0; tot=0
    for mask in range(1,1<<n):
        g=0
        for i in range(n):
            if (mask>>i)&1:
                for s in obs[i]: g^=1<<s
        assert sig3(g,m)==g
        tot+=1
        eig=any(D(g,m)==rot(g,e,m) for e in range(m))
        assert eig==(bin(g).count('1')%2==0), (m, sup(g,m))
        if eig: good+=1
    print(f"(1) conductor {m}: invariant unions eigen: {good}/{tot} -- exactly the even-size ones (asserted)")

m=8; w=0b11
q=mul(w,sig3(w,m),m)
assert sup(q,m)==[0,1,3,4] and sig3(q,m)==q and D(q,m)==rot(q,4,m)
assert mul(q,1^mul(q,q,m)^rot(1,4,m),m)==0
print("(2) q = w*sig3(w): invariant, D(q) = x^4 q, q(1+q^2+x^4) = 0: OK")

M=16
Y=sorted([2*s for s in range(8)]+[(2*s+1)%16 for s in sup(q,8)])
fY=0
for s in Y: fY^=1<<s
assert e2m(Y,M)==0 and D(fY,M)==rot(fY,10,M)
print("(3) assembly Y = evens u oddlift(q): e2 = 0, D = x^10: OK")
print("(4) ord(3) mod 2^k:", {2**k: next(t for t in range(1,80) if pow(3,t,2**k)==1) for k in (3,4,5,6)})
