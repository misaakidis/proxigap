import random, math
import numpy as np
random.seed(11)

m=128; u=256; w=16
# Delta = sum_{d!=0} Atilde(d)^2, negacyclic autocorrelation at order-256 root
def delta(sup,sg):
    acc=[0]*m
    for i in range(w):
        for j in range(w):
            if i==j: continue
            e=(sup[i]-sup[j])%u
            d=e%m
            s=1 if e<m else -1
            acc[d]+=s*sg[i]*sg[j]
    return sum(a*a for a in acc[1:])

# ---- 1. sampling: E[Delta] = w(w-1) = 240 identity + tail ----
S=200000
vals=np.empty(S)
for r in range(S):
    sup=random.sample(range(m),w)
    sg=[random.choice((1,-1)) for _ in range(w)]
    vals[r]=delta(sup,sg)
print(f"random weight-16 ternary, m=128, {S} samples:")
print(f"  mean Delta = {vals.mean():.2f}   (identity predicts w(w-1) = {w*(w-1)})")
print(f"  std = {vals.std():.1f}   min = {vals.min():.0f}   quantiles 1/5/50/95%: "
      f"{np.percentile(vals,1):.0f}/{np.percentile(vals,5):.0f}/{np.percentile(vals,50):.0f}/{np.percentile(vals,95):.0f}")
for D in (151,71,19):
    frac=(vals<=D).mean()
    print(f"  P[Delta <= {D:3d}] = {frac:.5f}"+("" if frac else f"   (0 of {S})"))
