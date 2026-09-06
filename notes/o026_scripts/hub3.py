# Layer-3 (6-twists) structural census of ideal pencils at conductor 32 via the mu-curve: forced <=> prod mu(x) in Gamma.
# q = B_F for a 5-hub F (roots z,z' of q; s = sqrt z may need a quadratic extension -> work with q directly: forced <=> A_c - y B_c = 0 mod q for some y <=> det[A_c mod q, B_c mod q] = 0)
import itertools, random, sympy
p=sympy.nextprime(random.randrange(2**40,2**41))
while (p-1)%32: p=sympy.nextprime(p)
g=pow(random.randrange(2,p-1),(p-1)//32,p)
while pow(g,16,p)==1: g=pow(random.randrange(2,p-1),(p-1)//32,p)
mu32=[pow(g,a,p) for a in range(32)]; inv=lambda x: pow(x,p-2,p)
def pmul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]=(c[i+j]+x*y)%p
    return c
def loc(pts):
    f=[1]
    for x in pts: f=pmul(f,[(-x)%p,1])
    return f
def pmod(f,q):
    f=f[:]
    while len(f)>=len(q):
        c=f[-1]
        if c:
            for i in range(len(q)): f[len(f)-len(q)+i]=(f[len(f)-len(q)+i]-c*q[i])%p
        f.pop()
    return f+[0]*(2-len(f))
def forced(c,q):
    C=loc([mu32[a] for a in c]); A=C[0::2]; B=C[1::2]; Am=pmod(A,q); Bm=pmod(B,q)
    return (Am[0]*Bm[1]-Am[1]*Bm[0])%p==0
pf=lambda c: all((a+16)%32 not in c for a in c)
tw4=[c for c in itertools.combinations(range(32),4) if pf(c)]
tw6=[c for c in itertools.combinations(range(32),6) if pf(c)]
tw8=[c for c in itertools.combinations(range(32),8) if pf(c)]
print("twists: 4:%d 6:%d 8:%d"%(len(tw4),len(tw6),len(tw8)))
def census(q,label):
    n4=[c for c in tw4 if forced(c,q)]; n6=[c for c in tw6 if forced(c,q)]
    n8=sum(forced(c,q) for c in random.sample(tw8,200000))
    print("%s: forced 4-twists %d, 6-twists %d, 8-twists (sample 200k of %d) %d"%(label,len(n4),len(n6),len(tw8),n8))
    return n4,n6
F=[0,1,2,5,9]; BF=loc([mu32[a] for a in F])[1::2]; BF=[x*inv(BF[-1])%p for x in BF]
n4,n6=census(BF,"5-hub q=B_F")
sups=set(tuple(sorted(F+[x])) for x in range(32) if x not in F and (x+16)%32 not in F)
print("   6-twists forced = supersets of F? %s (extra: %d)"%(set(n6)==sups, len(set(n6)-sups)))
# 7-hub: find a 7-set whose cubic B_F has a root in F_p
found=None
for F7 in itertools.combinations(range(32),7):
    if not pf(F7): continue
    B7=loc([mu32[a] for a in F7])[1::2]; B7=[x*inv(B7[-1])%p for x in B7]
    # roots of monic cubic over F_p via sympy
    Y=sympy.symbols('Y'); poly=sympy.Poly(sum(sympy.Integer(int(B7[i]))*Y**i for i in range(4)),Y,modulus=p)
    rts=[int(r)%p for r in sympy.polys.galoistools.gf_roots(list(map(int,poly.all_coeffs())),p,sympy.polys.domains.ZZ)] if False else None
    fac=sympy.factor_list(poly.as_expr(),modulus=p)
    lin=[f for f,_ in fac[1] if sympy.Poly(f,Y).degree()==1]
    if lin:
        rho=(-sympy.Poly(lin[0],Y,modulus=p).all_coeffs()[1])%p if True else 0
        found=(F7,B7,int(rho)); break
if found:
    F7,B7,rho=found
    # q = B7/(Y-rho)
    q=[0,0,1]; 
    # synthetic division
    b=B7[:]; qq=[0]*3; r=0; coeffs=b[::-1]; out=[]; acc=0
    for cf in coeffs:
        acc=(acc*rho+cf)%p; out.append(acc)
    q=out[:-1][::-1]  # quotient coefficients low..high
    assert out[-1]==0
    n4,n6=census(q,"7-hub F=%s q=B_F/(Y-rho)"%(F7,))
    subs=set(tuple(sorted(set(F7)-{x})) for x in F7)
    print("   6-twists forced ⊇ 7 sub-twists? %s ; forced 6-twists total %d ; extra beyond sub-twists %d"%(subs<=set(n6),len(n6),len(set(n6)-subs)))
else: print("no 7-set with rational root found")
# random quadratic
q=[random.randrange(p),random.randrange(p),1]; census(q,"random q")
# beta=0 quadratic through a twist: q = A_c - y B_c for a 4-twist c with y chosen so beta=0? skip
