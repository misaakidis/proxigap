#!/usr/bin/env python3
"""
Part 2 of the incomplete-splitting probe.

(D) Direct heights check: for the f=4 (p=3) block-free collision differences delta,
    verify v_p( Res(f_delta, (X^n-1)/(X-1)) ) >= |Ubar|  (the closure-size divisibility).
    This confirms the mechanism p^{|Ubar|} | R'  used in the delineation, at f>=3.

(E) Death-threshold scan n=16, matched (m,w)=(8,3): smallest prime p (in the right
    residue class for each f) at which block-free same-fibre pairs vanish.
      f=1 : p = 1 mod 16
      f=4 : ord_16(p) = 4  (p = 3,5,11,13 mod 16)
    Fields F_{p^4} built as F_p[x]/(h), h a degree-4 irreducible factor of x^8+1 mod p
    (roots are primitive 16th roots). Confirms the phase shift with f (with the honest
    caveat that codomain size p^{fw} also grows with f: null and heights share the 1/(f*gamma)
    scaling, so numerics confirm the shift, the THEOREM makes it worst-case-unconditional).
"""
import itertools
from math import comb, log2
from sympy import Poly, symbols, resultant, GF, factor_list
from sympy.abc import X

def closure(n, p, U):
    Ub=set(); st=list(U)
    while st:
        j=st.pop()%n
        if j in Ub: continue
        Ub.add(j); st.append((p*j)%n)
    return Ub

def ord_mod(p, mod):
    if mod<=1: return 1
    x=p%mod; o=1; cur=x
    while cur!=1:
        cur=(cur*x)%mod; o+=1
        if o>mod: return None
    return o

# ---------------------------------------------------------------------------
# (D) heights divisibility check on the f=4 (p=3) collisions, F_81
# ---------------------------------------------------------------------------
# rebuild the F_81 census minimally to get delta's (reuse construction)
P=3; DEG=4; Qf=81
def poly_to_int(c):
    return sum((a%P)*(P**i) for i,a in enumerate(c))
def int_to_poly(v):
    c=[]
    for _ in range(DEG):
        c.append(v%P); v//=P
    return c
def pmul(a,b,g):
    res=[0]*(2*DEG)
    for i in range(DEG):
        if a[i]:
            for j in range(DEG):
                res[i+j]=(res[i+j]+a[i]*b[j])%P
    for k in range(2*DEG-1,DEG-1,-1):
        if res[k]:
            f=res[k]
            for j in range(DEG+1):
                res[k-DEG+j]=(res[k-DEG+j]-f*g[j])%P
    return res[:DEG]
from itertools import product
G=None
for coeffs in product(range(P),repeat=DEG):
    g=list(coeffs)+[1]
    if g[0]==0: continue
    cur=[1,0,0,0]; xx=[0,1,0,0]; order=None
    for e in range(1,Qf):
        cur=pmul(cur,xx,g)
        if cur==[1,0,0,0]:
            order=e; break
    if order==80: G=g; break
antilog=[None]*(Qf-1); logt={}
cur=[1,0,0,0]; tp=[0,1,0,0]
for e in range(Qf-1):
    antilog[e]=poly_to_int(cur); logt[poly_to_int(cur)]=e
    cur=pmul(cur,tp,G)
def fpw(a,k):
    if k==0: return 1
    if a==0: return 0
    return antilog[(logt[a]*k)%(Qf-1)]
def fadd(a,b):
    ca,cb=int_to_poly(a),int_to_poly(b)
    return poly_to_int([(ca[i]+cb[i])%P for i in range(DEG)])
gen16=antilog[5]
import functools
n=16
def Ew(S,w):
    return tuple(functools.reduce(lambda a,i: fadd(a,fpw(gen16,(i*j)%16)),S,0) for j in range(1,w+1))

def integer_resultant_check(delta, p, Ubar):
    # f_delta(X)=sum delta_i X^i ; R' = Res(f_delta, (X^16-1)/(X-1)) integer.
    fd=Poly(list(reversed([delta[i] for i in range(16)])), X)  # high..low
    cyc=Poly([1]*16, X)   # (X^16-1)/(X-1) = X^15+...+1
    R=int(resultant(fd, cyc))
    if R==0: return None
    vp=0; RR=abs(R)
    while RR% p==0:
        RR//=p; vp+=1
    return R, vp

