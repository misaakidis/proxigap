from math import comb
# N(h,j) = #{ j-subsets of [0,h) with subset-sum = 0 mod h }.
# The constant coefficient of e_j is a sum of N(h,j) terms each +-1, so its parity is N(h,j) mod 2.
def N(h,j):
    # (1/h) [ C(h,j) + sum_{i>=1, 2^i | j} 2^{i-1} (-1)^{j/2^i} C(h/2^i, j/2^i) ]
    tot=comb(h,j); i=1
    while 2**i<=h:
        M=2**i
        if j%M==0 and h%M==0:
            tot += (M//2)*((-1)**(j//M))*comb(h//M, j//M)
        i+=1
    assert tot%h==0, (h,j,tot)
    return tot//h
print(" h    j : N(h,j)          odd?")
for k in [3,4,5]:
    h=2**k
    for j in range(1,h):
        n=N(h,j)
        print("%3d %4d : %-16d %s"%(h,j,n,"ODD" if n%2 else "even  <-- coefficient could vanish"))
    print()
