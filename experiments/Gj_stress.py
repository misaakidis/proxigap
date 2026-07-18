"""Stress-test G_j scaling at larger n and on structured A (gas_pair_lemma.md).

G_{w+1} = level-set count: sum over (w+1)-sets A of #{c != 0 : prod_A(x)-c
splits into w+1 distinct roots in mu_n disjoint from A}. Computed efficiently:
evaluate prod_A on mu_n \ A, histogram values, count values hit exactly w+1
times (each such value = one good c giving a disjoint B).

Note w=1 is degenerate: e_1 (sum) is fixed by Vieta for any c, so G_2 = the
additive energy of mu_n -- KNOWN near-annealed (Bourgain-Garaev). So we
stress the OPEN w>=2 joint-symmetric case.

Two tests:
 (A) Generic scaling: G_{w+1} (all A) vs annealed C(n,w+1)C(n-w-1,w+1)/p^w,
     for w=2 (j=3) across n=16,32,64. Ratio should stay O(1) (poly).
 (B) Structured vs generic: w=3 (j=4). Antipodal A (2 pairs {a,-a}, so
     prod_A = f(x^2)) vs generic A -- does antipodal A give super-annealed
     #good-c (the condensate)?

PREDICTIONS (pre-registered):
 P1 generic G_3/annealed bounded (O(1)) across n=16,32,64.
 P2 antipodal A (w=3) have MEAN #good-c >> generic A mean -> condensate
    signal grows with n; the split is real.
 P3 generic-A max #good-c stays small (poly), no interior blowup.
"""
import itertools
import random
from math import comb
random.seed(19)

def field_setup(n):
    # smallest prime p = 1 mod n
    p = n + 1
    while True:
        if all(p % d for d in range(2, int(p**0.5) + 1)) and (p - 1) % n == 0:
            break
        p += 1
    # generator of mu_n
    for g in range(2, p):
        h = pow(g, (p - 1) // n, p)
        if len({pow(h, i, p) for i in range(n)}) == n:
            MU = [pow(h, i, p) for i in range(n)]
            return p, MU
    raise RuntimeError

def good_c_count(A, p, MU, wp1):
    """#values c != 0 hit exactly wp1 times by prod_A on mu_n \ A."""
    Aset = set(A)
    from collections import Counter
    vals = Counter()
    for x in MU:
        if x in Aset:
            continue
        v = 1
        for a in A:
            v = v * (x - a) % p
        vals[v] += 1
    return sum(1 for c, cnt in vals.items() if c != 0 and cnt == wp1)

# ---- Test A: generic scaling, w=2 (j=3) ----
print("=== Test A: G_3 (w=2) scaling vs annealed ===")
for n in (16, 32, 64):
    p, MU = field_setup(n)
    k = n // 2
    wp1 = 3  # w+1, w=2
    subsets = list(itertools.combinations(MU, wp1))
    if len(subsets) > 60000:
        subsets = random.sample(subsets, 60000)
        sampled = True
    else:
        sampled = False
    G = sum(good_c_count(A, p, MU, wp1) for A in subsets)
    if sampled:
        G = G * comb(n, wp1) / 60000
    annealed = comb(n, wp1) * comb(n - wp1, wp1) / p ** 2
    mx = max(good_c_count(A, p, MU, wp1) for A in subsets[:2000])
    print(f"n={n:3d} p={p:4d}: G_3~{G:.0f}  annealed={annealed:.0f}  "
          f"ratio={G/annealed:.2f}  max #good-c(2k sample)={mx}"
          + ("  [sampled]" if sampled else ""))

# ---- Test B: structured (antipodal) vs generic, w=3 (j=4) ----
print("\n=== Test B: w=3 (j=4) antipodal A vs generic A, #good-c ===")
for n in (16, 32, 64):
    p, MU = field_setup(n)
    NEG = {x: (p - x) % p for x in MU}
    pairs = []
    seen = set()
    for x in MU:
        if x in seen:
            continue
        seen.add(x); seen.add(NEG[x])
        pairs.append((x, NEG[x]))
    wp1 = 4  # w+1, w=3
    # antipodal A: choose 2 of the n/2 antipodal pairs
    antip = [tuple(a for pr in choice for a in pr)
             for choice in itertools.combinations(pairs, 2)]
    if len(antip) > 3000:
        antip = random.sample(antip, 3000)
    gc_antip = [good_c_count(A, p, MU, wp1) for A in antip]
    # generic A: random 4-subsets
    gen = [tuple(random.sample(MU, 4)) for _ in range(min(3000, len(antip)))]
    gc_gen = [good_c_count(A, p, MU, wp1) for A in gen]
    ma = sum(gc_antip) / len(gc_antip)
    mg = sum(gc_gen) / len(gc_gen)
    print(f"n={n:3d} p={p:4d}: antipodal-A mean #good-c={ma:.3f} (max={max(gc_antip)})  "
          f"generic-A mean={mg:.3f} (max={max(gc_gen)})  "
          f"ratio={ma/mg if mg else float('inf'):.1f}x")
