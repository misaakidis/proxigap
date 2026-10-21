#!/usr/bin/env python3
"""Spreading of anti-real signatures from N = 32 to N = 64 (dominant sporadic shape: pairs + 4 singles).
Level N: singles S (antipodal-free 4-sets of mu_N), v = e_1(S); bulks U (subsets of mu_{N/2} of size N/2 - 3 ... the pairs' squares), u = e_{k}(U)
with k = (|U| - 1)/2 (k = 2 for |U| = 5 at N = 32; k = 6 for |U| = 13 at N = 64). Zero <=> A(u) = A(v) and a root of unity equals 1.
Full signatures (all odd primes) for singles; small-prime signatures (odd l < 4096) for both."""
import itertools, random, json, sys, time
from collections import Counter, defaultdict
import flint
T0 = time.time()
SMALL = [l for l in range(3, 4096) if all(l % d for d in range(2, int(l ** 0.5) + 1))]
def elem_e(points, N, k):
    H = N // 2; E = [[1] + [0] * (H - 1)] + [[0] * H for _ in range(k)]
    for x in points:
        x %= N
        for m in range(k, 0, -1):
            prev = E[m - 1]; cur = E[m]
            for i, c in enumerate(prev):
                if c:
                    j = i + x
                    if j < H: cur[j] += c
                    elif j < N: cur[j - H] -= c
                    else: cur[j - N] += c
    return E
FAC = {}
def facs(l, N):
    key = (l, N)
    if key not in FAC:
        H = N // 2; P = flint.nmod_poly([1] + [0] * (H - 1) + [1], l); FAC[key] = [f for f, e in P.factor()[1]]
    return FAC[key]
def recip(f, l):
    c = [int(x) for x in f.coeffs()]; c = list(reversed(c)); inv = pow(c[-1], l - 2, l); return flint.nmod_poly([(x * inv) % l for x in c], l)
def anti_at(v, l, N):
    fs = facs(l, N); pv = flint.nmod_poly([c % l for c in v], l)
    fl = [f for f in fs if pv % f == 0]
    if not fl: return None
    keys = [tuple(int(x) for x in f.coeffs()) for f in fl]; ks = set(keys)
    anti = tuple(sorted(k for f, k in zip(fl, keys) if tuple(int(x) for x in recip(f, l).coeffs()) not in ks))
    return anti or None
def conj_moves(l, N):
    # complex conjugation moves the primes above l iff -1 is not a power of l mod N
    x = 1
    for _ in range(N):
        x = x * l % N
        if x == N - 1: return False
        if x == 1: break
    return True
def sig_small(v, N):
    out = []
    for l in SMALL:
        if not conj_moves(l, N): continue
        a = anti_at(v, l, N)
        if a: out.append((l, a))
    return tuple(out)
def sig_full(v, N):
    H = N // 2; n = abs(int(flint.fmpz_poly(v).resultant(flint.fmpz_poly([1] + [0] * (H - 1) + [1]))))
    if n == 0: return None
    out = []
    for l, e in flint.fmpz(n).factor():
        l = int(l)
        if l == 2 or not conj_moves(l, N): continue
        a = anti_at(v, l, N)
        if a: out.append((l, a))
    return tuple(out)
def singles(N, nsamp, rnd):
    h = N // 2; allP = None
    out = set()
    while len(out) < nsamp:
        P = rnd.sample(range(h), 4); out.add(tuple(sorted(p + h * rnd.randrange(2) for p in P)))
    return sorted(out)
def stats(sigs):
    nz = [s for s in sigs if s]; primes = Counter(l for s in nz for l, _ in s)
    return dict(n=len(sigs), nonzero=len(nz), classes=len(set(nz)), primes_top=primes.most_common(8), n_primes=len(primes))
if __name__ == "__main__":
    rnd = random.Random(7); res = {}
    # level 32
    U32 = list(itertools.combinations(range(16), 5)); u32 = {U: elem_e([2 * y for y in U], 32, 3) for U in U32}
    S32 = []
    for P in itertools.combinations(range(16), 4):
        for sg in itertools.product((0, 1), repeat=4): S32.append(tuple(sorted(p + 16 * s for p, s in zip(P, sg))))
    v32 = {S: elem_e(S, 32, 3) for S in S32}
    sU32 = {U: sig_small(u32[U][2], 32) for U in U32}; sS32f = {S: sig_full(v32[S][1], 32) for S in S32}
    sS32 = {S: tuple(x for x in (sS32f[S] or ()) if x[0] < 4096) for S in S32}
    res['N32_bulks_small'] = stats(list(sU32.values())); res['N32_singles_full'] = stats([s or () for s in sS32f.values()])
    print(json.dumps({k: res[k] for k in res})); sys.stdout.flush()
    # level 64
    U64 = set()
    while len(U64) < 20000: U64.add(tuple(sorted(rnd.sample(range(32), 13))))
    U64 = sorted(U64); u64 = {U: elem_e([2 * y for y in U], 64, 7) for U in U64}
    sU64 = {U: sig_small(u64[U][6], 64) for U in U64}
    print("bulks64 done %.0fs" % (time.time() - T0)); sys.stdout.flush()
    S64 = singles(64, 100000, rnd); v64 = {S: elem_e(S, 64, 3) for S in S64}
    sS64f = {S: sig_full(v64[S][1], 64) for S in S64}
    sS64 = {S: tuple(x for x in (sS64f[S] or ()) if x[0] < 4096) for S in S64}
    import pickle; pickle.dump((Counter(sU64.values()), Counter((s or ()) for s in sS64f.values()), Counter(sU32.values()), Counter((s or ()) for s in sS32f.values())), open("dists.pkl", "wb"))
    res["N64_bulks_small"] = stats(list(sU64.values())); res['N64_singles_full'] = stats([s or () for s in sS64f.values()])
    res['N64_singles_full_all_small'] = sum(1 for S in S64 if sS64f[S] is not None and all(l < 4096 for l, _ in sS64f[S]))
    print(json.dumps({k: res[k] for k in ('N64_bulks_small', 'N64_singles_full', 'N64_singles_full_all_small')})); sys.stdout.flush()
    # coincidences at level 64 among samples (small-prime signatures, singles whose full signature is small-prime only), exact zero test
    gU = defaultdict(list)
    for U, s in sU64.items():
        if s: gU[s].append(U)
    H = 32; ncoin = 0; nzero = 0; ratio = Counter()
    def mulz(a, b):
        r = [0] * H
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        k = i + j
                        if k < H: r[k] += x * y
                        else: r[k - H] -= x * y
        return r
    for S in S64:
        sf = sS64f[S]
        if not sf or any(l >= 4096 for l, _ in sf): continue
        for U in gU.get(sf, []):
            if any((x % 32) in U for x in S): continue
            ncoin += 1
            lhs = mulz(u64[U][7], v64[S][1]); rhs = mulz(u64[U][6], v64[S][3])
            if lhs == rhs: nzero += 1
    res['N64_sample_coincidences'] = ncoin; res['N64_sample_zeros_among_them'] = nzero
    from math import comb
    scale = comb(32, 13) / len(U64) * (comb(32, 4) * 16) / len(S64)
    res['N64_scaled_coincidences'] = ncoin * scale; res['N64_scaled_zeros'] = nzero * scale
    print(json.dumps({k: res[k] for k in ('N64_sample_coincidences', 'N64_sample_zeros_among_them', 'N64_scaled_coincidences', 'N64_scaled_zeros')}), "%.0fs" % (time.time() - T0))
