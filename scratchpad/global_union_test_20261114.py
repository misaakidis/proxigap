"""Exact tests of global MCA support-union bounds. Not a banked result.

U: B_s <= C(n,k+1)/C(s-1,k), for arbitrary lines, s>=k+1.
R (tested and refuted): B_s <= n+C(n,s)/p**(s-k-1).
Enumerate all quotient pairs at (p,n,k)=(5,4,2), sample larger pairs,
and verify subgroup pullback attacks parametrically. Stdlib only.
Runtime: a few seconds. Seeds are deterministic; sampled is not exhaustive.
"""
from itertools import combinations, product
from math import comb, lgamma, log
from random import Random
from fractions import Fraction
import json

def root(p,n):
    for g in range(2,p):
        z=pow(g,(p-1)//n,p)
        if pow(z,n,p)==1 and pow(z,n//2,p)!=1:
            return z
    raise AssertionError('no root')

def support_checks(p,n,k):
    z=root(p,n)
    H=[pow(z,i,p) for i in range(n)]
    out={}
    for s in range(k+1,n+1):
        checks=[]
        for S in combinations(range(n),s):
            rows=[]
            for j in S[k:]:
                row=[0]*n
                row[j]=1
                for i in S[:k]:
                    a=b=1
                    for h in S[:k]:
                        if h!=i:
                            a=a*(H[j]-H[h])%p
                            b=b*(H[i]-H[h])%p
                    row[i]=-a*pow(b,-1,p)%p
                rows.append(row)
            checks.append((S,rows))
        out[s]=checks
    return H,out

def profile(u,v,p,n,k,checks):
    result={}
    owners={}
    for s,items in checks.items():
        roots=set()
        for S,rows in items:
            A=[sum(x*y for x,y in zip(row,u))%p for row in rows]
            B=[sum(x*y for x,y in zip(row,v))%p for row in rows]
            pivot=next((i for i,b in enumerate(B) if b),None)
            if pivot is None:
                continue # inconsistent, or jointly explained: neither is MCA-bad
            gamma=-A[pivot]*pow(B[pivot],-1,p)%p
            if all((a+gamma*b)%p==0 for a,b in zip(A,B)):
                roots.add(gamma)
                if s==k+1:
                    owners[S]=gamma
                else:
                    # Check the precise combinatorial lemma used in the proof.
                    owned=sum(owners.get(T)==gamma for T in combinations(S,k+1))
                    assert owned>=comb(s-1,k)
        assert len(roots)*comb(s-1,k)<=comb(n,k+1)
        result[s]=len(roots)
    return result

def quotient_word(coeff,H,k,p):
    return [sum(c*pow(x,k+j,p) for j,c in enumerate(coeff))%p for x in H]

rng=Random(20261114)
for p,n,k,count in ((5,4,2,None),(17,8,4,256),(97,8,4,256)):
    H,checks=support_checks(p,n,k)
    if count is None:
        words=[quotient_word(c,H,k,p) for c in product(range(p),repeat=n-k)]
        pairs=product(words,repeat=2)
    else:
        pairs=(( [rng.randrange(p) for _ in H], [rng.randrange(p) for _ in H])
               for _ in range(count))
    maxima={s:0 for s in checks}
    total=0
    for u,v in pairs:
        got=profile(u,v,p,n,k,checks)
        maxima={s:max(maxima[s],got[s]) for s in checks}
        total+=1
    print(json.dumps(dict(test='universal_bound',p=p,n=n,k=k,pairs=total,
                         exhaustive=count is None,maxima=maxima)))

# Exact whole-support census for u=X^(k+2), v=X^k, s=k+2.
# A degree-s difference with s roots is the monic locator; e1=0 is
# necessary and sufficient, gamma=e2. v cannot agree with RS_k on s>k.
p,n,k=65537,16,8
z=root(p,n)
H=[pow(z,i,p) for i in range(n)]
gammas=set()
for T in combinations(H,k+2):
    if sum(T)%p==0:
        e2=sum(x*y for x,y in combinations(T,2))%p
        gammas.add(e2)
assert len(gammas)==40
candidate=Fraction(n)+Fraction(comb(n,k+2),p)
assert len(gammas)>candidate
print(json.dumps(dict(test='refuted_refinement',p=p,n=n,k=k,s=k+2,
                     exact_bad=len(gammas),claimed_upper=float(candidate))))

# General construction: n=M*N, k=n/2, s=k+M, N>=4 a power of two.
# For A subset mu_N, |A|=N/2+1, Q=prod(X^M-y) has leading terms
# X^(k+M) - sum(A) X^k; all remaining terms have degree <k.
# Distinct signed vectors in the cyclotomic basis give (3^(N/2)-1)/2
# challenges in characteristic zero. A norm bound preserves distinctness
# at primes p>N^(N/2); use an independently known prime 65537 for N<=8.
# At N=16 use 2^64-2^32+1, checking its primality below.
def is_prime_64(n):
    if n<2:return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n%p==0:return n==p
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,325,9375,28178,450775,9780504,1795265022):
        if a%n==0:continue
        x=pow(a,d,n)
        if x in (1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True

for N,p in ((4,65537),(8,65537),(16,18446744069414584321)):
    assert is_prime_64(p)
    assert p>N**(N//2)
    z=root(p,N)
    H=[pow(z,i,p) for i in range(N)]
    r=N//2+1
    values={-sum(A)%p for A in combinations(H,r)}
    expected=(3**(N//2)-1)//2
    assert len(values)==expected
    print(json.dumps(dict(test='parametric_attack',quotient=N,p=p,
                         distinct_challenges=len(values),eta=f'1/{N}')))

n=2**20;k=n//2;s=k+8192
log2bound=(lgamma(n+1)-lgamma(k+2)-lgamma(n-k)
           -lgamma(s)+lgamma(k+1)+lgamma(s-k))/log(2)
print(json.dumps(dict(test='prize_scale_bound',n=n,k=k,s=s,
                     log2_universal_upper=log2bound)))
