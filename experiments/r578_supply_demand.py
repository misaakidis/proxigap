from math import comb

# vanishing e_j = 0 demands a PERFECT MATCHING of the C(m,j) subsets, each matched pair (A,B)
# satisfying  prod_{A} z / prod_{B} z = -1 , i.e. chi_A - chi_B lies in ONE coset of the
# relation lattice R = ker(Z^m -> <z_1..z_m>), index d <= n.
# Pairs with |A cap B| = j-1 (r=1) are instantly dead (they force an antipodal pair, B148).
# SUPPLY (heuristic, equidistribution): number of usable (A,B) pairs whose difference vector
# lands in that coset  ~  sum_{r>=2} C(m,r)C(m-r,r)*C(m-2r,j-r) / d
# DEMAND: C(m,j)/2 disjoint pairs.

def supply(m,j,d):
    s=0
    for r in range(2,j+1):
        if 2*r<=m:
            s += comb(m,r)*comb(m-r,r)*comb(m-2*r,j-r)
    return s/d
def demand(m,j): return comb(m,j)/2

print("j = 3, conductor n (d = n):   ratio = supply/demand   (<1 => heuristically impossible)")
print("  m  |    n=32     n=64    n=128    n=256   | demand")
for m in [6,10,14,18,22,26,30,34,38,42,50,60,80,100,128]:
    row=[]
    for n in [32,64,128,256]:
        if m> n//2: row.append("   -   "); continue
        row.append("%7.2f"%(supply(m,3,n)/demand(m,3)))
    print(" %3d | %s | %6d"%(m,"".join(row),demand(m,3)))

print("\n  cross-check against CLOSED cells (should not contradict): ")
for (m,n) in [(6,16),(6,32),(6,64),(10,32),(10,64),(14,64)]:
    print("   m=%2d n=%3d : ratio %.2f  (closed by B166/B167 certificates)"%(m,n,supply(m,3,n)/demand(m,3)))

print("\n  where the count first FAILS to bite, per conductor:")
for n in [32,64,128,256]:
    ms=[m for m in range(6,n//2+1,4) if supply(m,3,n)/demand(m,3)>=1]
    print("   n=%3d : ratio >= 1 first at m = %s"%(n, ms[0] if ms else "never"))
