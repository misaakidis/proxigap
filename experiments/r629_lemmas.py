# R629 -- machine check of every lemma in the proofs of CLAUSE 2 and W = [t = a+1].
#
# Notation.  h = 2^kappa;  B = beta + 2^a Z (ball, scale a);  H the half-ball of B with bit_a = hb;
# P = {p,p'} in H,  d = p'-p,  t = v2(d) >= a+1;  g = 2^t;  S = Z/h \ (B \ P);  C = Z/h \ B.
# Digit-1 system:  sum_i deg[r][i] eps_i = delta_r/2 + K_r.   V(g,rho) = sum_{r=rho (g)} (delta_r/2 + K_r).
#
# L1  PUSHFORWARD:  pi_g(D) = D(pi_g f), D the record computed by 3D = F(gamma(F) - sigma_2 F) + sigma_3 F.
# L2  COUNT PART VANISHES:  pi_g(D) = 0 (mod 4)  -- every class, not just the window.
# L3  the three wrap pieces on a window class rho = 3beta + 2^a j:
#       type0 = 0,   type1 = j + hb,   type2 = 0.
# L4  root residuals:  Xi = #{u<h/2, u!=beta (2^a) : 3u mod h < h/2} = floor(3 beta / 2^a) (mod 2)
#                      Theta = #{u<h/2, u!=beta (2^a) : (u+p+p') mod h >= h/2} = same,  so Xi + Theta = 0.
#     sub-lemmas:  Xi_all = #{u<h/2 : 3u mod h < h/2} = 1 (mod 2);  Psi(n,gamma) = 1 + gamma (mod 2).
# L5  C(m-1,2) and C(m,3)/2 are even on the habitat.
# L6  degenerate class (M = B = {c, c+h/2}):  W = 1.
from itertools import combinations
from collections import Counter
from math import comb

# ---------- group-ring helpers over Z/g ----------
def mulZ(A,B,g):
    out=[0]*g
    for i,x in enumerate(A):
        if x:
            for j,y in enumerate(B):
                if y: out[(i+j)%g]+=x*y
    return out
def sig(A,c,g):
    out=[0]*g
    for i,x in enumerate(A): out[(c*i)%g]+=x
    return out
def record(F,g):
    """D with 3D = F(gamma(F) - sigma_2 F) + sigma_3 F,  gamma(F) = (F^2 - sigma_2 F)/2."""
    F2=mulZ(F,F,g); s2=sig(F,2,g); s3=sig(F,3,g)
    gam=[(a-b)//2 for a,b in zip(F2,s2)]
    inner=[a-b for a,b in zip(gam,s2)]
    rhs=[a+b for a,b in zip(mulZ(F,inner,g),s3)]
    assert all(v%3==0 for v in rhs)
    return [v//3 for v in rhs]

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
                    out.append((a,beta,hb,tuple(B),P))
    return out

fail=Counter(); ok=Counter()
def chk(name,cond):
    (ok if cond else fail)[name]+=1

for h in (16,32,64):
    k=h.bit_length()-1
    for a,beta,hb,B,P in habitat(h):
        p,pp=P; d=pp-p; t=(d&-d).bit_length()-1; g=1<<t; N=h//g
        S=sorted(set(range(h))-(set(B)-set(P))); Ps=set(P); m=len(S); C=sorted(set(range(h))-set(B))
        # ---- direct data
        delta=[0]*h; K=[0]*h; wrap=[Counter() for _ in range(3)]
        for T in combinations(S,3):
            cs=sum(T); r=cs%h
            delta[r]+=1; K[r]^=(cs//h)&1
            if h<=cs<2*h: wrap[len(Ps&set(T))][cs%g]^=1
        # ---- L1 pushforward
        F=[0]*g
        for s in S: F[s%g]+=1
        Fpred=[N]*g
        L=[(beta+(i<<a))%g for i in range(g>>a)]
        for rho in set(L): Fpred[rho]-=N
        Fpred[p%g]+=2
        chk('L1 explicit F', F==Fpred)
        D=record(F,g)
        Dpush=[sum(delta[r] for r in range(rho,h,g)) for rho in range(g)]
        chk('L1 pushforward', D==Dpush)
        # ---- L2 count part vanishes mod 4
        chk('L2 count = 0 mod 4', all(v%4==0 for v in D))
        # ---- L3 the three wrap pieces on the window
        for j in range(1<<(t-a)):
            rho=(3*beta+(j<<a))%g
            chk('L3 type0=0', wrap[0][rho]==0)
            chk('L3 type1=j+hb', wrap[1][rho]==((j+hb)&1))
            chk('L3 type2=0', wrap[2][rho]==0)
        # ---- root pieces
        w=[0,0,0]
        for T in combinations(S,3):
            cs=sum(T)
            if h<=cs<2*h: w[len(Ps&set(T))]^=1
        R=[u for u in range(h//2) if u%(1<<a)!=beta]
        Xi=sum(1 for u in R if (3*u)%h<h//2)&1
        Th=sum(1 for u in R if (u+p+pp)%h>=h//2)&1
        gam=(3*beta//(1<<a))&1
        chk('L4 type0(root)=Xi', w[0]==Xi)
        chk('L4 type2(root)=Theta', w[2]==Th)
        chk('L4 Xi=floor(3b/2^a)', Xi==gam)
        chk('L4 Theta=floor(3b/2^a)', Th==gam)
        chk('L4 type1(root)=[t=a+1]', w[1]==(1 if t==a+1 else 0))
        # ---- L5 binomials
        chk('L5 C(m-1,2) even', comb(m-1,2)%2==0)
        chk('L5 C(m,3)/2 even', (comb(m,3)//2)%2==0)
        # ---- the two theorems
        for j in range(1<<(t-a)):
            rho=(3*beta+(j<<a))%g
            V=((sum(delta[r] for r in range(rho,h,g))//2)+sum(K[r] for r in range(rho,h,g)))&1
            chk('THM clause 2', V==((j+hb)&1))
        W=sum(K)&1
        chk('THM W=[t=a+1]', W==(1 if t==a+1 else 0))

# ---- L4 sub-lemmas, independently, over a wide range
for kk in range(3,13):
    hh=1<<kk
    chk('L4a Xi_all=1', (sum(1 for u in range(hh//2) if (3*u)%hh<hh//2)&1)==1)
    for gmm in range(0,4):
        n=hh
        Psi=sum(1 for i in range(n//2) if (gmm+3*i)%n < n//2)&1
        chk('L4b Psi(n,gamma)=1+gamma', Psi==((1+gmm)&1))

# ---- L6 degenerate class
for h in (16,32,64,128):
    for c in range(h//2):
        S=sorted(set(range(h))-{c,c+h//2}); m=len(S)
        W=0
        for T in combinations(S,3):
            if h<=sum(T)<2*h: W^=1
        chk('L6 degenerate W=1', W==1)
        chk('L6 C(m,3)/2 even', (comb(m,3)//2)%2==0)
        chk('L6 C(m-1,2) even', comb(m-1,2)%2==0)

print("PASSED:")
for kx in sorted(ok): print(f"  {kx}: {ok[kx]}")
print("FAILED:", dict(fail) if fail else "none")
