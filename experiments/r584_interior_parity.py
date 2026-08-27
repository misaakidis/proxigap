import itertools
from collections import Counter
# A pair-free configuration is: a support S subset of Z/h (the addresses mod h), plus one sign
# per element (which half of the antipodal pair).  The constant coefficient's PARITY is
#     #{ j-subsets of S with sum = 0 mod h }   -- independent of the signs, as at the horizon.
# Horizon = S is ALL of Z/h (R583).  Question: for which proper S is it odd for every j?
def parities(S,h):
    out=[]
    for j in range(1,len(S)+1):
        c=sum(1 for A in itertools.combinations(S,j) if sum(A)%h==0)
        out.append(c%2)
    return out
for h in [8,16]:
    tot=allodd=0; bym=Counter(); okm=Counter()
    rng=range(h)
    for m in range(1,h+1):
        for S in itertools.combinations(rng,m):
            tot+=1; bym[m]+=1
            p=parities(S,h)
            if all(v==1 for v in p): allodd+=1; okm[m]+=1
    print("h=%2d : %d supports | all indices odd for %d (%.1f%%)"%(h,tot,allodd,100*allodd/tot))
    print("      by mass m -> (all-odd / total):", {m:"%d/%d"%(okm[m],bym[m]) for m in sorted(bym)})
