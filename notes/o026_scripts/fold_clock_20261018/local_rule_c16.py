"""Test of the local rule (G1) at the conductor-16 model, exactly, over all primes p < P with residue degree f = 1, 2, 4 in Q(zeta_16).
Hole sets T of size 6 in mu_16 (8008), minor D(T) = e_3 e_2 - e_4 e_1 in Z[zeta_16] (ring Z[x]/(x^8+1)).
For each T: G_T = stabiliser of the ideal (D(T)) in Gal = (Z/16)^x  (sigma_u(D)/D a unit  <=>  D | sigma_u(D), equal norms).
Rule: at a prime P above p with decomposition group Dec = <p mod 16>, T is accidental with probability p^{-f'}, f' = |Dec| / |Dec cap G_T|.
Accident test: P = (p, g(x)) with g an irreducible factor of x^8+1 mod p of degree f; P | D(T) iff g | D_T(x) mod p.
Output: for each f and each stabiliser class, observed accidents summed over primes vs predicted sum of p^{-f'}."""
import random, math, sys
from itertools import combinations
from collections import defaultdict
PHI = 8
def mul(a, b):
    r = [0]*(2*PHI)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y: r[i+j] += x*y
    return [r[i] - r[i+PHI] for i in range(PHI)]
def galois(a, u):
    r = [0]*PHI
    for m, c in enumerate(a):
        if c:
            e = (u*m) % 16
            if e < PHI: r[e] += c
            else: r[e-PHI] -= c
    return r
def zeta(k):
    r = [0]*PHI; k %= 16
    if k < PHI: r[k] = 1
    else: r[k-PHI] = -1
    return r
def esym(T):
    E = [[1]+[0]*7] + [[0]*PHI for _ in range(4)]
    for t in T:
        z = zeta(t)
        for j in range(4, 0, -1): E[j] = [x+y for x, y in zip(E[j], mul(E[j-1], z))]
    return E
def norm_and_adj(D):      # N(D) = D * adj(D), adj = prod of the other 7 conjugates
    adj = [1]+[0]*7
    for u in range(3, 16, 2): adj = mul(adj, galois(D, u))
    N = mul(D, adj); assert all(c == 0 for c in N[1:]); return N[0], adj
units = list(range(1, 16, 2))
Ts = list(combinations(range(16), 6)); info = {}
for T in Ts:
    E = esym(T); D = [x - y for x, y in zip(mul(E[3], E[2]), mul(E[4], E[1]))]
    if all(c == 0 for c in D): info[T] = None; continue
    N, adj = norm_and_adj(D); G = []
    for u in units:
        y = mul(galois(D, u), adj)
        if all(c % N == 0 for c in y): G.append(u)
    info[T] = tuple(G)
classes = defaultdict(int)
for T, G in info.items(): classes[G] += 1
print("stabiliser classes of the ideal (D(T)) over the 8008 hole sets:", {k: v for k, v in sorted(classes.items(), key=lambda kv: -kv[1])})
# polynomial arithmetic mod p
def pmod(a, m, p):          # a mod m, both lists low->high, m monic
    a = [c % p for c in a]
    while len(a) >= len(m):
        c = a[-1]
        if c:
            for i in range(len(m)): a[len(a)-len(m)+i] = (a[len(a)-len(m)+i] - c*m[i]) % p
        a.pop()
    return a
def pmulmod(a, b, m, p):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] = (r[i+j] + x*y) % p
    return pmod(r, m, p)
def ppow(a, e, m, p):
    r = [1]
    while e:
        if e & 1: r = pmulmod(r, a, m, p)
        a = pmulmod(a, a, m, p); e >>= 1
    return r
def pgcd(a, b, p):
    a = [c % p for c in a]; b = [c % p for c in b]
    while any(b):
        while b and b[-1] == 0: b.pop()
        if not b: break
        inv = pow(b[-1], -1, p); bm = [c*inv % p for c in b]
        a = pmod(a, bm, p); a, b = b, a
    while a and a[-1] == 0: a.pop()
    inv = pow(a[-1], -1, p); return [c*inv % p for c in a]
def irreducible_factor(p, f):   # an irreducible factor of degree f of x^8+1 mod p (Cantor-Zassenhaus / equal degree)
    m = [1, 0, 0, 0, 0, 0, 0, 0, 1]; cur = m
    random.seed(p)
    while True:
        r = [random.randrange(p) for _ in range(len(cur)-1)]
        h = ppow(r, (p**f - 1)//2, cur, p); h = [c for c in h] + [0]*(len(cur)-1-len(h)); h[0] = (h[0] - 1) % p
        g = pgcd(cur, h, p)
        if 1 <= len(g)-1 < len(cur)-1: cur = g
        if len(cur)-1 == f: return cur
def isprime(n):
    if n < 2: return False
    d = 2
    while d*d <= n:
        if n % d == 0: return False
        d += 1
    return True
P = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
obs = defaultdict(float); pred = defaultdict(float); nprimes = defaultdict(int)
Dpoly = {T: None for T in Ts}
for T in Ts:
    E = esym(T); Dpoly[T] = [x - y for x, y in zip(mul(E[3], E[2]), mul(E[4], E[1]))]
for p in range(3, P):
    if not isprime(p) or p == 2: continue
    pm = p % 16; f = 1 if pm == 1 else (2 if pm in (7, 9, 15) else 4)
    Dec = []; u = 1
    for _ in range(f): u = u*pm % 16; Dec.append(u)
    g = irreducible_factor(p, f); nprimes[f] += 1
    if sum(nprimes.values()) % 50 == 0: print("  primes done", sum(nprimes.values()), "p", p, flush=True)
    for T in Ts:
        G = info[T]
        if G is None: continue
        fprime = f // len([u for u in Dec if u in G])
        key = (f, G)
        pred[key] += p**(-fprime)
        if not any(pmod(Dpoly[T], g, p)): obs[key] += 1
print("primes used by residue degree:", dict(nprimes))
print("f  stabiliser class            f'   observed  predicted")
for key in sorted(pred, key=lambda k: (k[0], -pred[k])):
    f, G = key; Dec = []; u = 1; pm = {1: 1, 2: 9, 4: 3}[f]   # representative decomposition group for display
    print("%d  %-26s  %s  %8d  %9.1f" % (f, str(G), "-", obs[key], pred[key]))
