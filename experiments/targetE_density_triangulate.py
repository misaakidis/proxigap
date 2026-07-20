import itertools, sympy
from collections import Counter

def maxM(p, s):
    g = sympy.primitive_root(p)
    zeta = pow(g, (p-1)//s, p)
    mu = [pow(zeta,k,p) for k in range(s)]
    cnt = Counter()
    for (a,b,c) in itertools.combinations(mu,3):    # distinct unordered triples
        e1 = (a+b+c) % p
        e2 = (a*b+a*c+b*c) % p
        cnt[(e1,e2)] += 1
    M = max(cnt.values())
    # excess/D3: R3 = sum over ORDERED = sum N^2; here use M-buckets: N=6M(distinct)+lower-order
    # approximate excess via sum M(M-1) (pairs of distinct triples sharing (u,v))
    exc = sum(m*(m-1) for m in cnt.values())
    return M, exc

def scan(s, pmax):
    rows=[]
    p = s+1
    while p < pmax:
        if p>s and sympy.isprime(p) and (p-1)%s==0:
            d=(p-1)//s
            if d>=2:
                M,exc = maxM(p,s)
                rows.append((d,p,M,exc, d%3, s%3))
        p += 1
    return rows

for s in [64,128]:
    print(f"\n=== s={s} (sqrt-regime d≈{int(s**1)}... prize d≈s={s}) ===")
    rows = scan(s, s*s*5 if s==64 else s*s+ s*40)  # cover d from 2 up past sqrt(p)~s
    # group into d-bands, show maxM range per band, check collapse
    rows.sort()
    print(" d      p      maxM   excess   d%3 s%3   d~sqrt?(d≈s means p≈s^2)")
    for (d,p,M,exc,d3,s3) in rows:
        tag = "PRIZE d~sqrt(p)" if s*0.5<=d<=s*2 else ("DEGEN d=2" if d==2 else "")
        print(f"{d:5d} {p:8d}  M={M:3d}  exc={exc:6d}   {d3}  {s3}   {tag}")
