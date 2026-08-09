from itertools import combinations
def isprime(k):
    if k<2: return False
    if k%2==0: return k==2
    d=3
    while d*d<=k:
        if k%d==0: return False
        d+=2
    return True

n, m, w = 32, 6, 2
POP = 906192  # C(32,6)

def prim_root(n,p):
    for x in range(2,p):
        if pow(x,n,p)==1 and all(pow(x,d,p)!=1 for d in range(1,n)):
            return x
    return None

print(f"cell n={n} m={m} w={w}   population C(32,6) = {POP}")
print(f"{'p':>6} {'E[N]=pop/p^2':>13} {'G(0)':>7} {'G(0)/E':>8}   verdict")
print("-"*58)
rows=[]
for p in range(2, 4000):
    if not isprime(p) or (p-1) % n: continue
    E = POP/p**2
    om = prim_root(n,p)
    mu = [pow(om,j,p) for j in range(n)]
    mu2 = [x*x % p for x in mu]
    cnt = 0
    for S in combinations(range(n), m):
        s1 = 0
        for j in S: s1 += mu[j]
        if s1 % p: continue
        s2 = 0
        for j in S: s2 += mu2[j]
        if s2 % p == 0: cnt += 1
    v = "N=0 with E>1  <-- NON-TRIVIAL" if (cnt==0 and E>1) else ("N=0 (E<1, trivial)" if cnt==0 else "")
    print(f"{p:>6} {E:>13.3f} {cnt:>7} {cnt/E if E>0 else 0:>8.3f}   {v}")
    rows.append((p,E,cnt))
    if p > 1500 and E < 0.05: break
print()
nz=[r for r in rows if r[2]==0]
print("zero-fibre primes:", [r[0] for r in nz] or "none")
print("of which E[N] > 1 :", [r[0] for r in nz if r[1]>1] or "NONE")
