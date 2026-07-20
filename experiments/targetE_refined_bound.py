"""Does the CRUDE total bound clear Target E?

delta_N needs  (sum_Sol S - sum_diag S) / |Sol_nd|  -- a difference in which the
diagonal is 89-100% of the total, which is why the character route is circular
(notes/delta_N_char_attempt.md).

But Target E needs only an UPPER bound on LO, and

    LO  =  sum_{Sol,nd} S / (4^kappa |Sol_nd|)
        <=  sum_{Sol} S   / (4^kappa |Sol_nd|)        (drop the diagonal, don't subtract)

and sum_{Sol} S IS exactly character-computable:
    sum_Sol S = h^{2k} (4^k / p^2) sum_u sum_v |A(u,v)|^{2k},   A(u,v)=E_r[cos(2 pi u r/p) e_p(v r^2)]
(verified 4/4 in delta_N_diagonal_split.py).  No subtraction => no circularity.

TEST: is  C := s * sum_Sol S / (4^kappa |Sol_nd|)  BOUNDED as s, p grow?
  bounded  -> a route: bound sum_Sol S by characters, lower-bound |Sol_nd|, done.
  growing  -> the crude bound is too lossy and the route dies.
"""
import sys, itertools
sys.path.insert(0, "experiments")
from collections import defaultdict, Counter
from math import factorial
from vacuity import Harness, require_prime

KAP = 3

def setup(p, n):
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2}))
    h = n // 2
    return [pow(g, j, p) for j in range(h)], [pow(g, 2 * j, p) for j in range(h)], h

def stats(p, n):
    R, C, h = setup(p, n)
    signs = list(itertools.product([1, -1], repeat=KAP))
    buckets = defaultdict(list)
    for t in itertools.combinations_with_replacement(range(h), KAP):
        cnt = Counter(t); m = factorial(KAP)
        for v in cnt.values(): m //= factorial(v)
        buckets[sum(C[i] for i in t) % p].append((t, m))
    totS = ndS = ndP = 0
    for _, mem in buckets.items():
        agg = Counter(); cls = []
        for (t, m) in mem:
            N = Counter()
            for sg in signs: N[sum(s * R[i] for s, i in zip(sg, t)) % p] += 1
            for x, c in N.items(): agg[x] += c * m
            cls.append((N, m))
        tot = sum(v * v for v in agg.values())
        dg = sum(sum((c * m) ** 2 for c in N.values()) for (N, m) in cls)
        totS += tot; ndS += tot - dg
        ndP += sum(m for _, m in mem) ** 2 - sum(m * m for _, m in mem)
    return totS, ndS, ndP

H = Harness("REFINED bound: subtract only the leading diagonal term 2^k D",
            informative="non-diagonal pairs exist (the bound is about something)")
H.expect("n=16,p=257")   # critical-line control
def isprime(m):
    if m < 2: return False
    for q in range(2, int(m**0.5)+1):
        if m % q == 0: return False
    return True
# CRITICAL LINE: for each n take the prime p = 1 mod n closest to n^2 (s/sqrt p ~ 1)
CASES=[]
for n in (16,32,64,128):
    tgt=n*n
    cands=[q for q in range(max(n+1,tgt//2), tgt*2) if isprime(q) and (q-1)%n==0]
    cands.sort(key=lambda q: abs(q-tgt))
    for q in cands[:3]: CASES.append((q,n))
CASES.sort(key=lambda c:(c[1],c[0]))
print("CRITICAL LINE s ~ sqrt(p):", [(n,p,round(n/p**0.5,3)) for (p,n) in CASES])
print(f"{'p':>7}{'n':>5}{'s/sqrtp':>9}{'2^k D':>12}{'sum_Sol S':>12}"
      f"{'true ndS':>10}{'residual':>11}{'C crude':>9}{'C refined':>10}")
for (p, n) in CASES:
    if (p - 1) % n: continue
    require_prime(p)
    totS, ndS, ndP = stats(p, n)
    if not ndP: continue
    h = n // 2
    # D = number of ordered diagonal pairs (t, permutation of t), kappa = 3
    from math import comb
    D = 36 * comb(h, 3) + 9 * h * (h - 1) + h
    lead = 2 ** KAP * D          # eps' = eps matches trivially: the LEADING diagonal term
    trueLO = ndS / (4 ** KAP * ndP)
    crude = totS / (4 ** KAP * ndP)
    refined = max(totS - lead, 0) / (4 ** KAP * ndP)
    H.row(f"n={n},p={p}", informative=(ndP > 0), ok=(refined * n < 8),
          data={"C_ref": f"{refined*n:.3f}"})
    print(f"{p:>7}{n:>5}{n/p**0.5:>9.3f}{lead:>12}{totS:>12}"
          f"{trueLO*4**KAP*ndP:>10.0f}{max(totS-lead,0):>11}"
          f"{crude*n:>9.3f}{refined*n:>10.3f}", flush=True)
raise SystemExit(H.report(verbose=False))



