"""The clump family (|U| = 2, a = N/4 - 1 pairs): accident iff Q(B) = e1(B)^2 - e2(B) = 0 mod P for the core B (a subset of mu_{N/2}).
At the model N = 32: cores B are 6-subsets of mu_16 (8008 of them); count accidental cores at the first 60 primes p = 1 mod 32 above 10^4
against the rate 8008/p; each accidental core yields C(10,2)*4 = 180 accidents at once."""
import itertools
def prim_root_mod(p):
    def f(n):
        out=[]; d=2
        while d*d<=n:
            while n%d==0: out.append(d); n//=d
            d+=1
        if n>1: out.append(n)
        return out
    for g in range(2,p):
        if all(pow(g,(p-1)//q,p)!=1 for q in set(f(p-1))): return g
ps=[]; p=10001
while len(ps)<60:
    if p%32==1 and all(p%q for q in range(2,int(p**.5)+1)): ps.append(p)
    p+=1
tot=0; exp=0; rows=[]
cores=list(itertools.combinations(range(16),6))
for p in ps:
    g=prim_root_mod(p); w16=pow(g,(p-1)//16,p); pw=[pow(w16,i,p) for i in range(16)]
    n=0
    for B in cores:
        e1=sum(pw[i] for i in B)%p; e2=sum(pw[i]*pw[j] for i,j in itertools.combinations(B,2))%p
        if (e1*e1-e2)%p==0: n+=1
    tot+=n; exp+=8008/p; rows.append((p,n))
print("60 primes = 1 mod 32 in [10^4, %d]: accidental cores %d, expected sum 8008/p = %.2f; nonzero at %s" % (ps[-1], tot, exp, [(p,n) for p,n in rows if n]))
