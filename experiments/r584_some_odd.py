import itertools
from collections import Counter
# CORRECTED question: e_j != 0 if SOME coordinate has odd parity.
# coordinate c parity = #{ j-subsets of S with sum = c mod h } mod 2.  Sum over c = C(m,j).
def some_odd(S,h,j):
    cnt=[0]*h
    for A in itertools.combinations(S,j): cnt[sum(A)%h]^=1
    return any(cnt)
for h in [8,16]:
    fails=Counter(); tot=Counter()
    for m in range(1,h+1):
        for S in itertools.combinations(range(h),m):
            for j in range(1,m+1):
                tot[(m,j)]+=1
                if not some_odd(S,h,j): fails[(m,j)]+=1
    bad=sum(fails.values()); alln=sum(tot.values())
    print("h=%2d : (support, index) pairs %d | ALL coordinates even in %d (%.2f%%)"%(h,alln,bad,100*bad/alln))
    if bad:
        worst=sorted(fails.items(), key=lambda kv:-kv[1])[:8]
        print("      worst (m,j): ", [(k,"%d/%d"%(v,tot[k])) for k,v in worst])
    # is C(m,j) odd a sufficient explanation?
    from math import comb
    unexplained=sum(v for (m,j),v in fails.items() if comb(m,j)%2==1)
    print("      of those, with C(m,j) ODD (would contradict Lucas):", unexplained)
