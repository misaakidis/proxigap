import numpy as np, itertools
from math import exp, pi, sqrt
rng=np.random.default_rng(11)
print("A = ker(phi1 mod m1), B = ker(phi2 mod m2), gcd(m1,m2)=1 so A+B = Z^d exactly.")
print("Testing   rho_s(A) rho_s(B)  <=  rho_{s*sqrt2}(Z^d) * rho_{s/sqrt2}(A cap B)")
worst=0.0; bad=0; n=0
for trial in range(4000):
    d=int(rng.integers(1,5)); s=float(rng.uniform(0.5,1.6))
    m1,m2 = int(rng.choice([3,4,5,7,8,9])), int(rng.choice([3,4,5,7,8,9]))
    from math import gcd
    if gcd(m1,m2)!=1: continue
    a=rng.integers(0,m1,size=d); b=rng.integers(0,m2,size=d)
    if not a.any() or not b.any(): continue
    R=max(9, int(6*max(m1,m2)*s))
    R=min(R, 40 if d<=2 else (14 if d==3 else 9))
    pts=np.array(list(itertools.product(range(-R,R+1),repeat=d)))
    q2=(pts.astype(float)**2).sum(axis=1)
    inA=(pts@a)%m1==0; inB=(pts@b)%m2==0; inC=inA&inB
    w  =np.exp(-pi*q2/s**2)
    w2 =np.exp(-pi*q2/(s*sqrt(2))**2)
    wh =np.exp(-pi*q2/(s/sqrt(2))**2)
    lhs=w[inA].sum()*w[inB].sum()
    rhs=w2.sum()*wh[inC].sum()
    n+=1; worst=max(worst, lhs/rhs)
    if lhs>rhs*(1+1e-9): bad+=1
print(f"  trials {n}:  violations {bad};  max LHS/RHS = {worst:.6f}")
# and the sharper same-width variant, for comparison
worst2=0.0; bad2=0
for trial in range(2000):
    d=int(rng.integers(1,5)); s=float(rng.uniform(0.5,1.6))
    m1,m2 = int(rng.choice([3,4,5,7,8,9])), int(rng.choice([3,4,5,7,8,9]))
    from math import gcd
    if gcd(m1,m2)!=1: continue
    a=rng.integers(0,m1,size=d); b=rng.integers(0,m2,size=d)
    if not a.any() or not b.any(): continue
    R=min(max(9,int(6*max(m1,m2)*s)), 40 if d<=2 else (14 if d==3 else 9))
    pts=np.array(list(itertools.product(range(-R,R+1),repeat=d)))
    q2=(pts.astype(float)**2).sum(axis=1)
    inA=(pts@a)%m1==0; inB=(pts@b)%m2==0; inC=inA&inB
    w=np.exp(-pi*q2/s**2)
    lhs=w[inA].sum()*w[inB].sum(); rhs=w.sum()*w[inC].sum()
    worst2=max(worst2,lhs/rhs)
    if lhs>rhs*(1+1e-9): bad2+=1
print(f"  same-width form rho_s(A)rho_s(B) <= rho_s(Z^d)rho_s(A cap B):"
      f"  violations {bad2}, max ratio {worst2:.6f}")
