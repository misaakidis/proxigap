# Equal-product case: D = det[[1,1,1],[e1_i],[e2_i]] reduced mod Phi_n; need sum a^2 < r^(2/phi(n))... i.e. < 250.4 at n=128.
import random, itertools, sys
from collections import defaultdict
n=int(sys.argv[1]); h=n//2; N=int(sys.argv[2])
def red(mons):
    a=[0]*h
    for e,s in mons:
        e%=n
        if e>=h: a[e-h]-=s
        else: a[e]+=s
    return a
def D012(T):
    mons=[]
    for (i,j,s) in [(1,2,1),(2,0,1),(0,1,1),(2,1,-1),(0,2,-1),(1,0,-1)]:
        pairs=[T[j][0]+T[j][1],T[j][0]+T[j][2],T[j][1]+T[j][2]]
        for x in T[i]:
            for q in pairs: mons.append((x+q,s))
    return red(mons)
byprod=defaultdict(list)
for t in itertools.combinations(range(n),3): byprod[sum(t)%n].append(t)
cls=byprod[0]
worst=(0,)
# random + "small exponent" biased sampling
for it in range(N):
    if it%2: pool=[t for t in cls if max(t)<24 or min(t)>n-24] or cls
    else: pool=cls
    T=random.sample(pool,3)
    if len(set(T[0])|set(T[1])|set(T[2]))<9: continue
    a=D012(T); s2=sum(x*x for x in a)
    if s2>worst[0]: worst=(s2,T,sum(abs(x) for x in a),max(abs(x) for x in a))
print(n,"worst sum a^2:",worst)
