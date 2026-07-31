"""R123 -- FERMIONS DISASSEMBLED, the computable kill-tests.
(A) Newton exactness: is char p > t ALWAYS, in our setting?  (one-line theorem + check)
(B) The half-spin computation: chi_m(x + n/2) = (-1)^m chi_m(x).  (exact, all m)
(C) THE POSTDICTION: does q = t-1 truncation-loss reproduce #46 (kills at t=8, not t=4)?
    By Newton (valid since p > t) the first t-1 power sums determine e_1..e_{t-1}, so a
    q = t-1 collision is a pair of t-subsets whose monic polynomials differ ONLY in the
    constant term.  Measured exactly by bucketing e_1..e_{t-1} mod p.
Exact integer/modular arithmetic throughout."""
import itertools
from collections import defaultdict

def gen(p, n):
    for a in range(2, p):
        g = pow(a, (p-1)//n, p)
        if g != 1 and pow(g, n//2, p) != 1: return g
    raise RuntimeError

print("=== (A) Newton exactness: is p > t always? ===")
print("  THEOREM: admissibility forces p = 1 mod n, so p >= n+1 > n;")
print("  disjointness of a pair forces 2t <= n.  Hence p > n >= 2t > t.")
print("  So char p > t ALWAYS, and Newton's identities are ALWAYS valid here.")
for (n,t,p) in [(16,8,17),(16,4,17),(32,8,449),(64,4,1000193),(2**20,520192,2**256-1)]:
    print(f"    n={n:<8} t={t:<7} p~{p if p<10**7 else '2^256'}: 2t<=n {2*t<=n}, p>n {p>n}, p>t {p>t}")

print("\n=== (B) the half-spin computation, exact for every character ===")
for n in (8,16,32):
    p = {8:17,16:17,32:449}[n]; g = gen(p,n)
    ok = all((pow(g,(m*((x+n//2)%n))%n,p) == (pow(g,(m*x)%n,p) * (p-1 if m%2 else 1)) % p)
             for m in range(n) for x in range(n))
    print(f"  n={n}: chi_m(x+n/2) = (-1)^m chi_m(x) for ALL m and x -> {ok}"
          f"   (odd m: -1 per base turn; even m: +1)")

print("\n=== (C) THE POSTDICTION: q = t-1 truncation loss, does it match #46? ===")
def trunc_collisions(n, t, p, q):
    g = gen(p, n)
    pts = [pow(g, x, p) for x in range(n)]
    buckets = defaultdict(list)
    for S in itertools.combinations(range(n), t):
        # elementary symmetric e_1..e_q of the point values, mod p
        e = [1] + [0]*t
        for x in S:
            v = pts[x]
            for k in range(t, 0, -1): e[k] = (e[k] + v*e[k-1]) % p
        buckets[tuple(e[1:q+1])].append((S, e[t]))
    coll = 0; disj = 0; ex = None
    for key, lst in buckets.items():
        if len(lst) < 2: continue
        for i in range(len(lst)):
            for j in range(i+1, len(lst)):
                if lst[i][1] == lst[j][1]: continue      # same e_t: same multiset, skip
                coll += 1
                if not set(lst[i][0]) & set(lst[j][0]):
                    disj += 1
                    if ex is None: ex = (lst[i][0], lst[j][0])
    return coll, disj, ex

for (n,t) in [(16,4),(16,8),(32,4),(32,8)]:
    for p in ([17,97] if n==16 else [97,449]):
        if p % n != 1: continue
        q = t-1
        c,d,ex = trunc_collisions(n,t,p,q)
        print(f"  n={n} t={t} p={p} q=t-1={q}: e_1..e_q collisions with DIFFERENT e_t = {c}"
              f"   (of which DISJOINT pairs = {d})"
              + (f"   e.g. {ex[0]} vs {ex[1]}" if ex else ""))
