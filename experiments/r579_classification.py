import itertools
from collections import Counter
h,j,m=16,3,10
S=[]
for p in itertools.combinations(range(h),m):
    c=Counter(sum(s)%h for s in itertools.combinations(p,j))
    if all(v%2==0 for v in c.values()): S.append(set(p))
E=set(range(0,h,2)); O=set(range(1,h,2))
def described(Y):
    for full,other in ((E,O),(O,E)):
        if full<=Y:
            extra=sorted(Y-full)
            if len(extra)==2 and (extra[1]-extra[0])%4==0: return True
    return False
print("h=16 j=3 m=10 : %d solutions ; matching 'full parity class + 2 points of the other class with difference = 0 mod 4' : %d"
      %(len(S), sum(1 for Y in S if described(Y))))
# predicted count
cnt=0
for full,other in ((E,O),(O,E)):
    ot=sorted(other)
    for a,b in itertools.combinations(ot,2):
        if (b-a)%4==0: cnt+=1
print("  predicted count 2 x #(pairs in a class with difference divisible by 4) =",cnt)
# and: how strong a filter is it?
from math import comb
print("  filter strength: %d of C(16,10)=%d  =  1 in %.0f"%(len(S),comb(16,10),comb(16,10)/len(S)))
print("\n  upstairs at n=32: each Y lifts by ONE BIT per point -> %d x 2^10 = %d configurations to decide"
      %(len(S),len(S)*1024))
