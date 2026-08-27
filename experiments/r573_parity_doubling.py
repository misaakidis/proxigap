import itertools
from collections import Counter
from math import comb

def ejzero(xs, n, j):
    h = n//2
    c = Counter(sum(s) % n for s in itertools.combinations(xs, j))
    return all(c[v] == c[(v+h) % n] for v in range(n))

print("=== parity lemma: e_j(U)=0 & C(m-1,j-1) odd  =>  sum(x_i) even ===")
viol=tested=witnessed=0; ev=od=0
for n in [8,16]:
    for m in range(2, 7):
        for j in range(1, m+1):
            odd = (comb(m-1, j-1) % 2 == 1)
            for xs in itertools.combinations(range(n), m):
                if ejzero(xs, n, j):
                    witnessed += 1
                    if odd:
                        tested += 1
                        if sum(xs)%2: viol += 1
                    else:
                        if sum(xs)%2: od += 1
                        else: ev += 1
print("  vanishing configs: %d | C odd subcase: %d | VIOLATIONS: %d"%(witnessed,tested,viol))
print("  C(m-1,j-1) EVEN subcase: sum odd=%d, sum even=%d  (constraint absent => both occur)"%(od,ev))

# ---- square-doubling: e_j(U)=0 => folded config's j-subset products all have even multiplicity
print("\n=== square-doubling: e_j(U)=0 => pi(U) j-subset products doubled ===")
bad=0; ck=0
for n in [8,16]:
    for m in range(2,7):
        for j in range(1,m+1):
            for xs in itertools.combinations(range(n), m):
                if ejzero(xs,n,j):
                    ck+=1
                    fold = [(2*x)%n for x in xs]
                    c = Counter(sum(s)%n for s in itertools.combinations(fold,j))
                    if any(v%2 for v in c.values()): bad+=1
print("  checked %d vanishing configs, failures: %d"%(ck,bad))
