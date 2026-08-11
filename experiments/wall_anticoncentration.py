import itertools, math

def is_prime(n):
    if n<2: return False
    d=2
    while d*d<=n:
        if n%d==0: return False
        d+=1
    return True

def order(g,p):  # multiplicative order of g mod p
    o=1; x=g%p
    while x!=1:
        x=(x*g)%p; o+=1
        if o>p: return -1
    return o

u=16; m=u//2   # ternary vectors of length 8
# accident count at prime p with a chosen primitive u-th root omega:
# N(p) = #{ v in {0,+-1}^m, nonzero : sum_j v_j omega^j == 0 mod p }
def accident_count(p, omega):
    pows=[pow(omega,j,p) for j in range(m)]
    cnt=0
    for v in itertools.product((-1,0,1),repeat=m):
        if not any(v): continue
        s=sum(vi*a for vi,a in zip(v,pows))%p
        if s==0: cnt+=1
    return cnt

def concentration(p, omega):  # sum_j <omega^j/p>^2 , distance to nearest integer (here just omega^j/p in [0,1))
    pows=[pow(omega,j,p) for j in range(m)]
    def frac(x):
        r=x/p; return min(r,1-r)
    return sum(frac(a)**2 for a in pows), [pow(omega,j,p) for j in range(m)]

print(f"u={u}, m={m}, #ternary vectors=3^{m}={3**m}")
print(f"mean accident (heuristic 3^m/p):")
print()
# adversarial: p | Phi_16(g)=g^8+1, omega=g small integer => concentrated
cands=[]
for g in range(2,12):
    val=g**(m)+1   # g^8+1 = Phi_16(g) when... check order
    for f in range(1, 200000):
        if val% f==0 and is_prime(f) and f>u:
            if order(g,f)==u and (f-1)%u==0:
                cands.append((f,g))
# dedup
seen=set(); adv=[]
for p,g in cands:
    if p not in seen: seen.add(p); adv.append((p,g))
adv.sort()
print("=== ADVERSARIAL primes (omega = small integer g, order u) ===")
for p,g in adv[:8]:
    N=accident_count(p,g)
    C,orb=concentration(p,g)
    print(f"  p={p:7d} omega=g={g}  orbit(omega^j)={orb}  concentration Sum<.>^2={C:.4f}  N(p)={N:5d}  3^m/p={3**m/p:.2f}  ratio N/(3^m/p)={N/(3**m/p):.1f}")

print()
print("=== GENERIC primes (random-ish omega of order u), similar sizes ===")
for p in [193,241,257,337,353,401,433,449]:
    if not is_prime(p) or (p-1)%u!=0: continue
    # find a generic primitive u-th root: an element of order u that is NOT a tiny integer
    om=None
    for cand in range(2,p):
        if order(cand,p)==u:
            om=cand; break
    # pick one that's "large" (not concentrated): search for order-u element near p/2
    best=None; bestC=-1
    for cand in range(2,p):
        if order(cand,p)==u:
            C,_=concentration(p,cand)
            if C>bestC: bestC=C; best=cand
    N=accident_count(p,best); C,orb=concentration(p,best)
    print(f"  p={p:7d} omega={best:4d}(most-spread)  concentration={C:.4f}  N(p)={N:5d}  3^m/p={3**m/p:.2f}  ratio={N/(3**m/p):.1f}")
