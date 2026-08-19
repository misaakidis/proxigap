"""Verify Theorem 353-A at squarefree orders: ker(Z[Z/r] -> Z[zeta_r]) = span_Z{line sums},
the k=2 closed form, and the identification of the minimal exotic as a SIGNED line combination."""
import sys
from collections import defaultdict
sys.setrecursionlimit(10000)
exec(open('experiments/info_crystal_census_20260819.py').read().split("print(f\"{'n':>4}")[0])

def line_sums(r):
    """generators: indicator of each coset of the order-p subgroup, for each prime p | r"""
    gens = []
    for p in prime_divisors(r):
        step = r // p
        for j in range(step):
            v = [0]*r
            for i in range(p): v[(j + i*step) % r] = 1
            gens.append((tuple(v), p, j))
    return gens

def hnf_basis(rows):
    """integer row echelon (Hermite-like) basis of the row span"""
    rows = [list(map(int, r)) for r in rows]
    basis, piv = [], []
    for r in rows:
        v = r[:]
        for b, c in zip(basis, piv):
            if v[c]:
                # reduce v by b using gcd steps
                while v[c]:
                    q = v[c] // b[c]
                    v = [x - q*y for x, y in zip(v, b)]
                    if v[c]:
                        b_new = v[:]; v = b[:]; b[:] = b_new  # swap (Euclid)
        nz = next((i for i, x in enumerate(v) if x), None)
        if nz is not None:
            basis.append(v); piv.append(nz)
            order = sorted(range(len(basis)), key=lambda i: piv[i])
            basis = [basis[i] for i in order]; piv = [piv[i] for i in order]
    return basis, piv

def in_span(v, basis, piv):
    v = list(v)
    for b, c in zip(basis, piv):
        if v[c]:
            if v[c] % b[c]: return False
            q = v[c] // b[c]
            v = [x - q*y for x, y in zip(v, b)]
    return not any(v)

print("THEOREM 353-A CHECK: is every zero-sum set a Z-combination of line sums?")
for r in [6, 15, 30]:
    gens = line_sums(r)
    basis, piv = hnf_basis([g[0] for g in gens])
    K = zero_sum_subsets(r)
    rank_expected = r - (len(cyclotomic(r)) - 1)
    ok = all(in_span([(T >> j) & 1 for j in range(r)], basis, piv) for T in K)
    print(f"  r={r:>3}  primes={prime_divisors(r)}  #gens={len(gens):>3}  rank={len(basis):>3} "
          f"(expected r-phi(r)={rank_expected:>3})  |K|={len(K):>7}  all-in-span: {ok}")

print()
print("k=2 CLOSED FORM  K_pq(x) = (1+x^p)^q + (1+x^q)^p - 1 - x^{pq}")
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: c[i+j]+=x*y
    return c
def polypow(a,k):
    r=[1]
    for _ in range(k): r=polymul(r,a)
    return r
for (p,q) in [(2,3),(3,5),(2,5),(2,7)]:
    r=p*q
    pred=[0]*(r+1)
    for i,c in enumerate(polypow([1]+[0]*(p-1)+[1], q)): pred[i]+=c
    for i,c in enumerate(polypow([1]+[0]*(q-1)+[1], p)): pred[i]+=c
    pred[0]-=1; pred[r]-=1
    e=defaultdict(int)
    for T in zero_sum_subsets(r): e[bin(T).count('1')]+=1
    meas=[e[i] for i in range(r+1)]
    print(f"  r={r:>3} (p={p},q={q}): {'OK' if pred==meas else 'FAIL'}   "
          f"|K| pred {sum(pred)} = 2^{p}+2^{q}-2 = {2**p+2**q-2}, measured {sum(meas)}")

print()
print("MINIMAL EXOTIC at r=30 as a SIGNED line combination")
r=30
L5=[1,7,13,19,25]; L3=[0,10,20]; L2=[10,25]
v=[0]*r
for j in L5: v[j]+=1
for j in L3: v[j]+=1
for j in L2: v[j]-=1
sup=sorted(j for j in range(r) if v[j])
print(f"  line5{L5} + line3{L3} - line2{L2}  =  indicator of {sup}")
print(f"  entries all in {{0,1}}: {set(v) <= {0,1}}   matches measured smallest exotic [0,1,7,13,19,20]: {sup==[0,1,7,13,19,20]}")
