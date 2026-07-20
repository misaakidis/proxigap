"""Adversarial stress-test of the C ~ n^{1/3} fit (commit dfe642e).

dfe642e fits C := n * crude_bound over n=16,32,64,128 (3 primes each, 4 points)
and reports slope 1/3, EXCLUDING p=65537 (n=256, C=2.649) as a Fermat prime that
"breaks the trend". That excluded point is LOWER than n=128's 4.31, which argues
against monotone growth -- so the exponent deserves more data before the residual
gap is quoted as n^{1/3}.

Here: 5 primes per n, n up to 256 (non-Fermat primes included), per-n medians,
and slope fits over several windows + a log-growth alternative.
Algorithm copied from targetE_crude_bound_critical.py (independent driver).
"""
import itertools
from collections import defaultdict, Counter
from math import factorial, log2

KAP = 3

def isprime(m):
    if m < 2: return False
    if m % 2 == 0: return m == 2
    q = 3
    while q * q <= m:
        if m % q == 0: return False
        q += 2
    return True

def setup(p, n):
    g = next(a for a in range(2, p)
             if pow(a, n, p) == 1 and all(pow(a, n // q, p) != 1 for q in {2}))
    h = n // 2
    return [pow(g, j, p) for j in range(h)], [pow(g, 2 * j, p) for j in range(h)], h

def crude_C(p, n):
    R, Csq, h = setup(p, n)
    signs = list(itertools.product([1, -1], repeat=KAP))
    buckets = defaultdict(list)
    for t in itertools.combinations_with_replacement(range(h), KAP):
        cnt = Counter(t); m = factorial(KAP)
        for v in cnt.values(): m //= factorial(v)
        buckets[sum(Csq[i] for i in t) % p].append((t, m))
    totS = ndP = 0
    for _, mem in buckets.items():
        agg = Counter()
        for (t, m) in mem:
            N = Counter()
            for sg in signs: N[sum(s * R[i] for s, i in zip(sg, t)) % p] += 1
            for x, c in N.items(): agg[x] += c * m
        totS += sum(v * v for v in agg.values())
        ndP += sum(m for _, m in mem) ** 2 - sum(m * m for _, m in mem)
    if not ndP: return None
    return n * totS / (4 ** KAP * ndP)

NS = [16, 32, 64, 128, 256]
print(f"{'n':>5}{'p':>8}{'s/sqrt p':>10}{'C':>9}  note")
med = {}
for n in NS:
    tgt = n * n
    cands = [q for q in range(max(n + 1, tgt // 2), tgt * 2) if isprime(q) and (q - 1) % n == 0]
    cands.sort(key=lambda q: abs(q - tgt))
    vals = []
    for q in cands[:5]:
        C = crude_C(q, n)
        if C is None: continue
        fermat = (q & (q - 1)) == 1 and bin(q - 1).count('1') == 1
        vals.append(C)
        print(f"{n:>5}{q:>8}{n/q**0.5:>10.3f}{C:>9.3f}  {'FERMAT p=2^k+1' if fermat else ''}")
    vals.sort(); med[n] = vals[len(vals)//2]
print("\nper-n median C:", {k: round(v,3) for k,v in med.items()})
ns = sorted(med)
def slope(a, b):
    return log2(med[b]/med[a]) / log2(b/a)
print("\nlog-log slopes (power-law exponent):")
for i in range(len(ns)-1):
    print(f"  {ns[i]:>4} -> {ns[i+1]:<4}: {slope(ns[i], ns[i+1]):.3f}")
print(f"  {ns[0]:>4} -> {ns[-1]:<4}: {slope(ns[0], ns[-1]):.3f}   (dfe642e quoted 1/3 over 16->128)")
if 32 in med: print(f"  {32:>4} -> {ns[-1]:<4}: {slope(32, ns[-1]):.3f}   (drop smallest n)")
print("\nDECISIVE TEST -- successive increments C(2n)-C(n):")
print("  power law C~n^a  => increments GROW by 2^a each step")
print("  log       C~log n => increments are CONSTANT")
incs=[med[ns[i+1]]-med[ns[i]] for i in range(len(ns)-1)]
print("  measured increments:", [round(x,3) for x in incs])
c0=med[ns[0]]; pl=[c0*(2**(1/3))**i for i in range(len(ns))]
print("  n^(1/3) would give :", [round(pl[i+1]-pl[i],3) for i in range(len(ns)-1)])

print("\nlog-growth alternative  C = a + b*log2(n):")
xs = [log2(n) for n in ns]; ys = [med[n] for n in ns]
b = (len(xs)*sum(x*y for x,y in zip(xs,ys)) - sum(xs)*sum(ys)) / (len(xs)*sum(x*x for x in xs) - sum(xs)**2)
a = (sum(ys) - b*sum(xs)) / len(xs)
print(f"  fit a={a:.3f} b={b:.3f};  predicted vs actual:",
      [(n, round(a+b*log2(n),2), round(med[n],2)) for n in ns])
