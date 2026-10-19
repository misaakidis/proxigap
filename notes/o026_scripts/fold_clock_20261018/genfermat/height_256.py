"""Coefficient height of the window minor at the prize's conductor: sampled maximum of |c_j| over hole sets T of mu_256, |T| = 126, and the
smallest generalised-Fermat prime y^128 + 1 with y above the sampled height (sieve on primes q = 1 mod 256, then Miller-Rabin).  ~2 min."""
import numpy as np, random, math, time, sys
def mr(n,k=16):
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
N,h=256,126; m=N//2; rng=np.random.default_rng(7); t0=time.time()
def coeffs(T):
    E=np.zeros((5,N),dtype=np.int64); E[0,0]=1
    for i in T:
        for k in range(4,0,-1): E[k]+=np.roll(E[k-1],i)
    def cyc(a,b):   # cyclic convolution mod x^N - 1, exact in int64 (entries < 2^31 * 2^31 * 256 would overflow; use object for safety)
        fa=np.fft.rfft(a.astype(float)); fb=np.fft.rfft(b.astype(float)); return np.rint(np.fft.irfft(fa*fb,N)).astype(np.int64)
    D=cyc(E[3],E[2])-cyc(E[4],E[1])
    return D[:m]-D[m:]          # zeta^{j+128} = -zeta^j
# exactness check of the fft route on a few T against object-dtype convolution
def coeffs_exact(T):
    E=np.zeros((5,N),dtype=object); E[0,0]=1
    for i in T:
        for k in range(4,0,-1): E[k]=E[k]+np.roll(E[k-1],i)
    def cyc(a,b): return np.array([sum(a[i]*b[(j-i)%N] for i in range(N)) for j in range(N)],dtype=object)
    D=cyc(E[3],E[2])-cyc(E[4],E[1]); return [int(x) for x in (D[:m]-D[m:])]
for _ in range(3):
    T=sorted(rng.choice(N,h,replace=False)); assert list(coeffs(T))==coeffs_exact(T)
B=0; typ=[]
for n in range(20000):
    T=sorted(rng.choice(N,h,replace=False)); c=coeffs(T); B=max(B,int(np.abs(c).max())); typ.append(float(np.sqrt((c.astype(float)**2).mean())))
print("N=256 h=126: sampled height B >= %d = 2^%.2f over 20000 hole sets; typical rms coefficient 2^%.2f; crude bound 2^31.8  (%.0f s)" % (B, math.log2(B), math.log2(np.mean(typ)), time.time()-t0))
# antipodal-rich sets (near-exact) may have larger coefficients: sample with 60 forced pairs
B2=0
for n in range(3000):
    pairs=rng.choice(m,60,replace=False); rest=[i for i in range(N) if i%m not in set(pairs)]
    T=sorted(list(pairs)+list(pairs+m)+list(rng.choice(rest,6,replace=False))); c=coeffs(T); B2=max(B2,int(np.abs(c).max()))
print("  near-exact sample (60 pairs + 6 singles): height >= %d = 2^%.2f" % (B2, math.log2(max(B2,1))))
Bs=max(B,B2); y=Bs+1
small=[q for q in range(257,200000,256) if all(q%t for t in range(2,int(q**.5)+1))]
tested=0
while True:
    if any(pow(y,128,q)==q-1 for q in small): y+=1; continue
    tested+=1
    if mr(y**128+1): break
    y+=1
print("smallest generalised-Fermat prime y^128+1 with y > sampled height: y = %d, p = y^128+1 has %d bits (%d Miller-Rabin tests, %.0f s)" % (y, (y**128+1).bit_length(), tested, time.time()-t0))
