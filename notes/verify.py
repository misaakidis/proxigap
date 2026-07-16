"""Verify the 3^(s/2) subset-sum law for power-of-two subgroups and its
antipodal-pair explanation, plus the fixed-weight (r-subset) coverage."""
import itertools, math

def prime_factors(n):
    fs=set(); d=2
    while d*d<=n:
        while n%d==0: fs.add(d); n//=d
        d+=1
    if n>1: fs.add(n)
    return fs

def subgroup(p, order):
    if (p-1)%order: return None
    def is_gen(g):
        return all(pow(g,(p-1)//q,p)!=1 for q in prime_factors(p-1))
    g=2
    while not is_gen(g): g+=1
    h=pow(g,(p-1)//order,p)
    G=[]; x=1
    for _ in range(order): G.append(x); x=x*h%p
    return G

# big field so no wraparound collisions
p = 15*2**27+1
print(f"field p=15*2^27+1 ~ 2^{p.bit_length()-1}\n")
print(f"{'s':>4} {'3^(s/2)':>10} {'#distinct all-subset sums':>26} {'match':>6}")
for s in [4,8,16,32]:
    if 3**(s//2) > p:  # would saturate
        print(f"{s:>4} {3**(s//2):>10}  (exceeds p; saturates)"); continue
    G = subgroup(p, s)
    # antipodal check: is -1 in G, i.e. G closed under negation?
    Gset=set(G); antipodal = all((p-x)%p in Gset for x in G)
    if s<=16:
        allsub=set()
        for k in range(len(G)+1):
            for S in itertools.combinations(G,k):
                allsub.add(sum(S)%p)
        d=len(allsub)
    else:
        # meet in the middle for s=32
        half=G[:s//2]; other=G[s//2:]
        A={ sum(S)%p for k in range(len(half)+1) for S in itertools.combinations(half,k)}
        B={ sum(S)%p for k in range(len(other)+1) for S in itertools.combinations(other,k)}
        d=len({ (a+b)%p for a in A for b in B})
    print(f"{s:>4} {3**(s//2):>10} {d:>26} {'YES' if d==3**(s//2) else 'no':>6}  antipodal={antipodal}")

print("\nAntipodal-pair explanation: order-2^k subgroup is closed under x->-x")
print("(-1 has order 2, lies in it). Partition into s/2 pairs {a,-a}.")
print("A subset picks per pair one of {neither, +a, -a, both} -> sums {0,a,-a,0}")
print("= 3 distinct contributions {-a,0,+a}. Independent across pairs => 3^(s/2).\n")

# fixed-weight r-subset sums (r = s/2): relevant to CA/list challenge at rate ~1/2
print("Fixed-weight (r=s/2)-subset sums, and #subsets hitting the modal sum:")
from collections import Counter
for s in [8,16]:
    G=subgroup(p,s); r=s//2
    c=Counter(sum(S)%p for S in itertools.combinations(G,r))
    modal=c.most_common(1)[0]
    print(f"  s={s}, r={r}: distinct sums={len(c)}/{math.comb(s,r)}, "
          f"most-hit sum reached by {modal[1]} subsets, "
          f"sum=0 reached by {c[0]} subsets")
