import itertools, math

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True
def order(g,p):
    o=1;x=g%p
    while x!=1:
        x=(x*g)%p;o+=1
        if o>p:return -1
    return o

# max ratio N(p,omega)*p/3^m over all order-u omega and admissible p, for u=16.
# N = #{v in {0,+-1}^m nonzero : sum v_j omega^j == 0 mod p};  ratio measures worst-case / mean.
def scan(u, pmax):
    m=u//2
    results=[]
    for p in range(u+1,pmax):
        if (p-1)%u: continue
        if not is_prime(p): continue
        # all distinct order-u subgroups' generators; but N depends only on the SET {omega^j},
        # and different primitive roots give Galois-conjugate (same N). Take one generator per subgroup.
        # there is a unique subgroup mu_u; its phi(u)=u/2 generators are conjugate. Test one.
        gen=None
        for c in range(2,p):
            if order(c,p)==u: gen=c;break
        # but N can differ across the phi(u) generators? V(zeta) vs V(zeta^a): related by relabeling j->? 
        # Actually different generators = different labelings of coordinates -> SAME count. Test all to be safe-cheap:
        gens=[c for c in range(2,p) if order(c,p)==u]
        best=0
        for om in gens:
            pows=[pow(om,j,p) for j in range(m)]
            cnt=0
            for v in itertools.product((-1,0,1),repeat=m):
                if not any(v):continue
                if sum(vi*a for vi,a in zip(v,pows))%p==0: cnt+=1
            best=max(best,cnt)
        ratio=best*p/3**m
        results.append((ratio,p,best))
    return sorted(results,reverse=True)

u=16;m=u//2
print(f"u={u}, 3^{m}={3**m}, budget-mean = 3^m/p")
res=scan(u, 4000)
print("top 10 worst-case ratios N*p/3^m over primes<4000:")
for r,p,N in res[:10]:
    print(f"  p={p:5d}  N_max={N:5d}  ratio={r:.2f}  sqrt(p)={p**0.5:.1f}")
print(f"... total primes scanned: {len(res)}")
print(f"max ratio = {res[0][0]:.2f} at p={res[0][1]};  mean-heuristic ratio would be 1.0")
print(f"trivial per-prime bound (Cauchy-Schwarz) allows ratio up to sqrt(p) ~ {res[0][1]**0.5:.0f}")
# is max ratio growing with p? bin by size
import statistics
big=[r for r,p,N in res if p>2000]
sml=[r for r,p,N in res if p<600]
print(f"mean ratio p<600: {statistics.mean(sml):.2f}, max {max(sml):.2f}")
print(f"mean ratio p>2000: {statistics.mean(big):.2f}, max {max(big):.2f}")
