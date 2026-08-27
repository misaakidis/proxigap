import itertools, random
# n=32, h=16.  Configuration = support S in Z/16 plus a sign per element (address s or s+16).
# e_3 in Z[x]/(x^16+1).  Parity of coefficients = the R584 test.  If all even, divide by 2 and retest.
N,H=32,16
def e3vec(U):
    c=[0]*H
    for a,b,d in itertools.combinations(U,3):
        s=(a+b+d)%N
        if s<H: c[s]+=1
        else:   c[s-H]-=1
    return c
def allzero_parity(S,j=3):
    cnt=[0]*H
    for A in itertools.combinations(S,j): cnt[sum(A)%H]^=1
    return not any(cnt)

bad=[S for S in itertools.combinations(range(H),10) if allzero_parity(S)]
print("failing supports at (m,j)=(10,3), h=16 :",len(bad))
rng=random.Random(0); tot=0; lev=[0]*6; zero=0
for S in bad:
    for _ in range(60):                       # sample sign words
        U=[s+H*rng.randint(0,1) for s in S]
        v=e3vec(U); tot+=1
        d=0
        while all(x%2==0 for x in v) and any(v): v=[x//2 for x in v]; d+=1
        if not any(v): zero+=1
        else: lev[min(d,5)]+=1
print("  sampled %d configurations | e_3 = 0 in %d"%(tot,zero))
print("  number of halvings needed before some coefficient is ODD:",
      {i:lev[i] for i in range(6) if lev[i]})
