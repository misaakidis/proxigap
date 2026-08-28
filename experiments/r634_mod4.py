# R634 -- safety as a congruence mod 4, and the kill as transversality.
#  (1) R = Z[zeta_{2h}] = Z[x]/(x^h+1) is a DVR at q: uniformizer w, residue F2, v(2) = h,
#      R/2R = F2[w]/w^h.  So "digit d" = the valuation block [d h, (d+1) h).
#  (2) SAFETY = e_j(U) != 0 mod 4.
#  (3) (-1)^eps = 1 - 2 eps  =>  e_3(U) = E - 2 sum_i eps_i D_i (mod 4);  E word-free.
#  (4) Phi := d(e_3)|_S,  Phi(P) = sigma_3 P + e2 P + f P^2,  Phi(f) = 3 e_3 = e_3  (Euler).
#      KILL  <=>  E/2 not in Phi(V_S).
#  (5) v(f) = 2^t exactly (the defect gap is a valuation); v(e2) = 0.
#  (6) v((sigma_3+id) w^k) = k + lowbit(k)  (R627's digit law) => rank(sigma_3+id) mod w^g
#      = #{k+lowbit(k) < g}; and rank(Phi mod w^6) = 2, image one of exactly 5 planes.
from itertools import combinations
from collections import Counter

