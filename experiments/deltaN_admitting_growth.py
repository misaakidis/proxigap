"""How does the ADMITTING-PRIME set grow with n?

notes/deltaN_finiteness.md: for fixed n, kappa, the set of p admitting
off-diagonal sign completions is FINITE (fixed alpha-set in Z[zeta_n]; an
accident needs p | N(alpha)).  At n=16, kappa=3 it is exactly {17, 97, 337}.

THE QUESTION THAT MATTERS.  The prize needs n ~ sqrt p, i.e. p ~ n^2.  So:
does the largest admitting prime OUTRUN n^2?
  * if max admitting p >> n^2, then at the prize scaling a typical p IS
    admitting -- the finiteness never bites and LO is genuinely nonzero;
  * if max admitting p << n^2, the accidents die before the prize scaling and
    Target E would be true for trivial reasons at n ~ sqrt p.

Reports, per n: #admitting, the set, max, and max/n^2.
"""
import sys, itertools
sys.path.insert(0, "experiments")
from collections import defaultdict, Counter
from math import factorial
from vacuity import Harness

KAP = 3

def isprime(m):
    if m < 2: return False
    for q in range(2, int(m**0.5) + 1):
        if m % q == 0: return False
    return True

def setup(p, n):
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2}))
    h = n // 2
    return [pow(g, j, p) for j in range(h)], [pow(g, 2 * j, p) for j in range(h)], h

def offS(p, n):
    R, C, h = setup(p, n)
    signs = list(itertools.product([1, -1], repeat=KAP))
    buckets = defaultdict(list)
    for t in itertools.combinations_with_replacement(range(h), KAP):
        cnt = Counter(t); mult = factorial(KAP)
        for v in cnt.values(): mult //= factorial(v)
        buckets[sum(C[i] for i in t) % p].append((t, mult))
    tot = 0
    for _, mem in buckets.items():
        agg = Counter(); cls = []
        for (t, m) in mem:
            N = Counter()
            for sg in signs: N[sum(s * R[i] for s, i in zip(sg, t)) % p] += 1
            for x, c in N.items(): agg[x] += c * m
            cls.append((N, m))
        tot += sum(v * v for v in agg.values()) \
             - sum(sum((c * m) ** 2 for c in N.values()) for (N, m) in cls)
    return tot

H = Harness("admitting-prime growth in n", informative="primes actually scanned > 0")
H.expect("n=16")          # known: exactly {17, 97, 337}

print(f"{'n':>4}{'X':>8}{'#primes':>9}{'#admitting':>12}{'max adm.':>10}"
      f"{'n^2':>8}{'max/n^2':>10}  set")
for (n, X) in [(8, 30000), (16, 30000), (32, 30000), (64, 12000)]:
    primes = [q for q in range(n + 1, X) if isprime(q) and (q - 1) % n == 0]
    adm = []
    for p in primes:
        if offS(p, n): adm.append(p)
    mx = max(adm) if adm else 0
    H.row(f"n={n}", informative=bool(primes), ok=True,
          data={"#adm": len(adm), "max": mx})
    print(f"{n:>4}{X:>8}{len(primes):>9}{len(adm):>12}{mx:>10}{n*n:>8}"
          f"{(mx/(n*n) if n else 0):>10.2f}  {adm[:8]}{'...' if len(adm)>8 else ''}",
          flush=True)
raise SystemExit(H.report(verbose=False))
