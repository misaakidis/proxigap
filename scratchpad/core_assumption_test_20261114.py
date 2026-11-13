"""Exact stress tests; stdlib only. Not a banked research result.

Runtime: about one second. All arithmetic is exact modulo the stated prime.

Tests split-prime minors and support elimination, not a conjectured
quantitative inverse theorem that has yet to be specified.
"""
from itertools import combinations, product
import json

def rank(A, p):
    A = [list(row) for row in A]
    r = 0
    for c in range(len(A[0])):
        pivot = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if pivot is None:
            continue
        A[r], A[pivot] = A[pivot], A[r]
        inv = pow(A[r][c] % p, -1, p)
        A[r] = [x * inv % p for x in A[r]]
        for i in range(len(A)):
            if i != r:
                a = A[i][c]
                A[i] = [(x-a*y) % p for x,y in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r

def root(p, n):
    return next(x for x in range(2,p) if pow(x,n,p)==1 and pow(x,n//2,p)!=1)

p, n = 97, 16
z = root(p,n)
F = [[pow(z,i*j,p) for j in range(n)] for i in range(n)]
assert rank(F,p)==n
tested = zeros = 0
example = None
for choices in product((0,1,2), repeat=n//2):
    T = [i+(n//2 if c==2 else 0) for i,c in enumerate(choices) if c]
    t = len(T)
    for j in range(1,t):
        tested += 1
        coeff = [0]*(n//2)
        for U in combinations(T,j):
            e = sum(U)%n
            coeff[e%(n//2)] += 1 if e<n//2 else -1
        val = sum(c*pow(z,i,p) for i,c in enumerate(coeff))%p
        if val:
            continue
        zeros += 1
        stabilizer = [(s,b) for s in (1,-1) for b in range(n)
                      if {(s*x+b)%n for x in T}==set(T)]
        if example is None and any(coeff) and len(stabilizer)==1:
            cols = [b for b in range(t+1) if b!=t-j]
            M = [[pow(z,x*b,p) for b in cols] for x in T]
            assert rank(M,p)<t
            example = dict(T=T,j=j,columns=cols,rank=rank(M,p),
                           cyclotomic_coefficients=coeff,stabilizer=stabilizer)
assert example is not None
assert (tested, zeros) == (28432, 256)
print(json.dumps(dict(test='split_minor',p=p,n=n,root=z,
                     full_rank=n,tested=tested,zeros=zeros,example=example)))

# Each support of size k+1 gives one linear condition in gamma.
# Eliminate the support by taking the UNION of these root sets.
for p,n,k in ((97,8,4),(97,16,8),(193,8,4),(65537,8,4),(65537,16,8)):
        z=root(p,n)
        H=[pow(z,i,p) for i in range(n)]
        u0=[0]*k+[-i%p for i in range(1,n-k+1)]
        u1=[0]*k+[1]*(n-k)
        roots=set()
        joint=0
        supports=0
        for S in combinations(range(n),k+1):
            xs=[H[i] for i in S[:k]]
            x=H[S[k]]
            weights=[]
            for i,xi in enumerate(xs):
                a=b=1
                for j,xj in enumerate(xs):
                    if i!=j:
                        a=a*(x-xj)%p
                        b=b*(xi-xj)%p
                weights.append(a*pow(b,-1,p)%p)
            A=(u0[S[k]]-sum(w*u0[i] for w,i in zip(weights,S)))%p
            B=(u1[S[k]]-sum(w*u1[i] for w,i in zip(weights,S)))%p
            supports+=1
            if B:
                roots.add(-A*pow(B,-1,p)%p)
            elif A==0:
                joint+=1
        assert joint==0
        expected = {(97,8):48, (97,16):97, (193,8):52, (65537,8):56, (65537,16):10502}
        assert len(roots) == expected[p,n]
        assert set(range(1,n-k+1))<=roots
        assert len(roots)>n.bit_length()-1
        print(json.dumps(dict(test='support_union',p=p,n=n,k=k,
                             supports=supports,joint_supports=joint,
                             exceptional_parameters=len(roots))))
