# R650 -- THE FLAT CORNER: the Boolean/ANF degeneration, and the FAILURE of rigidity there.
#
#  Replace Z/2^kappa by (Z/2)^kappa (same order, opposite shape): the group algebra is
#  F2[y_i]/(y_i^2) with XOR-convolution (the Walsh world, R596).  Degeneration: every
#  element squares to 1, so p_odd = f, p_even = |S|, sigma_j = id for EVERY record --
#  the entire x3 arithmetic lives in the carries the flat group lacks.  Girard collapses
#  to e3 = f(1+|S|+e2) and the kill operator to Phi(P) = (1+e2)P + eps(P) f.
#
#  RESULT [exhaustive at kappa = 4]: 2,696 collisions (vs cyclic h=16's 40); 1,288 mod-4
#  kill FAILURES; and EXACT ZEROS EXIST: pair-free sign-configurations with e3(U) = 0
#  over Z at the minimal size 2j = 6 (e.g. S = {1,2,4,6,8,9} -- the basis {1,2,4,8} plus
#  two XORs -- with one minus sign).  RIGIDITY FAILS IN THE FLAT CORNER: the prize is a
#  deep-corner (local/carry) phenomenon.  Mechanism: over Q the flat ring splits by Walsh
#  characters and the per-character condition is a Krawtchouk value (Lloyd's theorem
#  territory); balanced spectra kill all odd e_j at once.
#
from itertools import combinations
from collections import Counter
K=4; N=1<<K   # group size 16
def xsh(mask,g):
    # permute bit i -> i XOR g of an N-bit mask
    o=0
    for i in range(N):
        if (mask>>i)&1: o|=1<<(i^g)
    return o
def e2m(S):
    e=0
    for a,b in combinations(S,2): e^=1<<(a^b)
    return e
def e3m(S):
    e=0
    for T in combinations(S,3): e^=1<<(T[0]^T[1]^T[2])
    return e
def indm(S):
    f=0
    for s in S: f^=1<<s
    return f
# mod-2 census
coll=[]
for mask in range(1<<N):
    S=[s for s in range(N) if (mask>>s)&1]
    if len(S)>=3 and e3m(S)==0: coll.append(mask)
print(f"flat kappa={K}: e3-collisions |S|>=3: {len(coll)}  (cyclic h=16 had 40)")
print("  sizes:",dict(sorted(Counter(bin(m).count('1') for m in coll).items())))
# structure: affine-subspace content?
def is_affine(S):
    if len(S)&(len(S)-1): return False
    a=S[0]; V=set(s^a for s in S)
    for v in V:
        for w in V:
            if (v^w) not in V: return False
    return True
naff=sum(1 for m in coll if is_affine([s for s in range(N) if (m>>s)&1]))
print("  affine subspaces among them:",naff)
# mod-4 kill: E = e3(S) over Z[G] mod 4 (no wraps in an elementary abelian group!)
def E_mod4(S):
    c=[0]*N
    for T in combinations(S,3): c[T[0]^T[1]^T[2]]=(c[T[0]^T[1]^T[2]]+1)%4
    return c
nk=0; fails=[]
for m in coll:
    S=[s for s in range(N) if (m>>s)&1]
    c=E_mod4(S)
    if any(v%2 for v in c): print("  ODD E??",S); continue
    tgt=0
    for r,v in enumerate(c):
        if (v//2)%2: tgt^=1<<r
    f=indm(S); e2=e2m(S)
    # Phi(P) = (1+e2) P + eps(P) f ; rows for P = x_s: (1+e2) shifted by s + f
    basis=[]
    for s in S:
        row=xsh(1^e2,s)^f
        for b in basis: row=min(row,row^b)
        if row: basis.append(row); basis.sort(reverse=True)
    t=tgt
    for b in basis: t=min(t,t^b)
    if t: nk+=1
    else: fails.append(S)
print(f"  mod-4 kill: {nk}/{len(coll)}; FAILURES: {len(fails)}")
for S in fails[:10]: print("   NOT KILLED:",S)
# for the failures: does any word actually reach e3(U) = 0 exactly (over Z)?
def e3_exact(S,eps):
    c=[0]*N
    n=len(S)
    for T in combinations(range(n),3):
        sgn=1
        for t in T:
            if (eps>>t)&1: sgn=-sgn
        c[S[T[0]]^S[T[1]]^S[T[2]]]+=sgn
    return c
nzero=0
for S in fails[:200]:
    n=len(S)
    for eps in range(1<<(n-1)):
        if all(v==0 for v in e3_exact(S,eps)):
            nzero+=1
            print("   EXACT ZERO on the cube!! S=",S,"eps=",bin(eps))
            break
print("exact-zero configurations found among first failures:",nzero)
