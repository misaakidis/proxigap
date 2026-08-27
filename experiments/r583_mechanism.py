from math import comb
def N(h,j):
    tot=comb(h,j); i=1
    while 2**i<=h:
        M=2**i
        if j%M==0: tot += (M//2)*((-1)**(j//M))*comb(h//M, j//M)
        i+=1
    assert tot%h==0
    return tot//h
print("CLAIM:  sum_j N(h,j) t^j  ==  (1+t)^{h-1}  (mod 2),  h = 2^k")
for k in range(2,8):
    h=2**k
    lhs=[N(h,j)%2 for j in range(h)]          # j = 0..h-1
    rhs=[comb(h-1,j)%2 for j in range(h)]     # (1+t)^{h-1}
    print("  h=%3d : match %s | all coefficients odd: %s | N(h,h) = %d (the full set)"
          %(h, lhs==rhs, all(v==1 for v in lhs), N(h,h)))
print("""
  WHY:  h-1 = 2^k - 1 is ALL ONES in binary, so by Lucas every C(h-1,j) is odd.
        The constant coefficient of e_j is a sum of N(h,j) terms, each +-1,
        so its parity is N(h,j) -- odd for every j -- hence nonzero.""")
