"""How many subset-sum relations are needed to kill the (Rank_2-flat) family at (M,e)=(4,2)?
Exact rational rank arithmetic; 8 exponents, flatness rows from A16, rotation degenerate."""
from itertools import combinations
from fractions import Fraction

N = 8
FLAT = [[1,1,-1,-1,0,0,0,0], [0,0,0,0,1,1,-1,-1], [1,0,1,0,-1,0,-1,0]]   # A16's representative L
ROT  = [1]*8                                                              # global rotation, in every kernel

def rank(rows):
    M=[[Fraction(x) for x in r] for r in rows]; rk=0; piv=0
    while rk<len(M) and piv<N:
        s=next((i for i in range(rk,len(M)) if M[i][piv]!=0),None)
        if s is None: piv+=1; continue
        M[rk],M[s]=M[s],M[rk]
        for i in range(rk+1,len(M)):
            if M[i][piv]!=0:
                f=M[i][piv]/M[rk][piv]
                for j in range(piv,N): M[i][j]-=f*M[rk][j]
        rk+=1; piv+=1
    return rk

# the relation shapes of §224.4: b_i+b_j-b_k-b_l  (disjoint pairs), and b_i+b_j+b_k-b_l-b_m-b_p (disjoint triples)
rels=[]
for P in combinations(range(N),2):
    rest=[i for i in range(N) if i not in P]
    for Q in combinations(rest,2):
        if P<Q:
            v=[0]*N
            for i in P: v[i]+=1
            for i in Q: v[i]-=1
            rels.append(("2+2",P,Q,tuple(v)))
for P in combinations(range(N),3):
    rest=[i for i in range(N) if i not in P]
    for Q in combinations(rest,3):
        if P<Q:
            v=[0]*N
            for i in P: v[i]+=1
            for i in Q: v[i]-=1
            rels.append(("3+3",P,Q,tuple(v)))
print("relation vectors of the two shapes: %d (%d of type 2+2, %d of type 3+3)"
      % (len(rels), sum(1 for r in rels if r[0]=="2+2"), sum(1 for r in rels if r[0]=="3+3")))

r_flat = rank(FLAT); r_flat_rot = rank(FLAT+[ROT])
print("rank(flatness) = %d ; rank(flatness + rotation) = %d" % (r_flat, r_flat_rot))
print("free dimensions before extra relations: %d - %d = %d  (rotation is NOT in the flatness row space)"
      % (N, r_flat_rot, N-r_flat_rot) if r_flat_rot>r_flat else "rotation lies in the flatness row space")
target = N - r_flat_rot   # dimensions still to kill, after quotienting by rotation
print("dimensions still free, modulo the rotation: %d" % target)

# how many of the relation vectors are independent modulo (flatness + rotation)?
base = FLAT+[ROT]
indep = [r for r in rels if rank(base+[list(r[3])]) > rank(base)]
print("relation vectors independent of flatness+rotation: %d of %d" % (len(indep), len(rels)))

# the decisive question: can k relations reach full rank, and what is the smallest such k?
best = None
for k in range(1, 6):
    found = False
    for combo in combinations(range(min(len(indep), 60)), k):     # search a prefix; enough to exhibit
        rows = base + [list(indep[i][3]) for i in combo]
        if rank(rows) == N:
            best = (k, [indep[i][:3] for i in combo]); found = True; break
    if found: break
print()
if best:
    print("SMALLEST number of these relations that kills the family outright: %d" % best[0])
    for t in best[1]: print("   ", t)
else:
    print("no combination of <=5 relations from the searched prefix reaches full rank")
print()
print("So: §224.4 guarantees THREE unordered relations (§225.2, corrected from five).")
print("If the smallest killing number exceeds three, three relations leave a family and (Rank_2-flat)")
print("at M=4 is still short -- by exactly (killing number - 3) relations.")
