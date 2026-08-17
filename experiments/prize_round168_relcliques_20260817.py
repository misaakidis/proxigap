import sys
from itertools import product
from collections import defaultdict, Counter
sys.path.insert(0,"experiments")
from prize_round111_selfreciprocal_20260816 import setup, is_prime
n=32; h=16
p=next(c for c in range(10**6,10**6+200000) if c%32==1 and is_prime(c))
alpha,_=setup(n,p); pw=[pow(int(alpha),i,p) for i in range(h)]
TMAX=36
def half(idxs):
    # all vectors on these coords, entries {-2..2}, norm^2 <= TMAX -> dict syndrome -> Counter(norm)
    D=defaultdict(Counter)
    for vals in product((-2,-1,0,1,2), repeat=len(idxs)):
        nn=sum(v*v for v in vals)
        if nn>TMAX: continue
        syn=sum(pw[i]*v for i,v in zip(idxs,vals))%p
        D[syn][nn]+=1
    return D
Lo=half(range(0,8)); Hi=half(range(8,16))
R=Counter()
for syn,cl in Lo.items():
    match=Hi.get((-syn)%p)
    if not match: continue
    for na,ca in cl.items():
        for nb,cb in match.items():
            if na+nb<=TMAX: R[na+nb]+=ca*cb
R[0]-=1  # remove zero vector
Rh={nn:c//2 for nn,c in R.items() if nn>0}  # one per +-
print(f"n={n}, p={p}, certificate ||d||^2 >= {p**(1/8):.2f}")
print("relation shells (norm^2:count):", dict(sorted(Rh.items())))
meas={2:1,3:1,4:2,5:3,6:5,7:9,8:14}
print(f"{'m':>3} {'4m':>4} {'R(4m)':>8} {'1+R(4m)':>9} {'measured':>9} {'looseness':>10}")
for m in range(2,9):
    Rt=sum(c for nn,c in Rh.items() if nn<=4*m)
    print(f"{m:>3} {4*m:>4} {Rt:>8} {1+Rt:>9} {meas[m]:>9} {(1+Rt)/meas[m]:>9.1f}x")
