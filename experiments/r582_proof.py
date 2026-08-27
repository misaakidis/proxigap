import itertools
def delta0(eps,h):
    n=2*h; d=0
    for a,b,c in itertools.combinations(range(h),3):
        s=(a+b+c)%n; sg=eps[a]*eps[b]*eps[c]
        if s==0: d+=sg
        elif s==h: d-=sg
    return d
for h in [4,8,16]:
    vals=set(); alloff=True
    for eps in itertools.product([1,-1],repeat=h):
        d=delta0(eps,h); vals.add(d%2)
        if d%2==0: alloff=False
    pred=(h-1)*(h-2)//6
    print("h=%2d : delta_0 parities seen %s | predicted count N_h+N_2h = (h-1)(h-2)/6 = %d (odd: %s) | all odd: %s"
          %(h,sorted(vals),pred,pred%2==1,alloff))
print("\n closed form check, h = 2^k :  (h-1)(h-2)/6 = (2^k-1)(2^{k-1}-1)/3")
for k in range(2,20):
    h=2**k; a=(h-1)*(h-2)//6; b=(2**k-1)*(2**(k-1)-1)//3
    assert a==b
    if a%2==0: print("   EVEN at k=%d !!"%k)
print("   matches and ODD for k = 2..19  (product of two odds, divided by odd 3)")
