#!/usr/bin/env python3
"""Does M_4/(24 n^4) stay bounded, or grow like n/24?  The decisive separation, at n=128,256.

THE QUESTION.  Two candidate laws for M_4 = (1/p^2) sum_{u,v}|S(u,v)|^{2*4}:
    GAUSSIAN / diagonal-dominated:  24 n^4          -> ratio M_4/(24n^4) ~ const
    GENERIC sparse set (Mansfield-Mudgal expected order n^{2s-3} = n^5)
                                                     -> ratio ~ c n / 24, GROWING
At n = 64 they differ by only n/24 = 2.7, which is why the exhaustive run could not
separate them.  At n = 128 the gap is 5.3 and at n = 256 it is 10.7.

WHY SAMPLING IS LEGITIMATE HERE.  The whole question is whether a RATIO GROWS, so an
unbiased estimate with a few percent error settles it.  For fixed v, S(.,v) is the
length-p DFT of f_v(x) = e_p(v x^2) 1_{mu_n}(x), so ONE FFT gives the exact |S(u,v)| for
EVERY u.  Sampling random v and averaging over all u is therefore unbiased, and exact in u.
Heavy tail check: if |S|^2 ~ Exp(mean n) then |S|^8 has relative sd sqrt(8!-4!^2)/4! = 8.3,
so N samples give relative error 8.3/sqrt(N); a few hundred v values times p gives N ~ 10^7
and sub-percent error.

THE FREE VALIDATION.  M_1 must come out exactly n and M_2 exactly 2n^2 - n (both proved).
If the sampler reproduces those to sub-percent, its M_4 is trustworthy.
"""
import numpy as np, sys
from math import sqrt

def pf(x):
    f,d=[],2
    while d*d<=x:
        while x%d==0: f.append(d); x//=d
        d+=1
    if x>1: f.append(x)
    return f

def isprime(p):
    if p<2: return False
    for d in range(2,int(p**0.5)+1):
        if p%d==0: return False
    return True

def legal(n,k=1):
    out,p=[],n*n
    while len(out)<k and p<=4*n*n:
        if p%n==1 and isprime(p): out.append(p)
        p+=1
    return out

def mun(n,p):
    for c in range(2,p):
        if all(pow(c,(p-1)//q,p)!=1 for q in set(pf(p-1))):
            z=pow(c,(p-1)//n,p)
            xs=np.array([pow(z,j,p) for j in range(n)],dtype=np.int64)
            if len(set(xs.tolist()))==n: return xs
    raise RuntimeError

def sampled_moments(n,p,nv,seed=0):
    xs=mun(n,p); x2=(xs*xs)%p
    E=np.exp(2j*np.pi*np.arange(p)/p)
    rng=np.random.default_rng(seed)
    vs=rng.choice(p,size=min(nv,p),replace=False)
    s=np.zeros(5); cnt=0
    f=np.empty(p,dtype=np.complex128)
    for v in vs:
        f[:]=0
        np.add.at(f,xs,E[(int(v)*x2)%p])
        A2=np.abs(np.fft.fft(f))**2
        t=np.ones_like(A2)
        for k in range(1,5):
            t=t*A2; s[k]+=t.sum()
        cnt+=p
    return [s[k]/cnt for k in range(1,5)], cnt

print("="*100)
print("M_4/(24 n^4): does it stay ~1 (Gaussian) or grow like n/24 (generic n^5)?")
print("="*100)
print(f"{'n':>5} {'p':>8} {'#samples':>11} {'M1/n':>8} {'M2/(2n^2-n)':>12} {'M3/(6n^3)':>10}"
      f" {'M4/(24n^4)':>11} {'generic pred':>13} {'verdict':>10}")
for n,nv in ((8,None),(16,None),(32,None),(64,400),(128,300),(256,200)):
    ps=legal(n,1)
    if not ps: 
        print(f"{n:>5}   no legal prime found in [n^2,4n^2]"); continue
    p=ps[0]
    nvv = p if nv is None else min(nv,p)
    M,cnt=sampled_moments(n,p,nvv,seed=n)
    M1,M2,M3,M4=M
    r=M4/(24*n**4)
    gen=n/24.0
    verdict = "Gaussian" if r < 0.3*gen or gen < 2 else ("GENERIC" if r > 0.5*gen else "between")
    print(f"{n:>5} {p:>8} {cnt:>11} {M1/n:>8.5f} {M2/(2*n*n-n):>12.5f} {M3/(6*n**3):>10.5f}"
          f" {r:>11.5f} {gen:>13.3f} {verdict:>10}")
    sys.stdout.flush()
print("\nM1/n and M2/(2n^2-n) must both be 1.00000 -- they are proved. They validate the sampler.")
print("If M4/(24n^4) stays near 1 while n/24 reaches 10.7 at n=256, the generic n^5 law is DEAD")
print("for mu_n, and the factor-n multiplicative suppression is real over a 32-fold range in n.")
