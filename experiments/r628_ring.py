# R628 §A -- ring identities behind the "universal node equation", verified.
#   R = F2[x]/(x^h - 1) = F2[w]/(w^h),  w = x+1  (h = 2^kappa: chain ring, residue field F2)
# (1) SOCLE IDENTITY:  Z := 1+x+...+x^{h-1} = w^{h-1}   -- the "deep-line defect" lambda*Z
#     is not a separate object: it is the TOP DIGIT of the filtration.
# (2) sigma_3(w) = w*tau, tau = 1+x+x^2  (a unit); tau - 1 = x*w.
# (3) COLLISION EQUATION in carry form: e3(S) = 0  <=>  sigma_3(f) = f*K,  K = f^2 + e2(S).
# (4) SELECTOR (division-free) FORM: with f = w^v u, u a unit,
#         u * kappa_2(f) = tau^v * sigma_3(u)   in R/w^{h-v}.
# (5) DIGIT LAW: v(tau^d - 1) = 2^{v2(d)} = lowbit(d).
from itertools import combinations
import random

def mul(a,b,h):
    out=[0]*h
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: out[(i+j)%h]^=1
    return out
def add(a,b): return [x^y for x,y in zip(a,b)]
def one(h): a=[0]*h; a[0]=1; return a
def X(h,k=1): a=[0]*h; a[k%h]=1; return a
def w_poly(h): a=[0]*h; a[0]=1; a[1%h]=1; return a          # w = 1 + x
def powp(a,n,h):
    r=one(h)
    for _ in range(n): r=mul(r,a,h)
    return r
def sigma(a,c,h):
    out=[0]*h
    for i,x in enumerate(a):
        if x: out[(c*i)%h]^=1
    return out
def val(a,h):
    """w-adic valuation: order of vanishing at x=1 of the poly, computed by repeated division by (1+x)."""
    if not any(a): return h                                  # 0 has valuation >= h (we cap at h)
    c=a[:]; v=0
    while v<h:
        if sum(c)%2: return v
        # divide by (1+x) in F2[x]/(x^h-1): c = (1+x)*b with b_0 chosen so the cyclic division closes.
        # (1+x)b = c  =>  b_i + b_{i-1} = c_i.  Take b_{h-1}=0, then b_i = c_{i+1} + b_{i+1} descending.
        b=[0]*h
        for i in range(h-2,-1,-1): b[i]=c[i+1]^b[i+1]
        c=b; v+=1
    return h
def e2_e3(S,h):
    e2=[0]*h; e3=[0]*h
    for a,b in combinations(S,2): e2[(a+b)%h]^=1
    for T in combinations(S,3): e3[sum(T)%h]^=1
    return e2,e3

print("== (1) socle identity  Z = w^{h-1} ==")
for k in range(2,8):
    h=1<<k
    Z=[1]*h
    print(f"  h={h:3d}:  Z == w^(h-1): {Z==powp(w_poly(h),h-1,h)};  v(Z) = {val(Z,h)} (= h-1: {val(Z,h)==h-1})")

print("== (2) sigma_3(w) = w*tau,  tau = 1+x+x^2;  tau-1 = x*w ==")
for k in range(3,8):
    h=1<<k
    w=w_poly(h); tau=add(add(one(h),X(h,1)),X(h,2))
    print(f"  h={h:3d}:  sigma_3(w)==w*tau: {sigma(w,3,h)==mul(w,tau,h)};  tau-1==x*w: {add(tau,one(h))==mul(X(h,1),w,h)};  v(tau)=={val(tau,h)}")

print("== (5) digit law  v(tau^d - 1) = lowbit(d) ==")
for k in (5,6):
    h=1<<k
    tau=add(add(one(h),X(h,1)),X(h,2)); bad=0
    for d in range(1,h):
        lhs=val(add(powp(tau,d,h),one(h)),h); rhs=d&(-d)
        if lhs!=min(rhs,h): bad+=1
    print(f"  h={h:3d}: violations over d=1..h-1: {bad}")

print("== (3)/(4) collision + selector form on the co-ball habitat ==")
def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        for c in range(1<<a):
            B=[c+(i<<a) for i in range(size)]
            if size==2:
                out.append((a,c,None,tuple(sorted(set(range(h))-set(B)))))
            else:
                for hb in (0,1):
                    Hb=[x for x in B if ((x>>a)&1)==hb]
                    for P in combinations(Hb,2):
                        out.append((a,c,P,tuple(sorted(set(range(h))-(set(B)-set(P))))))
    return out
for h in (16,32,64):
    hab=habitat(h); ok3=ok4=0
    w=w_poly(h); tau=add(add(one(h),X(h,1)),X(h,2))
    for a,c,P,S in hab:
        f=[0]*h
        for s in S: f[s]^=1
        e2,e3=e2_e3(S,h)
        K=add(mul(f,f,h),e2)
        if sigma(f,3,h)==mul(f,K,h) and not any(e3): ok3+=1
        # selector form: f = w^v u ; u = f / w^v ; check u*K = tau^v*sigma_3(u) mod w^{h-v}
        v=val(f,h); c2=f[:]
        for _ in range(v):
            b=[0]*h
            for i in range(h-2,-1,-1): b[i]=c2[i+1]^b[i+1]
            c2=b
        u=c2
        lhs=mul(u,K,h); rhs=mul(powp(tau,v,h),sigma(u,3,h),h)
        if val(add(lhs,rhs),h)>=h-v: ok4+=1
    print(f"  h={h:3d}: habitat {len(hab)};  sigma_3(f)=f*K & e3=0: {ok3}/{len(hab)};  selector form mod w^(h-v): {ok4}/{len(hab)}")
