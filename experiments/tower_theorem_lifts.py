import itertools, collections
from math import comb
def run(u,a):
    half=u//2
    def addvec(exps):
        v=[0]*half
        for e in exps:
            e%=u
            if e<half: v[e]+=1
            else: v[e-half]-=1
        return tuple(v)
    # fully-paired ("lifted") a-subsets: choose a/2 antipodal pairs
    assert a%2==0
    pairs=[(i,i+half) for i in range(half)]
    cnt=collections.Counter()
    for Q in itertools.combinations(range(half),a//2):
        A=[]
        for i in Q: A+=[i,i+half]
        cnt[(sum(A)%u, addvec(A))]+=1
    P0=a//2; P1=half-P0
    pred=comb(half,P0)//half
    print(f"u={u:4d} a={a:3d}: lifted classes  max={max(cnt.values()):8d}  min={min(cnt.values()):8d}"
          f"  predicted C(u/2,u/4-1)/(u/2)={pred:8d}   P1={P1} (odd={P1%2==1})"
          f"   rung-{half} shell C({half},{P0})/{half}={comb(half,P0)//half}")
for (u,a) in [(16,6),(32,14),(64,30),(128,62)]:
    run(u,a)
