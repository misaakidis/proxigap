"""[T] Core tests for round-note section 254; stdlib, under one second.
Checks exterior locator operators, a beyond-Johnson obstruction to residue
powers, padding multiplicities, and the multiplicative jet-transfer law.
These are exact finite tests accompanying symbolic identities; no general
bound beyond Johnson, small jet cover, or prize proof is asserted.
"""
"""Exact core checks for an exterior-power locator operator; not a prize proof."""
from itertools import combinations,permutations
from collections import Counter

def add(a,b,p):return [((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0))%p for i in range(max(len(a),len(b)))]
def mul(a,b,p):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]=(out[i+j]+x*y)%p
    return out

def det(A,p):
    A=[r[:] for r in A];v=1
    for j in range(len(A)):
        h=next((h for h in range(j,len(A)) if A[h][j]),None)
        if h is None:return 0
        if h!=j:A[h],A[j]=A[j],A[h];v=-v
        v=v*A[j][j]%p;iv=pow(A[j][j],-1,p)
        for h in range(j+1,len(A)):
            u=A[h][j]*iv%p
            A[h]=[(x-u*y)%p for x,y in zip(A[h],A[j])]
    return v%p

p=17;N=8;t=3;xs=[pow(2,i,p) for i in range(N)]
S=list(combinations(range(N),t));size=len(S)
T=[[int(i==(j+1)%N) for j in range(N)] for i in range(N)]
V=[[pow(x,(-i)%(p-1),p) for x in xs] for i in range(N)]
W=[[det([[V[i][j] for j in J] for i in I],p) for J in S] for I in S]
assert det(W,p)!=0
L=[[[0]*size for _ in S] for _ in range(t+1)]
for row,I in enumerate(S):
    for col,J in enumerate(S):
        poly=[0]*(t+1)
        for perm in permutations(range(t)):
            sign=(-1)**sum(perm[a]>perm[b] for a in range(t) for b in range(a+1,t));v=[sign%p]
            for k in range(t):
                i,j=I[k],J[perm[k]];v=mul(v,[-T[i][j]%p,int(i==j)],p)
            poly=add(poly,v,p)
        for j in range(t+1):L[j][row][col]=poly[j]
loc=[]
for J in S:
    poly=[1]
    for j in J:poly=mul(poly,[-xs[j]%p,1],p)
    loc.append(poly)
for j in range(t+1):
    for a in range(size):
        for b in range(size):
            assert sum(L[j][a][h]*W[h][b] for h in range(size))%p==W[a][b]*loc[b][j]%p
order=list(range(0,N,2))+list(range(1,N,2));m=N//2
for i in range(N):
    for j in range(N):
        expected=int(i<m and j>=m and i==(j-m+1)%m) + int(i>=m and j<m and i-m==j)
        assert T[order[i]][order[j]]==expected
print('PASS: all four 56x56 exterior coefficient operators diagonalize to support locators')
print('PASS: exact even/odd block operator [[0,Y],[I,0]], including the carry')

# Power-map obstruction past Johnson, using one minimum-weight MDS dependency.
p=97;N=16;D=8;t=5;xs=[pow(8,i,p) for i in range(N)];U=xs[:D+1]
w=[]
for x in U:
    v=1
    for y in U:
        if x!=y:v=v*(x-y)%p
    w.append(pow(v,-1,p))
a=dict(zip(U[:4],w[:4]));b=dict(zip(U[4:],[(-v)%p for v in w[4:]]))
def moments(e,r=1):return [sum(pow(v,r,p)*pow(x,j,p) for x,v in e.items())%p for j in range(D)]
assert moments(a)==moments(b)==[28,72,95,41,62,18,71,69]
assert [r for r in range(1,p) if moments(a,r)==moments(b,r)]==[1]
assert moments(a,3)==[55,75,76,65,42,96,76,25]
assert moments(b,3)==[53,47,94,73,76,52,57,72]
print('PASS: all 95 nonidentity power functions fail to descend through one sparse-syndrome collision')

def solve(A,b,p):
    R=[row[:]+[v] for row,v in zip(A,b)];n=len(A[0]);i=0;piv=[]
    for j in range(n):
        h=next((h for h in range(i,len(R)) if R[h][j]),None)
        if h is None:continue
        R[h],R[i]=R[i],R[h];iv=pow(R[i][j],-1,p);R[i]=[v*iv%p for v in R[i]]
        for h in range(len(R)):
            if h!=i and R[h][j]:
                v=R[h][j];R[h]=[(x-v*y)%p for x,y in zip(R[h],R[i])]
        piv.append(j);i+=1
    if any(not any(row[:n]) and row[-1] for row in R):return None
    assert len(piv)==n
    return [R[h][-1] for h in range(n)]
supports=[]
for I in combinations(range(N),t):
    loc=[1]
    for i in I:loc=mul(loc,[-xs[i]%p,1],p)
    supports.append((I,loc))
