import itertools, sympy, math
from collections import Counter

def maxM(p, s):
    g = sympy.primitive_root(p); zeta = pow(g,(p-1)//s,p)
    mu = [pow(zeta,k,p) for k in range(s)]
    cnt = Counter()
    for (a,b,c) in itertools.combinations(mu,3):
        cnt[((a+b+c)%p,(a*b+a*c+b*c)%p)] += 1
    return max(cnt.values())

# For each s, collect (rho=s/sqrt(p), maxM, v2(d), d%3). Then bin by rho and compare across s.
import collections
data = collections.defaultdict(list)
for s in [32,64,128]:
    p=s+1
    while p < s*s*3:
        if sympy.isprime(p) and (p-1)%s==0 and (p-1)//s>=2:
            rho = s/math.sqrt(p); M=maxM(p,s); d=(p-1)//s
            data[s].append((rho,M,d))
        p+=1

# print collapse: for rho bands, maxM per s
bands = [(0.7,1.4),(1.4,2.4),(2.4,3.6),(3.6,5.5),(5.5,9)]
print("rho-band       s=32        s=64        s=128    (maxM range per s; collapse if equal across s)")
for lo,hi in bands:
    cells=[]
    for s in [32,64,128]:
        Ms=[M for (r,M,d) in data[s] if lo<=r<hi]
        cells.append(f"{min(Ms)}-{max(Ms)}({len(Ms)})" if Ms else "  --  ")
    print(f"[{lo:.1f},{hi:.1f})   {cells[0]:>10}  {cells[1]:>10}  {cells[2]:>10}")

# cube-structure control: within the prize band rho in [0.7,2], does d%3==0 differ from d%3!=0?
print("\nCube-structure control (prize band rho<2): maxM by d%3")
for s in [32,64,128]:
    g0=[M for (r,M,d) in data[s] if r<2 and d%3==0]
    g1=[M for (r,M,d) in data[s] if r<2 and d%3!=0]
    f=lambda L:f"mean {sum(L)/len(L):.2f} max {max(L)}" if L else "--"
    print(f"  s={s}: d%3==0: {f(g0):22}  d%3!=0: {f(g1)}")
