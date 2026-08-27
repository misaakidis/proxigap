import itertools
from math import comb

# ---- the all-ones circuit:  sum over matched pairs of (A xor B) = C(m-1,j-1)*1  (mod 2)
# so if C(m-1,j-1) even, that's a circuit of size C(m,j)/2 ; K1 kills it iff that size is ODD.
def killed(m,j):
    return comb(m-1,j-1)%2==0 and (comb(m,j)//2)%2==1 and comb(m,j)%2==0

print("=== uniform K1 kill:  C(m-1,j-1) even  AND  C(m,j) = 2 mod 4 ===")
rows=[]
for m in range(2,31):
    ks=[j for j in range(1,m+1) if killed(m,j)]
    lu=[j for j in range(1,m+1) if comb(m,j)%2==1]
    rows.append((m,ks,lu))
for m,ks,lu in rows[:20]:
    print("  m=%2d  killed-by-parity j=%s   (Lucas-dead j=%s)"%(m,ks,lu))

print("\n=== cross-checks against the ledger ===")
for (m,j) in [(5,2),(5,3),(6,3),(4,2),(10,3),(14,3),(6,2),(7,3)]:
    print("   (m,j)=(%d,%d): C(m-1,j-1)=%d (even:%s)  C(m,j)=%d (=2 mod 4:%s)  -> uniform kill: %s"
          %(m,j,comb(m-1,j-1),comb(m-1,j-1)%2==0,comb(m,j),comb(m,j)%4==2,killed(m,j)))

# ---- verify on (5,2) by brute force over ALL perfect matchings of G_{5,2}
subs=list(itertools.combinations(range(5),2))
def matchings(items):
    if not items: yield []; return
    a=items[0]
    for k in range(1,len(items)):
        b=items[k]
        if len(set(a)&set(b))<=0:      # |A cap B| <= j-2 = 0
            rest=[x for x in items[1:] if x!=b]
            for r in matchings(rest): yield [(a,b)]+r
cnt=0; oddcirc=0
for M in matchings(subs):
    cnt+=1
    D=[tuple(sorted(set(a)^set(b))) for a,b in M]
    # does an odd-cut S exist?  need |D_i cap S| odd for all i
    found=False
    for bits in range(32):
        S={i for i in range(5) if bits>>i&1}
        if all(len(set(d)&S)%2==1 for d in D): found=True; break
    if not found: oddcirc+=1
print("\n  (5,2): %d perfect matchings of G_{5,2}; with NO odd-cut (=> K1 kills): %d"%(cnt,oddcirc))