def tally(a,b):
    counts=Counter();words={};vertex=False
    for I,L in supports:
        A=[sum(L[i]*a[i+j] for i in range(t+1))%p for j in range(D-t)]
        B=[sum(L[i]*b[i+j] for i in range(t+1))%p for j in range(D-t)]
        if not any(A) and not any(B):vertex=True;continue
        if not any(B):continue  # finite parameters in these selected cases
        j=next(j for j,x in enumerate(B) if x);z=-A[j]*pow(B[j],-1,p)%p
        if any((u+z*v)%p for u,v in zip(A,B)):continue
        counts[z]+=1
        coeff=solve([[pow(xs[i],h,p) for i in I] for h in range(D)],[(u+z*v)%p for u,v in zip(a,b)],p)
        assert coeff is not None
        e=tuple((i,v) for i,v in zip(I,coeff) if v)
        words.setdefault(z,set()).add(e)
    assert not vertex
    return counts,words
sector_a=[1]+[0]*7;sector_b=[0]*4+[1]+[0]*3
counts,words=tally(sector_a,sector_b)
assert len(counts)==4 and sum(counts.values())==48
assert all(len(E)==1 and len(next(iter(E)))==4 for E in words.values())
poly=[1]
for z in sorted(counts):poly=mul(poly,[-z%p,1],p)
print('sector: root multiplicities',dict(counts),'minimal polynomial',poly)
print('PASS: all factor-12 multiplicities are padding one weight-four error to weight five')
a=[34,56,66,84,96,30,68,61];b=[21,11,42,34,39,1,53,1]
counts,words=tally(a,b)
assert set(counts)=={81,42,31,41,62,13,76}
assert all(v==1 for v in counts.values())
assert all(len(E)==1 and len(next(iter(E)))==5 for E in words.values())
poly=[1]
for z in sorted(counts):poly=mul(poly,[-z%p,1],p)
assert poly==[62,96,64,84,91,10,42,1],poly
print('mixed pencil: seven primitive supports, seven distinct roots, minimal polynomial',poly)
print('All core checks passed; no bound beyond Johnson is asserted.')

"""Exact jet transfer: multiplicative jets commute with binary splitting.
The truncated substitution T -> 2T+T^2 is invertible at every odd prime;
its determinant is 2^(r(r+1)/2). This is not a proximity bound.
"""
from math import comb
from random import Random

def mul(a,b,p,r):
    out=[0]*(r+1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            if i+j<=r:out[i+j]=(out[i+j]+x*y)%p
    return out

def compose_matrix(r,p):
    powers=[[1]+[0]*r];phi=([0,2,1]+[0]*r)[:r+1]
    for j in range(r):powers.append(mul(powers[-1],phi,p,r))
    return [[powers[j][i] for j in range(r+1)] for i in range(r+1)]

def rank(A,p):
    A=[r[:] for r in A];h=0
    for j in range(len(A[0])):
        i=next((i for i in range(h,len(A)) if A[i][j]),None)
        if i is None:continue
        A[h],A[i]=A[i],A[h];iv=pow(A[h][j],-1,p);A[h]=[x*iv%p for x in A[h]]
        for i in range(h+1,len(A)):
            c=A[i][j];A[i]=[(x-c*y)%p for x,y in zip(A[i],A[h])]
        h+=1
    return h

def jet(f,x,r,p):
    return [sum(v*comb(i,j)*pow(x,i,p) for i,v in enumerate(f) if i>=j)%p for j in range(r+1)]

rng=Random(426)
for p in [5,17,97,193]:
    for r in range(13):
        K=compose_matrix(r,p);det=1
        for j in range(r+1):
            assert K[j][j]==pow(2,j,p)
            assert all(K[i][j]==0 for i in range(j))
            det=det*K[j][j]%p
        assert det==pow(2,r*(r+1)//2,p) and rank(K,p)==r+1
        assert rank(compose_matrix(r,2),2)==r//2+1
        for trial in range(10):
            f=[rng.randrange(p) for _ in range(16)];x=rng.randrange(p)
            A=f[::2];B=f[1::2];y=x*x%p
            ja=jet(A,y,r,p);jb=jet(B,y,r,p)
            ca=[sum(K[i][j]*ja[j] for j in range(r+1))%p for i in range(r+1)]
            cb=[sum(K[i][j]*jb[j] for j in range(r+1))%p for i in range(r+1)]
            rhs=[(ca[i]+x*(cb[i]+(cb[i-1] if i else 0)))%p for i in range(r+1)]
            assert rhs==jet(f,x,r,p)
print('PASS: 520 jet transfers; every order 0..12; primes 5,17,97,193')
print('PASS: substitution determinant 2^(r(r+1)/2); full rank at odd primes')
print('PASS: at characteristic 2 the same substitution has rank floor(r/2)+1')
print('No proximity-gap theorem or reduction of jet order at split primes is claimed.')