def mulR(a,b,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u:
            for j,v in enumerate(b):
                if v: o[(i+j)%h]^=1
    return o
def sigR(a,c,h):
    o=[0]*h
    for i,u in enumerate(a):
        if u: o[(c*i)%h]^=1
    return o
def wbasis(k,h):
    r=[0]*h; r[0]=1; w=[0]*h; w[0]=1; w[1%h]=1
    for _ in range(k): r=mulR(r,w,h)
    return r
def toW(a,h):
    c=a[:]; out=[]
    for _ in range(h):
        out.append(sum(c)%2)
        b=[0]*h
        for i in range(h-2,-1,-1): b[i]=c[i+1]^b[i+1]
        c=b
    return out
def valw(a,h):
    W=toW(a,h)
    for i,t in enumerate(W):
        if t: return i
    return h
def tomask(a):
    m=0
    for i,t in enumerate(a):
        if t: m|=1<<i
    return m
def basis(vs):
    b=[]
    for v in vs:
        for u in b: v=min(v,v^u)
        if v: b.append(v); b.sort(reverse=True)
    return tuple(sorted(b))
def inspan(vs,t):
    for u in basis(vs): t=min(t,t^u)
    return t==0
def coords(S,eps,h):
    c=[0]*h
    for T in combinations(range(len(S)),3):
        cs=S[T[0]]+S[T[1]]+S[T[2]]
        sgn=(eps[T[0]]^eps[T[1]]^eps[T[2]])^((cs//h)&1)
        c[cs%h]+= -1 if sgn else 1
    return c
def vq(c,h):
    v=0; c=c[:]
    while True:
        if all(t==0 for t in c): return None
        if any(t%2 for t in c): return v + valw([t%2 for t in c], h)
        c=[t//2 for t in c]; v+=h
def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        if size<4: continue
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            for hb in (0,1):
                H=[x for x in B if ((x>>a)&1)==hb]
                for P in combinations(H,2):
                    out.append((a,beta,P,tuple(sorted(set(range(h))-(set(B)-set(P))))))
    return out

print("== (1) the layers are valuation blocks:  v_q(e_3) in [h,2h) on the habitat, < h generically ==")
import random; random.seed(0)
for h in (16,32):
    inblk=out=0
    for a,beta,P,S in habitat(h):
        for _ in range(6):
            eps=[random.randint(0,1) for _ in S]
            v=vq(coords(list(S),eps,h),h)
            if v is not None and h<=v<2*h: inblk+=1
            else: out+=1
    gen=sum(1 for _ in range(300)
            if (lambda S: (lambda v: v is not None and v<h)(vq(coords(S,[random.randint(0,1) for _ in S],h),h)))
               (sorted(random.sample(range(h),random.randint(3,h)))))
    print(f"  h={h:3d}: habitat x words in [h,2h): {inblk}, outside: {out};  random configs with v<h: {gen}/300")

print("== (3)/(4) the mod-4 split and the transversality form of the kill ==")
for h in (16,32,64):
    n=ok34=killed=0
    for a,beta,P,S in habitat(h):
        S=list(S); m=len(S); n+=1
        E=coords(S,[0]*m,h); Eh=[(t//2)%2 for t in E]
        f=[0]*h; e2=[0]*h
        for s in S: f[s]^=1
        for u,v in combinations(S,2): e2[(u+v)%h]^=1
        Phi=lambda Q:[u^v^z for u,v,z in zip(sigR(Q,3,h), mulR(e2,Q,h), mulR(f,mulR(Q,Q,h),h))]
        # (3): e_3(U) = E - 2 sum eps_i D_i  (mod 4), for random words
        good=True
        for _ in range(4):
            eps=[random.randint(0,1) for _ in S]
            lhs=[t%4 for t in coords(S,eps,h)]
            Pe=[0]*h
            for i,s in enumerate(S):
                if eps[i]: Pe[s]^=1
            rhs=[(E[r]-2*Phi(Pe)[r])%4 for r in range(h)]
            if lhs!=rhs: good=False
        ok34+=good
        img=[tomask(Phi([1 if q==s else 0 for q in range(h)])) for s in S]
        killed += (not inspan(img, tomask(Eh)))
        assert not any(Phi(f)), "Euler: Phi(f) != 0"
    print(f"  h={h:3d}: n={n};  e_3 = E - 2 Phi(eps) mod 4: {ok34}/{n};  E/2 outside Phi(V_S): {killed}/{n}")

print("== (5) v(f) = 2^t and v(e2) = 0 ==")
for h in (16,32,64):
    bad=0; n=0
    for a,beta,P,S in habitat(h):
        S=list(S); n+=1
        p,pp=P; t=((pp-p)&-(pp-p)).bit_length()-1
        f=[0]*h; e2=[0]*h
        for s in S: f[s]^=1
        for u,v in combinations(S,2): e2[(u+v)%h]^=1
        if valw(f,h)!=(1<<t) or valw(e2,h)!=0: bad+=1
    print(f"  h={h:3d}: violations of  v(f)=2^t and v(e2)=0 : {bad}/{n}")

print("== (6) rank(sigma_3 + id) mod w^g  vs  #{k + lowbit(k) < g} ==")
for h in (32,64):
    ranks=[]
    for g in range(1,9):
        img=[tomask(toW([u^v for u,v in zip(sigR(wbasis(k,h),3,h), wbasis(k,h))],h)[:g]) for k in range(h)]
        ranks.append(len(basis(img)))
    pred=[len({k+(k&-k) for k in range(1,h) if k+(k&-k)<g}) for g in range(1,9)]
    print(f"  h={h}: measured {ranks};  predicted by v = k+lowbit(k): {pred};  agree: {ranks==pred}")

print("== (6b) rank(Phi mod w^6) and how many distinct images occur ==")
for h in (16,32,64):
    tab=Counter()
    for a,beta,P,S in habitat(h):
        S=list(S); f=[0]*h; e2=[0]*h
        for s in S: f[s]^=1
        for u,v in combinations(S,2): e2[(u+v)%h]^=1
        Phi=lambda Q:[u^v^z for u,v,z in zip(sigR(Q,3,h), mulR(e2,Q,h), mulR(f,mulR(Q,Q,h),h))]
        img=[tomask(toW(Phi(wbasis(k,h)),h)[:6]) for k in range(h)]
        tab[basis(img)]+=1
    print(f"  h={h:3d}: ranks seen {sorted({len(k) for k in tab})};  distinct images: {len(tab)}"
          f";  is span{{w^2+w^3, w^4}} among them: {basis([0b1100,0b10000]) in tab}")
