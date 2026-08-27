import itertools
from collections import Counter
# how many triples contribute to each coordinate of e_3(U) ?  a coordinate with exactly ONE
# contributing triple is a bare product (+-1) -- certifiable with no counting.
for h in [4,8,16,32]:
    n=2*h; cnt=Counter()
    for a,b,c in itertools.combinations(range(h),3):
        cnt[(a+b+c)%h]+=1        # coordinate index is (a+b+c) mod h, sign from the mod-2h class
    ones=[c for c in range(h) if cnt[c]==1]
    print("h=%2d : contributions per coordinate  min=%d  max=%d | coordinates with exactly ONE triple: %s"
          %(h,min(cnt[c] for c in range(h)),max(cnt.values()),ones if ones else "NONE"))
