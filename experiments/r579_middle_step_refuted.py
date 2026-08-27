import itertools
from collections import Counter
from math import comb
def scan(h,j,m):
    S=[];sym=0
    for p in itertools.combinations(range(h),m):
        c=Counter(sum(s)%h for s in itertools.combinations(p,j))
        if all(v%2==0 for v in c.values()):
            S.append(p)
            if set((x+h//2)%h for x in p)==set(p): sym+=1
    return S,sym
print("is the claim ODD-j specific?   (all solutions h/2-symmetric?)")
for (h,j,m) in [(16,3,10),(16,3,12),(16,5,8),(16,5,10),(16,7,8),(16,7,10),
                (16,4,8),(16,6,8),(16,6,10),(8,3,6),(8,5,6)]:
    if comb(m,j)%2:
        print("   h=%2d j=%d m=%2d : C(m,j) odd"%(h,j,m)); continue
    S,sym=scan(h,j,m)
    tag = "ALL symmetric" if len(S)==sym else ("COUNTEREXAMPLES: %d of %d"%(len(S)-sym,len(S)))
    print("   h=%2d j=%d m=%2d : %5d solutions | %s"%(h,j,m,len(S),tag if S else "none"))
# verify the j=4 counterexample by hand
p=(0,1,2,3,4,6,11,13); h=16; j=4
c=Counter(sum(s)%h for s in itertools.combinations(p,j))
print("\n verify (0,1,2,3,4,6,11,13) h=16 j=4 : multiplicities all even?", all(v%2==0 for v in c.values()),
      "| h/2-symmetric?", set((x+8)%16 for x in p)==set(p))
