# Real form of the reflection case at level 4 (theta = 0, s = -1), derived by hand:
# p real, deg <= N/2-2, agrees with  A + gamma*B  on a set K of N/2+1 roots of T_N,
# A = T_{N/2}(X)/T_2(X), B = 2 T_{N/2+2}(X).  Delta(K) = [A]_K [XB]_K - [XA]_K [B]_K (divided differences).
import sys, itertools, math
import numpy as np
from mpmath import mp, mpf, cos, pi
mp.dps = 60
N = int(sys.argv[1])
th = [pi*(2*k+1)/(2*N) for k in range(N)]
X = [cos(t) for t in th]
A = [cos(N*t/2)/cos(2*t) for t in th]
B = [2*cos((N/2+2)*t) for t in th]
def dd(K, f):
    s = mpf(0)
    for k in K:
        d = mpf(1)
        for l in K:
            if l != k: d *= (X[k]-X[l])
        s += f[k]/d
    return s
XA = [x*a for x,a in zip(X,A)]; XB = [x*b for x,b in zip(X,B)]
zeros = 0; pos = 0; neg = 0; small = []
tot = 0
for K in itertools.combinations(range(N), N//2+1):
    tot += 1
    d = dd(K,A)*dd(K,XB) - dd(K,XA)*dd(K,B)
    if abs(d) < mpf(10)**(-30): zeros += 1
    elif d > 0: pos += 1
    else: neg += 1
    if abs(d) >= mpf(10)**(-30): small.append(abs(d))
print("N", N, "subsets", tot, "zeros", zeros, "pos", pos, "neg", neg, "min |Delta| nonzero", min(small), "max", max(small))
