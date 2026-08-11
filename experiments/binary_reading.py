from itertools import combinations
from math import comb, lgamma, log2
import random

print("(1) THE PRIZE CONSTANTS ARE SPARSE BINARY WORDS")
n=2**20; t=528385
assert t == 2**19 + 2**12 + 2**0
print("   t   = 528385 = 2^19 + 2^12 + 2^0   binary weight THREE: %s"%bin(t))
print("         one bit per term of  delta* = 1/2 - 1/log2|F| - 1/n  (rate bit 19, field bit 12, domain bit 0)")
print("   n-t = 520191 = %s  (all-ones with a single 0 at position 12)"%bin(n-t))
print("   a = 126 = %s (evens-submask shape),  b = 127 = %s (all-ones, Theorem A)"%(bin(126),bin(127)))

print("\n(2) KUMMER: v_2(C(a,j)) = number of carries when adding j and a-j in base 2")
def carries(x,y):
    c=0; carry=0; n_=0
    while x or y or carry:
        s=(x&1)+(y&1)+carry
        carry=s>>1; n_+=carry if False else (1 if carry else 0)
        x>>=1; y>>=1
    return n_
def v2int(x):
    v=0
    while x%2==0: x//=2; v+=1
    return v
random.seed(1); ok=True
for _ in range(3000):
    a=random.randrange(1,3000); j=random.randrange(0,a+1)
    ok &= (v2int(comb(a,j))==carries(j,a-j))
print("   3000 random (a,j): v_2(binomial) == carries: %s"%ok)
print("   => one carry costs u/2 lambda-layers (v_lambda(2)=u/2). The minor filtration terminates at")
print("      depth D ~ (kappa-1)(kappa-2) << u/2: THE WORKING WINDOW NEVER SEES A CARRY.")
print("      That is why the whole minor analysis reduced to F_2 submask combinatorics.")

print("\n(3) GRAHAM-SLOANE: the product-pin family IS the classical constant-weight code")
u=16; b=7
classes={}
for B in combinations(range(u),b):
    classes.setdefault(sum(B)%u,[]).append(set(B))
sizes=sorted(set(len(v) for v in classes.values()))
mind=min(len(B1^B2) for c in classes.values() for i,B1 in enumerate(c) for B2 in c[i+1:])
print("   u=16 b=7: class sizes %s (C(16,7)/16 = %d), min pairwise |symmetric difference| = %d"%(
    sizes,comb(16,7)//16,mind))
print("   distance >= 4 proof is one line: B' = B - {x} + {y} with equal checksum forces x = y mod u.")
print("   Johnson-type packing bound A(u,4,b) <= C(u,b-1)/b  vs  GS family C(u,b)/u :")
for (U,W) in [(16,7),(256,127)]:
    ub=(lgamma(U+1)-lgamma(W)-lgamma(U-W+2))/0.693147 - log2(W)
    gs=(lgamma(U+1)-lgamma(W+1)-lgamma(U-W+1))/0.693147 - log2(U)
    print("     u=%3d b=%3d : log2 upper = %8.2f   log2 GS = %8.2f   gap = %.3f bits (= log2 u/(u-b+1))"%(
        U,W,ub,gs,ub-gs))

print("\n(4) THE FOLD ACTS ON REED-MULLER SPECTRA BY RESTRICTION")
def N(S,m,u): return sum(1 for q in S if (m&q)==m)%2
random.seed(3); ok=True; cnt=0
for u in (16,32,64):
    for _ in range(300):
        a=random.randrange(1,9)
        S=set(random.sample(range(u),a))
        S0={q for q in S if q<u//2}; S1={q-u//2 for q in S if q>=u//2}
        D=S0^S1
        for m in random.sample(range(u//2),6):
            ok &= (N(S,m,u)==N(D,m,u//2)); cnt+=1
    # and the ideal reading: S lift <=> f_S divisible by x^{u/2}+1 over F_2 <=> S0==S1 (square word)
print("   N^u_m(S) == N^{u/2}_m(S_0 XOR S_1) for m < u/2 : %s  (%d instances, u=16,32,64)"%(ok,cnt))
print("   => low-half spectrum of S = full spectrum of the folded XOR; lifts = square words w|w")
print("      = the cyclic ideal (x^{u/2}+1) in F_2[x]/(x^u - 1).")
