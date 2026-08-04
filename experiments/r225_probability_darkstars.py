"""R225 -- probability's two entrances, and the dark-object typing.

Adjudicates notes/probability_darkstars.md.

The brief says "the blocks are the dark objects -- identically zero on the odd
sector, and the odd sector is the radiation channel; a block configuration emits
NOTHING as it descends."  Consult-backwards finds TWO DIFFERENT EQUIVALENCE
RELATIONS underneath that sentence:

  * R172e (e4) RADIATION is a property of a FOLD CLASS: within a multi-member
    fold class the even rows are constant and the odd rows jointly separate the
    members.  Two configurations are fold mates iff T(f-g)=0, i.e. the
    difference is ANTIPERIODIC: d(x+n/2) = -d(x).
  * R177a (b2) ODD-BLINDNESS is a property of a BLOCK PAIR: a colliding pair
    whose difference has a proper period d | n, d < n.

So the tests here are:

 T1  fold-mate differences are supported on ODD rows only            (predicted)
 T2  block (proper-period) differences are supported on EVEN rows only(predicted)
 T3  the two difference classes INTERSECT ONLY IN ZERO                (predicted)
 T4  do PERIODIC CONFIGURATIONS exist at all (the brief's noun)?      (unknown)
 T5  do periodic configurations sit in MULTI-MEMBER fold classes --
     i.e. do they RADIATE despite having zero odd content of their own?
                                                                     (decisive)
 T6  is any block pair also a fold-mate pair?                         (predicted 0)
"""

from itertools import combinations

