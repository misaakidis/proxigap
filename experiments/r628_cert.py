# R628 SectionC -- THE DIGIT-0 / DIGIT-1 DERIVATION, and the ZERO-ENTROPY of the <3> sampler.
#
# A pair-free configuration U in mu_{2h} is a support S subset Z/h together with a WORD
# eps in F2^S (which of the two antipodes is taken).  With zeta = zeta_{2h}, q(T) = floor(sum T / h):
#     e3(U) = sum_{r<h} c_r zeta^r ,   c_r = sum_{T : sum T = r (mod h)} (-1)^{eps(T) + q(T)} .
# Hence, since {zeta^r}_{r<h} is a Z-basis of Z[zeta_{2h}]:
#     DIGIT 0 :  e3(U) = 0  ==>  delta_r := #{T : sum T = r (h)}  even for all r     (word-free)
#     DIGIT 1 :  c_r/2 = 0 (mod 2)  <=>  sum_i deg[r][i] eps_i = delta_r/2 + K_r     ([LIN])
# with K_r = #{T summing to r with odd wrap} mod 2 -- the ALI quotient's r-th digit (Section B).
#
# (C1) the digit-1 system checked against brute force over all 2^m words;
# (C4) the certificate set is <3>-EQUIVARIANT: sampling at rho and at 3 rho carry the same
#      information, i.e. the DEEP sampler has ZERO ENTROPY in this domain (R599's filter, in
#      protocol coordinates).
from itertools import combinations

def habitat(h):
    out=[]; k=h.bit_length()-1
    for a in range(1,k):
        size=h>>a
        for beta in range(1<<a):
            B=[beta+(i<<a) for i in range(size)]
            if size==2:
                out.append(tuple(sorted(set(range(h))-set(B))))
            else:
                for hb in (0,1):
                    Hb=[x for x in B if ((x>>a)&1)==hb]
                    for P in combinations(Hb,2):
                        out.append(tuple(sorted(set(range(h))-(set(B)-set(P)))))
    return out

def build(h,S):
    S=sorted(S); m=len(S)
    N=[0]*h; K=[0]*h; deg=[[0]*m for _ in range(h)]
    for T in combinations(range(m),3):
        cs=S[T[0]]+S[T[1]]+S[T[2]]; r=cs%h
        N[r]+=1; K[r]^=(cs//h)&1
        for i in T: deg[r][i]+=1
    return S,m,N,K,deg

def rows(h,S):
    S,m,N,K,deg=build(h,S)
    assert all(v%2==0 for v in N)
    return [([d&1 for d in deg[r]],((N[r]//2)+K[r])&1) for r in range(h)]

def klass(h,rr,g,rho):
    vec=None; val=0
    for r in range(rho%g,h,g):
        col,c=rr[r]
        vec=col[:] if vec is None else [x^y for x,y in zip(vec,col)]
        val^=c
    return (not any(vec)),val

print("== (C1) the digit-1 system is exactly the second 2-adic digit (brute force over all words) ==")
h=16; tested=0; allok=True
for S in habitat(h)[:6]:
    S=list(S); Ss,m,N,K,deg=build(h,S)
    rr=[([d&1 for d in deg[r]],((N[r]//2)+K[r])&1) for r in range(h)]
    ok=True
    for mask in range(1<<m):
        eps=[(mask>>i)&1 for i in range(m)]
        exact=True
        for r in range(h):
            tot=0
            for T in combinations(range(m),3):
                cs=Ss[T[0]]+Ss[T[1]]+Ss[T[2]]
                if cs%h!=r: continue
                tot += -1 if ((eps[T[0]]^eps[T[1]]^eps[T[2]])^((cs//h)&1)) else 1
            if tot%4!=0: exact=False; break        # c_r = 0 mod 4  <=>  digits 0 and 1 vanish
        lin=all((sum(c*e for c,e in zip(col,eps))%2)==const for col,const in rr)
        if exact!=lin: ok=False; break
    allok&=ok; tested+=1
print(f"  h=16: {tested} habitat members, all 2^m words: digit-1 system == 'c_r = 0 mod 4': {allok}")

print("== (C4) <3>-equivariance of the certificate set (zero DEEP sampling entropy) ==")
for h in (16,32):
    hab=set(habitat(h)); bad=0; n=0
    for S in hab:
        certs=set((g,rho) for g in (1,2,4,8,16,32,64) if g<=h
                          for rho in range(g) if klass(h,rows(h,list(S)),g,rho)==(True,1))
        S3=tuple(sorted((3*s)%h for s in S))
        if S3 in hab:
            n+=1
            c3=set((g,rho) for g in (1,2,4,8,16,32,64) if g<=h
                           for rho in range(g) if klass(h,rows(h,list(S3)),g,rho)==(True,1))
            if set((g,(3*rho)%g) for g,rho in certs)!=c3: bad+=1
    print(f"  h={h:3d}: habitat members with 3*S again in the habitat: {n}/{len(hab)}; equivariance violations: {bad}")
