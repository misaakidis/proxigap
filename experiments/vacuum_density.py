import itertools
def tnorm(v,mm):
    cur=v[:]
    while mm>1:
        neg=[(-1)**i*x for i,x in enumerate(cur)]
        r=[0]*(2*mm)
        for i,ai in enumerate(cur):
            if ai:
                for j,bj in enumerate(neg):
                    if bj: r[i+j]+=ai*bj
        pr=[r[i]-r[i+mm] for i in range(mm)]
        cur=[pr[2*i] for i in range(mm//2)]; mm//=2
    return cur[0]
m=16; units=0; total=0
# meet in middle is hard for norm; just sample 300k
import random; random.seed(1)
for _ in range(300000):
    v=[random.choice((-1,0,1)) for _ in range(m)]
    if not any(v): continue
    total+=1
    if abs(tnorm(v,m))==1: units+=1
print(f"m=16: sampled {total}, units (norm +-1): {units}  ({100*units/total:.4f}%)")
print(f"  vacuum density m=8: 4.634%  ->  m=16: {100*units/total:.4f}%  (unit rank grows as m/2, cube grows as 3^m)")
# rank of unit group vs log_3 of cube
import math
for mm in (8,16,128):
    rank=mm//2-1
    print(f"  m={mm}: unit rank {rank}, log_3(3^m)=m={mm}; expected vacuum log-density ~ -(m-rank)*c")