n, t, q, p = 16, 6, 2, 97
z = pow(5, (p - 1) // n, p)          # primitive n-th root of unity mod p
assert pow(z, n, p) == 1 and pow(z, n // 2, p) != 1


def sigma(d, r):
    """sum_x d_x z^{rx} mod p, for an integer vector d of length n."""
    return sum(d[x] * pow(z, (r * x) % n, p) for x in range(n)) % p


def rows_nonzero(d):
    return [r for r in range(n) if sigma(d, r) != 0]


def proper_period(d):
    """smallest period dividing n; returns d0 < n if properly periodic else n."""
    for d0 in [1, 2, 4, 8]:
        if all(d[x] == d[(x + d0) % n] for x in range(n)):
            return d0
    return n


def antiperiodic(d):
    return all(d[(x + n // 2) % n] == -d[x] for x in range(n))


def vec(S):
    v = [0] * n
    for x in S:
        v[x] = 1
    return v


def fold(v):
    return tuple(v[y] + v[y + n // 2] for y in range(n // 2))


def syndrome(v):
    return tuple(sigma(v, r) for r in range(1, q + 1))


configs = [vec(S) for S in combinations(range(n), t)]
print(f"cell (n,t,q,p) = ({n},{t},{q},{p});  configurations = {len(configs)}")

# ---- fold classes -----------------------------------------------------------
classes = {}
for i, v in enumerate(configs):
    classes.setdefault(fold(v), []).append(i)
multi = {k: m for k, m in classes.items() if len(m) > 1}
print(f"fold classes = {len(classes)};  multi-member = {len(multi)}")

# ---- T1: fold-mate differences are odd-only ---------------------------------
bad1 = bad1anti = 0
checked = 0
for members in multi.values():
    for a, b in combinations(members, 2):
        d = [configs[a][x] - configs[b][x] for x in range(n)]
        checked += 1
        if not antiperiodic(d):
            bad1anti += 1
        if any(r % 2 == 0 for r in rows_nonzero(d)):
            bad1 += 1
print(f"T1 fold-mate differences checked = {checked}; "
      f"non-antiperiodic = {bad1anti}; with ANY nonzero EVEN row = {bad1}")

# ---- T2: proper-period differences are even-only ----------------------------
# enumerate all differences of configuration pairs that are properly periodic
from itertools import product
per_diffs = []
for d0 in [1, 2, 4, 8]:                      # proper periods of n = 16
    for base in product((-1, 0, 1), repeat=d0):
        d = tuple(base[x % d0] for x in range(n))
        if not any(d):
            continue
        reps = n // d0
        # realisable as a difference of two t-subsets
        if sum(1 for c in base if c == 1) * reps > t:
            continue
        if sum(1 for c in base if c == -1) * reps > t:
            continue
        if sum(base) != 0:
            continue
        per_diffs.append(d)
per_diffs = sorted(set(per_diffs))
bad2 = sum(1 for d in per_diffs if any(r % 2 == 1 for r in rows_nonzero(d)))
print(f"T2 distinct properly-periodic nonzero differences = {len(per_diffs)}; "
      f"with ANY nonzero ODD row = {bad2}")

# ---- T3: intersection of the two difference classes -------------------------
both = [d for d in per_diffs if antiperiodic(list(d))]
print(f"T3 differences that are BOTH properly periodic AND antiperiodic = "
      f"{len(both)}  (nonzero ones: {sum(1 for d in both if any(d))})")

# ---- T4: do periodic CONFIGURATIONS exist? ----------------------------------
per_cfg = [i for i, v in enumerate(configs) if proper_period(v) < n]
print(f"T4 properly-periodic configurations = {len(per_cfg)} of {len(configs)}"
      f"  ({100.0*len(per_cfg)/len(configs):.2f}%)")
oddnull = sum(1 for i in per_cfg if all(sigma(configs[i], r) == 0
                                        for r in range(1, n, 2)))
print(f"   of those, with identically zero ODD content = {oddnull}")

# ---- T5: DECISIVE -- do periodic configurations radiate? --------------------
sizes = {}
for i in per_cfg:
    m = len(classes[fold(configs[i])])
    sizes[m] = sizes.get(m, 0) + 1
radiating = sum(c for m, c in sizes.items() if m > 1)
print(f"T5 fold-class sizes of the periodic configurations: {dict(sorted(sizes.items()))}")
print(f"   periodic configurations sitting in MULTI-member (radiating) classes "
      f"= {radiating} of {len(per_cfg)}")

# ---- T6: is any block pair also a fold-mate pair? ---------------------------
syn = {}
for i, v in enumerate(configs):
    syn.setdefault(syndrome(v), []).append(i)
coll = [(a, b) for m in syn.values() if len(m) > 1 for a, b in combinations(m, 2)]
blockpairs, foldmate_blockpairs = 0, 0
for a, b in coll:
    d = [configs[a][x] - configs[b][x] for x in range(n)]
    if proper_period(d) < n:
        blockpairs += 1
        if fold(configs[a]) == fold(configs[b]):
            foldmate_blockpairs += 1
print(f"T6 colliding pairs = {len(coll)}; block pairs = {blockpairs}; "
      f"block pairs that are ALSO fold mates = {foldmate_blockpairs}")

# ---- T7: the five-way equivalence, and class size = 2^B ---------------------
# B = number of fold sites y with ODD occupancy v(y)+v(y+n/2) == 1.
def Bcount(v):
    return sum(1 for y in range(n // 2) if (v[y] + v[y + n // 2]) % 2 == 1)


bad7 = sum(1 for k, m in classes.items()
           if len(m) != 2 ** Bcount(configs[m[0]]))
print(f"\nT7 fold classes whose size != 2^B : {bad7} of {len(classes)}")
singles = {i for k, m in classes.items() if len(m) == 1 for i in m}
b0 = {i for i, v in enumerate(configs) if Bcount(v) == 0}
oddnullset = {i for i, v in enumerate(configs)
              if all(sigma(v, r) == 0 for r in range(1, n, 2))}
print(f"   |fold-class singletons| = {len(singles)}; |B=0| = {len(b0)}; "
      f"|odd-null| = {len(oddnullset)}; |properly periodic| = {len(per_cfg)}")
print(f"   all four sets identical: "
      f"{singles == b0 == oddnullset == set(per_cfg)}")

# ---- T8: generality across cells --------------------------------------------
print("\nT8 generality (singletons == B=0 == (n/2)-periodic) at other cells:")


def cell(nn, tt):
    cfgs = [tuple(1 if x in S else 0 for x in range(nn))
            for S in combinations(range(nn), tt)]
    cls = {}
    for v in cfgs:
        cls.setdefault(tuple(v[y] + v[y + nn // 2] for y in range(nn // 2)),
                       []).append(v)
    sing = {v for m in cls.values() if len(m) == 1 for v in m}
    bz = {v for v in cfgs
          if all(v[y] == v[y + nn // 2] for y in range(nn // 2))}
    ok_size = all(len(m) == 2 ** sum(1 for y in range(nn // 2)
                                     if (m[0][y] + m[0][y + nn // 2]) % 2 == 1)
                  for m in cls.values())
    return len(cfgs), len(cls), len(sing), len(bz), sing == bz, ok_size


for nn, tt in [(8, 2), (8, 4), (16, 4), (16, 6), (16, 8), (32, 4), (32, 6)]:
    N, C, S, Z, eq, ok = cell(nn, tt)
    print(f"   n={nn:3d} t={tt}:  configs={N:6d} classes={C:6d} "
          f"singletons={S:5d} (n/2)-periodic={Z:5d}  identical={eq}  "
          f"size==2^B={ok}")

# ---- the elementary reason, stated ------------------------------------------
print("\nREASON (three lines, n = 2^v): a proper period d | n satisfies d | n/2;")
print("periodic with d | n/2 gives dd(x+n/2) = dd(x), antiperiodic gives")
print("dd(x+n/2) = -dd(x); together 2*dd = 0, hence dd = 0.  THE TWO CLASSES")
print("MEET ONLY AT ZERO -- the block channel is the COMPLEMENT of the")
print("radiation channel, not an object that happens to be silent in it.")

# ---- T9: the closed form for the dark set, and the parity consequence -------
from math import comb, log10
print("\nT9 closed form  |dark| = C(n/2, t/2)  (empty when t is ODD):")
for nn, tt in [(8, 2), (8, 4), (16, 4), (16, 6), (16, 8), (32, 4), (32, 6)]:
    print(f"   n={nn:3d} t={tt}: C({nn//2},{tt//2}) = {comb(nn//2, tt//2)}")
for nn, tt in [(16, 5), (16, 7), (32, 5)]:
    cfgs = [tuple(1 if x in S else 0 for x in range(nn))
            for S in combinations(range(nn), tt)]
    dark = [v for v in cfgs if all(v[y] == v[y + nn // 2]
                                   for y in range(nn // 2))]
    print(f"   n={nn:3d} t={tt} (ODD t): dark configurations = {len(dark)}")
N, T_ = 1 << 20, 520192
print(f"\n   prize instance n=2^20, t={T_}:  t is "
      f"{'EVEN' if T_ % 2 == 0 else 'ODD'}, so the dark set is NONEMPTY")
print(f"   log10 |dark| = {log10(comb(N//2, T_//2)):.1f}, "
      f"log10 |all| = {log10(comb(N, T_)):.1f}, "
      f"log10 dark fraction = "
      f"{log10(comb(N//2, T_//2)) - log10(comb(N, T_)):.1f}")

# ---- T10: how probability enters -- a KEYWORD sweep of the ledger -----------
import json, re
L = json.load(open('corpus/ledger.json'))
cl = L['claims']
cl = list(cl.values()) if isinstance(cl, dict) else cl
pats = {
    'counting/ensemble': r'uniform measure|annealed|ensemble average|equiprobab',
    'conditioning/Petz': r'Petz|Bayes|conditioning',
    'Born/|psi|^2':      r'Born',
    'other stochastic':  r'Glauber|Markov chain|random walk|Monte Carlo',
}
print("\nT10 KEYWORD sweep of corpus/ledger.json for probability's entrances "
      f"({len(cl)} claims):")
for k, pat in pats.items():
    hits = [c.get('id') for c in cl if re.search(pat, json.dumps(c), re.I)]
    print(f"   {k:20s} {len(hits):4d} rows")
print("   NOTE: keyword-based; this CANNOT prove that probability enters in no")
print("   other way.  It reports which entrances are BANKED, not how many exist.")

# ---- T11: is SPECTRAL darkness the same as the banked BAND darkness? --------
# band-dark (R162/R135): zero on the PROBE rows 1..q.  spectral-dark: zero on
# the ODD rows.  Different row sets -> test the implication both ways.
banddark = {i for i, v in enumerate(configs)
            if all(sigma(v, r) == 0 for r in range(1, q + 1))}
print(f"\nT11 spectral-dark = {len(oddnullset)}; band-dark (rows 1..{q}) = "
      f"{len(banddark)}; intersection = {len(oddnullset & banddark)}")
print(f"   spectral-dark that are band-dark: "
      f"{len(oddnullset & banddark)}/{len(oddnullset)}; "
      f"band-dark that are spectral-dark: "
      f"{len(oddnullset & banddark)}/{max(1,len(banddark))}")
odd_band = [r for r in range(1, q + 1) if r % 2 == 1]
print(f"   the band window {list(range(1,q+1))} contains ODD rows {odd_band}: "
      f"a spectral-dark configuration is forced to zero on those and on NO "
      f"other band row")

# ---- T12: the dark set IS the pullback image of the half-crystal ------------
half = [tuple(1 if x in S else 0 for x in range(n // 2))
        for S in combinations(range(n // 2), t // 2)]
pull = {tuple(list(w) + list(w)) for w in half}
print(f"\nT12 |half-crystal (n/2,t/2) configurations| = {len(half)}; "
      f"|pullback images| = {len(pull)}; "
      f"equals the dark set: {pull == {tuple(configs[i]) for i in oddnullset}}")
