# Honest test FIRST: are actual RS shell-lists distance-4 families in B-coordinates?
# Setup: F_p, evaluation domain = mu_n (n=2^kappa | p-1), code = RS[F,mu_n,k].
# A list element f at radius delta agrees with received word w on an agreement set S, |S| = t = n - e.
# In "B-coordinates" the ERROR support E = complement of agreement, and the pin theory works with
# B = complement of E within... actually B is the error-locator support (size b) at the SHELL.
# The cleanest faithful test: take the pin family (product-pin words) which ARE distance 4 (proved),
# then test whether ADDING genuine list elements from a real decoding instance can land at distance 2.
from itertools import combinations
import random

def isprime(m):
    if m<2: return False
    i=2
    while i*i<=m:
        if m%i==0: return False
        i+=1
    return True

def build(n):
    # smallest prime p = 1 mod n
    p=n+1
    while not isprime(p): p+=n
    g=2
    while pow(g,(p-1)//2,p)==1: g+=1
    w=pow(g,(p-1)//n,p)            # primitive n-th root
    dom=[pow(w,i,p) for i in range(n)]
    return p,dom

def rs_encode(coeffs,dom,p):
    return tuple(sum(c*pow(x,j,p) for j,c in enumerate(coeffs))%p for x in dom)

def agreement(a,b): return sum(1 for x,y in zip(a,b) if x==y)

# Small honest instance: n=16, k=8 (rate 1/2), find words at large agreement with a random received word
n=16; k=8
p,dom=build(n)
random.seed(0)
print("n=%d k=%d p=%d"%(n,k,p))
# enumerate a sample of codewords, pick a received word = a codeword + heavy error, collect the list
# at the shell radius. Then look at the SUPPORTS of agreement and their pairwise symmetric differences.
# Full RS list decoding is hard; instead test the STRUCTURAL claim directly on agreement supports:
# claim = any two agreement sets S1,S2 (each a valid list element's agreement, |S|=t) with |S1 Δ S2|=2
# must be "the same word" -- i.e. distance-2 collisions don't happen among genuine list elements.

# Generate many codewords, fix received = 0 vector (list = low-weight codewords), record agreement supports
# with the all-zero received word: agreement set = zero set of the codeword = complement of its support.
# Two codewords f,g: their zero-sets Z(f),Z(g). |Z(f) Δ Z(g)| = 2 means their supports differ in 2 places.
# A degree<k poly has >= n-k+1 ... a nonzero codeword has <= k-1 zeros. So |Z| <= k-1 = 7 < t. 
# That gives the LIST at radius > 1-rate. Let's just enumerate zero-sets of all codewords and check
# pairwise distance among those achieving the max number of zeros (the "shell").
maxzeros=k-1
from collections import defaultdict
zerofams=defaultdict(list)
count=0
# sample coeff vectors
for _ in range(200000):
    c=[random.randrange(p) for _ in range(k)]
    if all(x==0 for x in c): continue
    cw=rs_encode(c,dom,p)
    Z=frozenset(i for i,v in enumerate(cw) if v==0)
    if len(Z)==maxzeros:
        zerofams[len(Z)].append(Z)
    count+=1
Zs=list(set(zerofams[maxzeros]))
print("distinct max-zero (|Z|=%d) support-sets found: %d (from %d codewords)"%(maxzeros,len(Zs),count))
# pairwise distances
dists=defaultdict(int)
mind=99
for i in range(len(Zs)):
    for j in range(i+1,len(Zs)):
        d=len(Zs[i]^Zs[j]); dists[d]+=1; mind=min(mind,d)
print("min pairwise symmetric-difference among these agreement sets:",mind)
print("distance histogram (partial):",dict(sorted(dists.items())[:6]))
from math import lgamma, log2
from itertools import combinations
import random
def lC(n,k):
    if k<0 or k>n: return -1e18
    return (lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1))/0.6931471805599453

print("THE MECHANISM (elementary).  f,g distinct RS codewords, deg < k.  Received word w.")
print("  On S_f cap S_g both equal w, so f=g there; f-g nonzero deg <= k-1 has <= k-1 roots:")
print("      |S_f cap S_g| <= k-1.")
print("  Agreement sets have |S|=t, so  |S_f XOR S_g| = 2t - 2|S_f cap S_g| >= 2(t-k+1).")
print("  Error supports E = complement, same symmetric difference => distance >= 2(t-k+1). [P]\n")

print("(1) verify |S_f cap S_g| <= k-1 on a real instance, and that t=k+1 gives distance EXACTLY 4")
def isprime(m):
    i=2
    while i*i<=m:
        if m%i==0: return False
        i+=1
    return m>1
def build(n):
    p=n+1
    while not isprime(p): p+=n
    g=2
    while pow(g,(p-1)//2,p)==1: g+=1
    return p,[pow(pow(g,(p-1)//n,p),i,p) for i in range(n)]
n=16;k=8;p,dom=build(n)
random.seed(1)
# all nonzero codewords' zero-sets of size k-1=7 (agreement with w=0), t=7 here => t-k+1 = 0?? 
# w=0: agreement set = zero set, size <= k-1 = 7. For these, t=7, k=8, t-k+1 = 0 -> distance >= 0.
# So w=0 is degenerate (t<k). Use a real received word with t=k+1=9.
print("   (w=0 gives t=k-1<k, degenerate; the SHELL is t=k+1.)")
maxi=0
# find pairs of codewords agreeing on >= k+1 points with SOME word: take two codewords f,g and w on their overlap
seen=[]
for _ in range(4000):
    cf=[random.randrange(p) for _ in range(k)]
    cg=[random.randrange(p) for _ in range(k)]
    f=tuple(sum(c*pow(x,j,p) for j,c in enumerate(cf))%p for x in dom)
    g=tuple(sum(c*pow(x,j,p) for j,c in enumerate(cg))%p for x in dom)
    inter=sum(1 for a,b in zip(f,g) if a==b)
    maxi=max(maxi,inter)
print("   max |{x: f(x)=g(x)}| over 4000 random distinct codeword pairs: %d  (must be <= k-1 = %d): %s"%(
    maxi,k-1,maxi<=k-1))

print("\n(2) THE DISTANCE IS >> 4 AT THE FLAGSHIP.  t = 528385, k = 2^19 = 524288.")
n=2**20;k=2**19;t=528385
d=2*(t-k+1)
print("   distance >= 2(t-k+1) = %d   (b = e = n-t = %d)"%(d,n-t))
print("   pairwise error-support intersection <= n - 2t + k - 1 = %d"%(n-2*t+k-1))

print("\n(3) THE PACKING BOUND THIS YIELDS, at the flagship, vs budget 2^128")
e=n-t; I=n-2*t+k-1     # max pairwise intersection of error supports
# packing: each (I+1)-subset in <= 1 member  => |list| <= C(n,I+1)/C(e,I+1)
for J in [I+1]:
    bound=lC(n,J)-lC(e,J)
    print("   |list| <= C(n,I+1)/C(e,I+1) = 2^%.2f      [I+1 = %d]"%(bound,J))
print("   budget = 2^128.  gap = %.1f bits"%(lC(n,I+1)-lC(e,I+1)-128))
print("   ALSO the Singleton/Johnson list bound at these params (annealed C(n,t)*p^{k-t}):")
print("      log2 E[Lambda] = 256*(k-t) + C(n,t) = %.1f  (banked -312.5)"%(256*(k-t)+lC(n,t)))

print("\n(4) THE SAME AT THE SHELL RUNG u=256 (where the pin family lives, t=k+1 EXACTLY)")
u=256; ks=128; ts=129; es=u-ts; ds=2*(ts-ks+1)
print("   u=%d k=%d t=%d: distance >= 2(t-k+1) = %d  -> EXACTLY 4 (t=k+1). Graham-Sloane regime. [P]"%(
    u,ks,ts,ds))
print("   I = u-2t+k-1 = %d, so pairwise intersection <= %d, packing each %d-subset once:"%(
    u-2*ts+ks-1,u-2*ts+ks-1,u-2*ts+ks))
J=u-2*ts+ks
print("   |list| <= C(256,%d)/C(%d,%d) = 2^%.2f   vs GS family C(256,127)/256 = 2^243.66"%(
    J,es,J,lC(u,J)-lC(es,J)))
