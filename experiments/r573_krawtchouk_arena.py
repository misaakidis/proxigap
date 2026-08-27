from math import comb, isqrt
def K(j,m,s):  # [t^j](1-t)^s(1+t)^(m-s)
    return sum((-1)**i*comb(s,i)*comb(m-s,j-i) for i in range(0,j+1))
def roots(j,m): return [s for s in range(m+1) if K(j,m,s)==0]

print("=== s=1 is a root  <=>  m = 2j ? ===")
bad=[(j,m) for j in range(2,40) for m in range(j,200) if (K(j,m,1)==0) != (m==2*j)]
print("  counterexamples:", bad if bad else "none (j<40, m<200)")

print("\n=== j=2: integer roots exist <=> m is a perfect square ? ===")
bad=[m for m in range(2,400) if (len(roots(2,m))>0) != (isqrt(m)**2==m)]
print("  counterexamples:", bad if bad else "none (m<400)")
print("  e.g. m=36 roots:", roots(2,36), " m=49:", roots(2,49))

print("\n=== j=3, RESIDUE masses m=2 mod 4, 10<=m<=128: integer roots ===")
extra=[]
for m in range(10,129,4):
    r=roots(3,m)
    if r!=[m//2]: extra.append((m,r))
    print("  m=%3d  roots=%s%s"%(m,r," <-- EXTRA" if r!=[m//2] else ""))
print("\n  masses whose only balanced coloring is the half-split |S|=m/2:",
      len([m for m in range(10,129,4)])-len(extra), "of", len(range(10,129,4)))
print("  exceptions:", extra)
