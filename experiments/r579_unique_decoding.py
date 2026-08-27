import itertools
from collections import Counter
from math import comb
def all_even(pts,j,h):
    c=Counter(sum(s)%h for s in itertools.combinations(pts,j))
    return all(v%2==0 for v in c.values())
print("m distinct points in Z/h, EVERY j-subset sum of even multiplicity?")
for h in [8,16]:
    for j in [1,2,3]:
        for m in range(2,7):
            if comb(m,j)%2: continue
            hits=[p for p in itertools.combinations(range(h),m) if all_even(p,j,h)]
            print("  h=%2d j=%d m=%d : %s%s"%(h,j,m,("NONE" if not hits else "%d solutions"%len(hits)),
                  ("" if not hits else "  e.g. "+str(hits[0]))))
