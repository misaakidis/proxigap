"""INFORMATION CRYSTAL CENSUS — testing predictions P1-P4 of INFORMATION_CRYSTALS.md.

For G = mu_n, enumerate EXACTLY the crystal K = {T subset of mu_n : sum_{t in T} t = 0 in Z[zeta_n]}
(characteristic zero, exact integer arithmetic modulo Phi_n), then classify each member by whether
it partitions into disjoint rotated mu_l (l prime | n).

P1  species = prime divisors of n
P2  n = 2^a 3^b: two species, census strictly exceeds either alone
P3  ladder rung per divisor d | n, family C(n/d, m/d)
P4  exotics (non-decomposable) require >= 3 prime divisors of n (first at n = 30)
"""
import sys
from collections import defaultdict
from math import comb
sys.setrecursionlimit(10000)

def poly_div_exact(a, b):
    a = a[:]; db = len(b) - 1
    q = [0] * (len(a) - db)
    for i in range(len(a) - 1, db - 1, -1):
        c = a[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] -= c * b[j]
    return q

def cyclotomic(n):
    polys = {}
    for d in [d for d in range(1, n + 1) if n % d == 0]:
        num = [0] * (d + 1); num[0] = -1; num[d] = 1
        for e in sorted(polys):
            if d % e == 0 and e < d:
                num = poly_div_exact(num, polys[e])
        polys[d] = num
    return polys[n]

def powers_mod(n, phi):
    deg = len(phi) - 1
    cur = [0] * deg; cur[0] = 1
    res = []
    for _ in range(n):
        res.append(tuple(cur))
        new = [0] * (deg + 1)
        for i, c in enumerate(cur):
            new[i + 1] += c
        if new[deg]:
            c = new[deg]
            for i in range(deg + 1):
                new[i] -= c * phi[i]
        cur = new[:deg]
    return res

def prime_divisors(n):
    ps, m, d = [], n, 2
    while d * d <= m:
        if m % d == 0:
            ps.append(d)
            while m % d == 0: m //= d
        d += 1
    if m > 1: ps.append(m)
    return ps

def zero_sum_subsets(n):
    """All T subset Z/n with sum zeta^j = 0, exactly, by meet-in-the-middle."""
    phi = cyclotomic(n); deg = len(phi) - 1
    P = powers_mod(n, phi)
    h = n // 2
    left = defaultdict(list)
    for mask in range(1 << h):
        v = [0] * deg; m, idx = mask, 0
        while m:
            if m & 1:
                pj = P[idx]
                for t in range(deg): v[t] += pj[t]
            m >>= 1; idx += 1
        left[tuple(v)].append(mask)
    out = []
    for mask in range(1 << (n - h)):
        v = [0] * deg; m, idx = mask, 0
        while m:
            if m & 1:
                pj = P[h + idx]
                for t in range(deg): v[t] -= pj[t]
            m >>= 1; idx += 1
        lst = left.get(tuple(v))
        if lst:
            sh = mask << h
            for lm in lst: out.append(lm | sh)
    return out

def blocks_of(n):
    bs = []
    for l in prime_divisors(n):
        step = n // l
        for j in range(step):
            b = 0
            for i in range(l): b |= 1 << (j + i * step)
            bs.append((b, l))
    return bs

def decompose(mask, bs, memo):
    """Return a multiset (tuple) of species if mask partitions into disjoint prime-cosets, else None."""
    if mask == 0: return ()
    if mask in memo: return memo[mask]
    lb = mask & -mask
    for b, l in bs:
        if (b & lb) and (b & mask) == b:
            r = decompose(mask ^ b, bs, memo)
            if r is not None:
                memo[mask] = tuple(sorted(r + (l,)))
                return memo[mask]
    memo[mask] = None
    return None

print(f"{'n':>4} {'primes':>10} {'|K|':>10} {'decomp':>9} {'EXOTIC':>7} {'|K_2only|':>10} {'gain':>8}  species-seen")
print("-" * 88)
results = {}
for n in [8, 16, 9, 27, 12, 18, 24, 36, 15, 30]:
    ps = prime_divisors(n)
    K = zero_sum_subsets(n)
    bs = blocks_of(n)
    memo = {}
    dec = exotic = 0
    species_seen = set()
    by_size = defaultdict(int)
    for T in K:
        sz = bin(T).count('1'); by_size[sz] += 1
        d = decompose(T, bs, memo)
        if d is None: exotic += 1
        else:
            dec += 1
            species_seen.update(d)
    # how many are unions of mu_2-cosets alone (the campaign's only species)
    if 2 in ps:
        k2 = 1 << (n // 2)
    else:
        k2 = 1
    gain = len(K) / k2 if k2 else float('nan')
    results[n] = (ps, len(K), dec, exotic, k2, by_size, sorted(species_seen))
    print(f"{n:>4} {str(ps):>10} {len(K):>10} {dec:>9} {exotic:>7} {k2:>10} {gain:>8.2f}  {sorted(species_seen)}")

print()
print("P3 -- the ladder: family size C(n/d, m/d) at m = n/2 (rate 1/2), per divisor d | n")
print(f"{'n':>4}  " + "  ".join(f"d={d}" for d in range(1, 9)))
for n in [16, 24, 36, 30]:
    row = []
    for d in range(1, 9):
        if n % d == 0 and (n // 2) % d == 0:
            row.append(f"{comb(n // d, (n // 2) // d):>8}")
        else:
            row.append(f"{'-':>8}")
    print(f"{n:>4}  " + " ".join(row))

print()
print("census by size (nonzero rows only)")
for n in [16, 12, 18, 24, 30]:
    ps, tot, dec, ex, k2, by_size, sp = results[n]
    row = " ".join(f"{s}:{c}" for s, c in sorted(by_size.items()) if c)
    print(f"n={n:>3} ({'*'.join(map(str,ps))}): {row}")

# ---- follow-up: where do exotics first appear, and what is the smallest one? ----
print()
print("EXOTIC ANALYSIS at n = 30 (2*3*5)")
n = 30
K = zero_sum_subsets(n); bs = blocks_of(n); memo = {}
ex_by_size = defaultdict(int); tot_by_size = defaultdict(int); smallest = None
for T in K:
    sz = bin(T).count('1'); tot_by_size[sz] += 1
    if decompose(T, bs, memo) is None:
        ex_by_size[sz] += 1
        if smallest is None or sz < smallest[0]:
            smallest = (sz, T)
for s in sorted(tot_by_size):
    if ex_by_size[s]:
        print(f"  size {s:>2}: {ex_by_size[s]:>6} exotic / {tot_by_size[s]:>6} total"
              f"  ({100*ex_by_size[s]/tot_by_size[s]:.1f}%)")
sz, T = smallest
print(f"  smallest exotic: size {sz}, support {sorted(j for j in range(n) if T >> j & 1)}")

# the radical law, checked
print()
print("RADICAL LAW  |K(mu_n)| =? |K(mu_rad(n))|^(n/rad(n))")
def rad(n):
    r = 1
    for p in prime_divisors(n): r *= p
    return r
base = {2: 2, 3: 2, 6: 10, 15: 38, 30: 146854}
for n, k in [(8,16),(16,256),(9,8),(27,512),(12,100),(18,1000),(24,10000),(36,1000000),(15,38),(30,146854)]:
    r = rad(n); pred = base[r] ** (n // r)
    print(f"  n={n:>3}  rad={r:>3}  |K(mu_rad)|={base[r]:>7}  predicted {pred:>10}  measured {k:>10}  {'OK' if pred==k else 'MISMATCH'}")
