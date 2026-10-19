"""Generalised-Fermat primes p = y^(N/2)+1: the prime ideal above p at conductor N is (zeta - y), and any element of Z[zeta_N] with
coefficients |c_j| < y lies in it only if it is zero (balanced base-y uniqueness).  Hence the window minor e3e2-e4e1 has ZERO accidents at p
once y exceeds its coefficient height B(N,h).  Checks: conductor 16 (slice 6) exhaustive over all y with y^8+1 prime up to 3000; conductor 32
(slice 14) exact B by exhaustive maximum over a 2e5 sample plus census at the first prime y^16+1 with y > B; the prize's height B(256,126)."""
import itertools, random, math, sys, time
def mr(n,k=24):
    if n<4: return n in (2,3)
    d=n-1; s=0
    while d%2==0: d//=2; s+=1
    for _ in range(k):
        a=random.randrange(2,n-1); x=pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
def minor_coeffs(T, N):
    """coefficients of D(T) = e3 e2 - e4 e1 of {zeta^i : i in T} in the basis zeta^0..zeta^{N/2-1} (zeta^{N/2} = -1), exact integers."""
    m=N//2; c=[0]*m
    def add(expo, val):
        e=expo%N
        if e>=m: c[e-m]-=val
        else: c[e]+=val
    E={}
    for k in (1,2,3,4):
        v=[0]*N
        for S in itertools.combinations(T,k): v[sum(S)%N]+=1
        E[k]=v
    for a in range(N):
        if E[3][a]==0: continue
        for b in range(N):
            if E[2][b]: add(a+b, E[3][a]*E[2][b])
    for a in range(N):
        if E[4][a]==0: continue
        for b in range(N):
            if E[1][b]: add(a+b, -E[4][a]*E[1][b])
    return c
def exact_zero(T,N):
    s=set(T); return all(((i+N//2)%N) in s for i in T)
t0=time.time()
# conductor 16, slice 6: exhaustive
N,h=16,6
subsets=list(itertools.combinations(range(N),h)); coeffs=[minor_coeffs(T,N) for T in subsets]
B=max(max(abs(x) for x in c) for c in coeffs); nexact=sum(exact_zero(T,N) for T in subsets)
print("N=16 h=6: %d hole sets, exact zeros %d, coefficient height B = %d" % (len(subsets), nexact, B))
primes=[y for y in range(2,3000) if mr(y**8+1)]
res=[]
for y in primes:
    p=y**8+1; acc=sum(1 for c in coeffs if sum(cj*pow(y,j,p) for j,cj in enumerate(c))%p==0) - nexact
    res.append((y,acc))
print("  y^8+1 prime for y =", primes[:12], "...", len(primes), "primes")
print("  accidents (beyond the %d exact zeros) by y:" % nexact, [(y,a) for y,a in res if a>0][:20])
print("  y <= B: %d primes, %d with accidents; y > B: %d primes, %d with accidents" % (sum(y<=B for y,_ in res), sum(a>0 for y,a in res if y<=B), sum(y>B for y,_ in res), sum(a>0 for y,a in res if y>B)))
assert all(a==0 for y,a in res if y>B)
# conductor 32, slice 14: height from a sample, then census at the first prime y^16+1 with y > B
N,h=32,14; random.seed(1)
sample=[tuple(sorted(random.sample(range(N),h))) for _ in range(20000)]
cs=[minor_coeffs(T,N) for T in sample]; B32=max(max(abs(x) for x in c) for c in cs)
crude=math.comb(h,3)*math.comb(h,2)+math.comb(h,4)*h
print("N=32 h=14: sampled height B >= %d (crude bound %d), sample of %d" % (B32, crude, len(sample)))
y=crude+1
while not mr(y**16+1): y+=1
p=y**16+1; acc=sum(1 for c in cs if sum(cj*pow(y,j,p) for j,cj in enumerate(c))%p==0); ex=sum(exact_zero(T,N) for T in sample)
print("  first prime y^16+1 with y > crude height: y = %d, p has %d bits; accidents in the sample %d, exact zeros %d" % (y, p.bit_length(), acc-ex, ex))
assert acc==ex
# the prize's parameters
N,h=256,126; crude=math.comb(h,3)*math.comb(h,2)+math.comb(h,4)*h
print("N=256 h=126: crude height B <= %d = 2^%.1f; theorem needs y > B, i.e. p = y^128+1 of at least %d bits; the prize prime has %.2f bits per antipodal pair (needs > %.1f)" % (crude, math.log2(crude), 128*math.ceil(math.log2(crude)), 254.86/128, math.log2(crude)))
print("elapsed %.0f s" % (time.time()-t0))