print("[D] heights divisibility on f=4 (p=3) block-free collisions: check v_3(R') >= |Ubar|")
m=6
for w in [3,4]:
    d0=1
    while d0<=w: d0*=2
    B=n//d0
    Ubar=closure(16,3,range(1,w+1)); U=len(Ubar)
    sig={}
    for S in itertools.combinations(range(16),m):
        sig.setdefault(Ew(S,w),[]).append(S)
    checked=0; ok=0; minslack=None; sample=[]
    for key,grp in sig.items():
        if len(grp)<2: continue
        for a in range(len(grp)):
            for b in range(a+1,len(grp)):
                A=set(grp[a]); Bs=set(grp[b])
                # block-free filter on both
                def bfree(Sset):
                    for r in range(B):
                        if set((r+B*t)%16 for t in range(d0))<=Sset: return False
                    return True
                if not (bfree(A) and bfree(Bs)): continue
                delta=[0]*16
                for i in A-Bs: delta[i]=1
                for i in Bs-A: delta[i]=-1
                res=integer_resultant_check(delta,3,Ubar)
                if res is None: continue  # R'=0 => cyclotomic factor (not block-free-consistent)
                R,vp=res
                checked+=1
                if vp>=U: ok+=1
                slack=vp-U
                if minslack is None or slack<minslack: minslack=slack
                if len(sample)<3: sample.append((vp,U,slack))
    print(f"  w={w} |Ubar|={U} (closure={sorted(Ubar)}): block-free pairs checked={checked}, "
          f"v_3(R')>=|Ubar| holds for {ok}/{checked}; min(v_3 - |Ubar|)={minslack}; samples(v3,|Ubar|,slack)={sample}")

# ---------------------------------------------------------------------------
# (E) death-threshold scan, matched (m,w)=(8,3), n=16
# ---------------------------------------------------------------------------
def build_field_16th_root(p, f):
    """Return (pw) where pw[e] = coeff-tuple (len f) of zeta^e in F_p[x]/(h), zeta a
       primitive 16th root, h deg-f irreducible factor of x^8+1 mod p."""
    if f==1:
        # zeta in F_p: order-16 element
        g0=None
        for a in range(2,p):
            if pow(a,16,p)==1 and pow(a,8,p)!=1:
                g0=a; break
        return [ (pow(g0,e,p),) for e in range(16) ], 1
    # f>=2: factor x^8+1 mod p, take a degree-f irreducible factor
    fl=Poly(X**8+1, X, modulus=p).factor_list()
    h=None
    for fac,mult in fl[1]:
        if fac.degree()==f:
            h=fac; break
    if h is None: return None,None
    hc=[int(c)%p for c in h.all_coeffs()]  # high..low, monic deg f
    # represent zeta^e as poly of degree <f, coeff list low..high length f
    # x^e mod h via repeated mult by x
    def reduce_polymul_x(coeffs):
        # coeffs low..high length f ; multiply by x -> shift up, reduce if degree f
        new=[0]+coeffs[:]           # now length f+1, index = degree
        if len(new)==f+1 and new[f]!=0:
            lead=new[f]
            # subtract lead * h : h monic high..low -> h_low..high
            hlow=list(reversed(hc)) # low..high, length f+1, hlow[f]=1
            for i in range(f+1):
                new[i]=(new[i]-lead*hlow[i])%p
            new=new[:f]
        else:
            new=new[:f]
        return new
    pw=[]
    cur=[0]*f; cur[0]=1  # zeta^0=1
    for e in range(16):
        pw.append(tuple(cur))
        cur=reduce_polymul_x(cur)
    return pw, f

def death_scan(f, primes, m=8, w=3):
    d0=4; B=4
    res=[]
    for p in primes:
        pw,ff=build_field_16th_root(p,f)
        if pw is None: continue
        sig={}
        for S in itertools.combinations(range(16),m):
            key=tuple(
                tuple(sum(pw[(i*j)%16][c] for i in S)%p for c in range(len(pw[0])))
                for j in range(1,w+1))
            sig.setdefault(key,[]).append(S)
        bf=0
        for key,grp in sig.items():
            if len(grp)<2: continue
            for a in range(len(grp)):
                for b in range(a+1,len(grp)):
                    def bfree(S):
                        Sset=set(S)
                        for r in range(B):
                            if set((r+B*t)%16 for t in range(d0))<=Sset: return False
                        return True
                    if bfree(grp[a]) and bfree(grp[b]): bf+=1
        res.append((p,bf))
    return res

# primes
f1_primes=[17,97,113,193,241,257,337,353,401,433,449,577,641,673,769,881,929,977]
def is_prime(x):
    if x<2: return False
    i=2
    while i*i<=x:
        if x%i==0: return False
        i+=1
    return True
f4_primes=[q for q in range(3,1000) if is_prime(q) and ord_mod(q,16)==4]

print("\n[E] death scan (m,w)=(8,3), n=16. codomain size = p^{f*w}; report first p with bf_pairs=0.")
r1=death_scan(1,f1_primes)
print("  f=1 (q=p):   (p, bf_pairs):", r1)
d1=next((p for p,bf in r1 if bf==0), None)
r4=death_scan(4,f4_primes[:14])
print("  f=4 (q=p^4): (p, bf_pairs):", r4)
d4=next((p for p,bf in r4 if bf==0), None)
print(f"  --> block-free gas death: f=1 at p={d1} (log2 p={log2(d1):.1f} if not None), "
      f"f=4 at p={d4} (log2 p={log2(d4):.1f})")
print("  heights thresholds (k~2m=16): f=1: (2/gamma)(1+.5log2 k), gamma=3/16=0.1875 ->",
      f"{(2/0.1875)*(1+0.5*4):.0f} bits;  f=4 shifts by ~ 1/(f) factor in |Ubar|.")
