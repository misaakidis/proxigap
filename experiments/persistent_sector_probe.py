"""First probe of the persistent-sector list problem (bridging_lemma.md,
post-B10 section; lit sweep #3 synthesis).

Question: do adversarial subsets Z of a smooth domain retain structured
agreement lists beyond the annealed benchmark, or does puncturing to Z
restore generic (random-domain-like) behavior?

Setting: mu_32 in F_97 (v2(96)=5), k = 4, |Z| = 16, thresholds theta in
{6,7,8}; window: theta in (k, sqrt(k*16)) = (4, 8].  Annealed benchmark
on Z: A(theta) = C(16,theta) * 97^(k+1-theta):
  A(6) ~ 82.6   A(7) ~ 1.22   A(8) ~ 0.0141.

Z geometries: (A) the subgroup mu_16; (C) union of 4 cosets of mu_4
(fiber-aligned); (B) uniform random 16-subset.
Word pools (300 each, defined on ambient mu_32, restricted to Z):
random; x^2-pullback (h on mu_16-image, antipodal-type); x^4-pullback
(h on mu_8-image, coset-constant for mu_4-fibers).

Exact list per (Z, word): every agreeing codeword is determined by k = 4
of its agreement points -> enumerate all C(16,4) = 1820 4-subsets of Z,
interpolate, count agreement on Z, dedupe.

PREDICTIONS (pre-registered; genuinely uncertain - the point of the probe):
 P1 structured Z with ALIGNED pools (A + x^2/x^4 words; C + x^4 words):
    elevated lists - max list at theta = 7 exceeding ~3x annealed, and
    some theta = 8 list >= 2 (vs annealed 0.014), i.e. structure survives
    coset-aligned puncturing.
 P2 random Z: all pools near annealed at every theta (no alignment
    possible); max theta=8 list <= 1.
 P3 realizability arithmetic (printed, no assert): for |Z| = 16 in n = 32,
    the complement weight 16 EXCEEDS d/2 = 14.5, so unique-leadership is
    NOT automatic at this ratio - the adversarial-Z problem statement
    needs the translate-quantifier discussion recorded in the doc.
"""
import itertools
import random
from math import comb
random.seed(53)

p, n, k = 97, 32, 4
g = 5
while any(pow(g, 96 // f, p) == 1 for f in (2, 3)):
    g += 1
xi = pow(g, (p - 1) // n, p)   # order 32
MU32 = [pow(xi, i, p) for i in range(n)]
assert len(set(MU32)) == n

INV = [0] * p
for a in range(1, p):
    INV[a] = pow(a, p - 2, p)

def list_profile(Z, fvals):
    """max-agreement per distinct agreeing codeword (agr >= 6), exact:
    every such codeword is determined by 4 of its agreement points."""
    m = len(Z)
    idx = range(m)
    prof = {}
    for S in itertools.combinations(range(m), 4):
        xs = [Z[i] for i in S]
        ys = [fvals[i] for i in S]
        # Lagrange coefficients per node
        wgt = []
        for i in range(4):
            den = 1
            for j in range(4):
                if j != i:
                    den = den * (xs[i] - xs[j]) % p
            wgt.append(ys[i] * INV[den % p] % p)
        ev = []
        agr = 0
        for t, x in enumerate(Z):
            tot = 0
            for i in range(4):
                num = 1
                for j in range(4):
                    if j != i:
                        num = num * (x - xs[j]) % p
                tot = (tot + wgt[i] * num) % p
            ev.append(tot)
            if tot == fvals[t]:
                agr += 1
        if agr >= 6:
            key = tuple(ev)
            if prof.get(key, 0) < agr:
                prof[key] = agr
    return prof

# Z geometries
ZA = sorted(set(pow(xi, 2 * i, p) for i in range(16)))          # mu_16
cosets = {}
for x in MU32:
    cosets.setdefault(pow(x, 4, p), []).append(x)               # mu_4-cosets = fibers of x^4
keys = sorted(cosets)
assert len(keys) == 8 and all(len(cosets[kk]) == 4 for kk in keys)
ZC = sorted(cosets[keys[0]] + cosets[keys[2]] + cosets[keys[4]]
            + cosets[keys[6]])                                   # 4 of 8 cosets
ZB = sorted(random.sample(MU32, 16))

def pools(Z, npool=300):
    P = {"random": [], "x2": [], "x4": []}
    for _ in range(npool):
        P["random"].append([random.randrange(p) for _ in Z])
        h2 = {}
        P["x2"].append([h2.setdefault(pow(x, 2, p), random.randrange(p))
                        for x in Z])
        h4 = {}
        P["x4"].append([h4.setdefault(pow(x, 4, p), random.randrange(p))
                        for x in Z])
    return P

A = {th: comb(16, th) * p ** (k + 1 - th) for th in (6, 7, 8)}
print(f"annealed on Z: " + "  ".join(f"A({t})={A[t]:.3g}" for t in (6, 7, 8)))
print(f"P3 realizability: |W| = {n - 16} vs d/2 = {(n - k + 1) / 2}"
      f"  -> unique-leadership NOT automatic at this ratio")

for tag, Z in (("A:subgroup mu16", ZA), ("C:4 mu4-cosets", ZC),
               ("B:random", ZB)):
    print(f"--- Z = {tag} ---")
    for pool, words in pools(Z).items():
        mx = {6: 0, 7: 0, 8: 0}
        for f in words:
            prof = list_profile(Z, f)
            for th in (6, 7, 8):
                L = sum(1 for a in prof.values() if a >= th)
                mx[th] = max(mx[th], L)
        print(f"  pool {pool:6s}: max list theta=6:{mx[6]:4d} "
              f"theta=7:{mx[7]:3d} theta=8:{mx[8]:3d}")
