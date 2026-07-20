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

H = Harness("crude total bound for Target E",
            informative="non-diagonal pairs exist (the bound is about something)")
H.expect("p=97,n=16")
print(f"{'p':>6}{'n':>5}{'sum_Sol S':>12}{'|Sol_nd|':>12}{'true LO':>10}"
      f"{'crude bd':>10}{'ratio':>8}   {'C = s*crude':>12}")
for (p, n) in [(97,16),(193,16),(257,16),(97,32),(193,32),(449,32),
               (193,64),(449,64),(769,64),(257,128),(769,128)]:
    if (p - 1) % n: continue
    require_prime(p)
    totS, ndS, ndP = stats(p, n)
    if not ndP: continue
    trueLO = ndS / (4 ** KAP * ndP)
    crude = totS / (4 ** KAP * ndP)
    H.row(f"p={p},n={n}", informative=(ndP > 0), ok=(crude * n < 8),
          data={"C": f"{crude*n:.3f}"})
    print(f"{p:>6}{n:>5}{totS:>12}{ndP:>12}{trueLO:>10.5f}{crude:>10.5f}"
          f"{(crude/trueLO if trueLO else 0):>8.1f}   {crude*n:>12.3f}", flush=True)
raise SystemExit(H.report(verbose=False))
