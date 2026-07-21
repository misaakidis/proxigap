#!/usr/bin/env python3
"""
blockfree_census_B4.py -- B=4 block-free worst-case census on the one-factor-log-n strip
(2026-07-21, measurement agent; charge item 1 + item 3 kill-test).

CELLS. n = 32, w in {4,5} (d0 = 8, B = 4 for both), m in {8, 10} full band, m = 12 on a
recorded subset of primes (budget cap, NOT silent -- see M12_PRIMES).  Prime band: ALL
p = 1 mod 32 with 97 = p_min <= p <= 6000, list + count recorded in the JSON.

Per (m, w, p), on the BLOCK-FREE stratum (no full mu_8-coset in M, i.e. no full residue
class mod B=4 in exponent coordinates -- convention of what_the_blocks_are.md /
sr_pair_search.py):
  - fibre-count distribution over z (size histogram over occupied cells),
  - max_z and the sector where it lives (zero / short(depth s>=1) / bulk),
  - per-sector aggregates: subset mass, occupied cells, max, vs per-sector uniform
    counting null (Poisson over the sector's cell count, raw and orbit-corrected),
  - G_bf(0) exactly, Lambda_0 = C(B, m/d0) reference,
  - total accidental collision pairs sum_z C(G,2) vs the uniform floor
    E_U = C(N_bf,2)/p^w (block-free char-0 collisions are impossible by Claim A of
    ess_shadow_framing.md, so EVERY same-fibre block-free pair is an accident),
  - orbit-event conversion (dilation quantisation, sieber_richter_measurements.md 8.1 F2).

SECTORS (dilation z_j -> c^j z_j, c in mu_n): depth s = v2(gcd(support of z));
zero = z=0 (stab 32, orbit 1); s=0 = bulk (stab 1, orbit 32); s=1 short (stab 2,
orbit 16); s=2 (stab 4, orbit 8).  For w<=5 the support is in {1..5} so s <= 2.

UNITS: fibre sizes and pair counts are SUBSET counts / unordered subset pairs;
orbit-event rows are marked 'ev'.

CORRECTNESS CHECKS (subcommand selfcheck): block-free counts vs inclusion-exclusion;
engine fibre histogram vs an independent dict-based brute force at m=4; dilation
symmetry G(z) = G(c.z) asserted on sampled fibres in every census cell.

KILL-TEST (subcommand killtest; charge item 3, norm_per_rung_and_orbit_slices.md 2.5):
n = 16, w = 4 (d0 = 8, B = 2), p = 1153, exhaustive over all 2^16 subsets: the
norm-per-rung threshold for k <= 12 is p > ~578, so at p = 1153 the theorem candidate
demands ZERO block-free same-fibre pairs with k = |M Delta M'| <= 12.  Zero is only a
convention check (one-sided power: annealed expectation is << 1 anyway); NONZERO kills
the theorem.

ENGINEERING: block-free m-combinations of Z/32 streamed once to an int8 memmap;
per prime, syndromes via one table gather + mul-mod ladder (z_j = sum (h^e)^j), packed
into int64 base-p keys (p^5 < 2^63 needs p <= 6208 -- asserted); ONE sort serves both
w=5 (key) and w=4 (key//p, still sorted); run-length encoding gives fibres.

Usage:
  python3 experiments/blockfree_census_B4.py selfcheck
  python3 experiments/blockfree_census_B4.py census m8|m10|m12
  python3 experiments/blockfree_census_B4.py killtest
Output JSON: SCRATCH/bf_census_B4_<tag>.json
"""
import sys, os, json, time, math, itertools
from collections import Counter

import numpy as np
from sympy import isprime, primitive_root

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
os.makedirs(SCRATCH, exist_ok=True)

N32 = 32
CHUNK = 4_000_000
M12_PRIMES = [97, 193, 257, 353, 3041, 5953]   # explicit budget cap for m=12 (recorded)
RNG = np.random.default_rng(20260721)


# ---------------------------------------------------------------- primes / roots

def band_primes(n=32, lo=97, hi=6000):
    return [p for p in range(lo, hi + 1) if p % n == 1 and isprime(p)]


_H_CACHE = {}
def order_n_element(p, n):
    """Deterministic order-n element of F_p^*: h = g^((p-1)/n), g = sympy's
    primitive_root.  Cached per (p, n) -- single coordinate system per prime
    (the mu_list double-call bug recorded in sieber_richter_measurements.md)."""
    key = (p, n)
    if key not in _H_CACHE:
        assert (p - 1) % n == 0
        g = primitive_root(p)
        h = pow(g, (p - 1) // n, p)
        assert pow(h, n // 2, p) != 1, (p, n)
        _H_CACHE[key] = h
    return _H_CACHE[key]


# ---------------------------------------------------------------- combo memmaps

def bf_count_formula(n, m, B, d0):
    """Inclusion-exclusion: subsets containing >= 1 full block."""
    total = math.comb(n, m)
    bad = 0
    for j in range(1, B + 1):
        if j * d0 > m:
            break
        bad += (-1) ** (j + 1) * math.comb(B, j) * math.comb(n - j * d0, m - j * d0)
    return total - bad


def build_bf_memmap(n, m, B, d0, tag):
    """Stream all m-combinations of range(n); keep the block-free ones
    (no residue class mod B fully contained) in an int8 memmap (N_bf, m)."""
    path = os.path.join(SCRATCH, f"bf_combos_{tag}.npy")
    nbf_expected = bf_count_formula(n, m, B, d0)
    if os.path.exists(path) and os.path.getsize(path) == nbf_expected * m:
        return path, nbf_expected
    mm = np.memmap(path, dtype=np.int8, mode="w+", shape=(nbf_expected, m))
    it = itertools.combinations(range(n), m)
    pos, t0 = 0, time.time()
    while True:
        flat = np.fromiter(
            itertools.chain.from_iterable(itertools.islice(it, CHUNK)),
            dtype=np.int8)
        if flat.size == 0:
            break
        arr = flat.reshape(-1, m)
        res = arr % B
        full = np.zeros(len(arr), dtype=bool)
        for j in range(B):
            full |= (res == j).sum(axis=1) == d0
        keep = arr[~full]
        mm[pos:pos + len(keep)] = keep
        pos += len(keep)
    assert pos == nbf_expected, (pos, nbf_expected)
    mm.flush(); del mm
    print(f"  [build] {tag}: N_bf = {pos} (= incl-excl) in {time.time()-t0:.0f}s")
    return path, nbf_expected


# ---------------------------------------------------------------- syndrome keys

def syndrome_keys(bf, nbf, m, p, h, n, wmax=5):
    """Sorted int64 base-p keys (z_1..z_wmax) for every block-free subset."""
    assert p ** wmax < 2 ** 63
    Hs = np.array([pow(h, e, p) for e in range(n)], dtype=np.int32)
    key = np.empty(nbf, dtype=np.int64)
    for a in range(0, nbf, CHUNK):
        b = min(a + CHUNK, nbf)
        idx = bf[a:b].astype(np.intp)
        X = Hs[idx]                              # (chunk, m) int32, values < p
        k = (X.sum(axis=1, dtype=np.int64) % p)  # z_1
        Y = X.copy()
        for _ in range(2, wmax + 1):
            Y *= X
            Y %= p
            k = k * p + (Y.sum(axis=1, dtype=np.int64) % p)
        key[a:b] = k
    key.sort()
    return key


# ---------------------------------------------------------------- sector algebra

def digits_of(keys, p, w):
    """(len, w) int32 digit array z_1..z_w from base-p keys."""
    out = np.empty((len(keys), w), dtype=np.int32)
    r = keys.copy()
    for j in range(w - 1, -1, -1):
        out[:, j] = r % p
        r //= p
    return out


def sector_codes(dig):
    """0 = zero, 1 = bulk (some odd-j coord != 0), 2 = short depth1 (gcd supp = 2),
    3 = depth2 (support subset of {4})."""
    w = dig.shape[1]
    nz = dig != 0
    anynz = nz.any(axis=1)
    odd = nz[:, 0::2].any(axis=1)                 # j = 1,3,5 -> columns 0,2,4
    code = np.zeros(len(dig), dtype=np.int8)
    code[anynz & odd] = 1
    # among even-only support: depth2 iff only j=4 (column 3) is nonzero
    even_only = anynz & ~odd
    if w >= 4:
        d2 = even_only & ~nz[:, 1] & nz[:, 3]
        code[even_only] = 2
        code[d2] = 3
    else:
        code[even_only] = 2
    return code


SECTOR_NAMES = {0: "zero", 1: "bulk", 2: "short_s1", 3: "s2"}
ORBIT_SIZE = {0: 1, 1: 32, 2: 16, 3: 8}          # syndrome-orbit size at n = 32


def sector_cells(p, w):
    """Cell counts per sector code."""
    if w == 5:
        return {0: 1, 1: p**5 - p**2, 2: (p - 1) * p, 3: p - 1}
    if w == 4:
        return {0: 1, 1: p**4 - p**2, 2: (p - 1) * p, 3: p - 1}
    if w == 3:
        return {0: 1, 1: p**3 - p, 2: p - 1, 3: 0}
    raise ValueError(w)


def pois_tail_ge(lam, t):
    """P(Pois(lam) >= t), exact summation."""
    if t <= 0:
        return 1.0
    term, s = math.exp(-lam), math.exp(-lam)
    for i in range(1, t):
        term *= lam / i
        s += term
    return max(0.0, 1.0 - s)


def null_max(lam, cells):
    """Largest t with cells * P(Pois >= t) >= 1 (counting-null max)."""
    if cells <= 0 or lam <= 0:
        return 0
    t = 1
    while cells * pois_tail_ge(lam, t) >= 1.0 and t < 10_000:
        t += 1
    return t - 1


# ---------------------------------------------------------------- census stats

def cell_stats(key_sorted, p, w, n, nbf, h, ndil_check=64):
    """All per-cell statistics from a sorted key array."""
    t0 = time.time()
    bnd = np.flatnonzero(np.diff(key_sorted)) + 1
    starts = np.concatenate(([0], bnd))
    counts = np.diff(np.concatenate((starts, [len(key_sorted)])))
    uniq = key_sorted[starts]
    assert counts.sum() == nbf

    hist = np.bincount(counts)
    pairs_total = int((counts.astype(object) * (counts - 1) // 2).sum())

    # sector aggregates over occupied cells (chunked digit decode)
    agg = {c: dict(mass=0, cells=0, max=0) for c in SECTOR_NAMES}
    top = []            # (count, key) candidates for global top-5
    thresh = max(2, int(counts.max()) - 3)
    for a in range(0, len(uniq), CHUNK):
        b = min(a + CHUNK, len(uniq))
        dig = digits_of(uniq[a:b], p, w)
        code = sector_codes(dig)
        cnt = counts[a:b]
        for c in SECTOR_NAMES:
            sel = code == c
            if sel.any():
                agg[c]["mass"] += int(cnt[sel].sum())
                agg[c]["cells"] += int(sel.sum())
                agg[c]["max"] = max(agg[c]["max"], int(cnt[sel].max()))
        big = cnt >= thresh
        for kk, cc in zip(uniq[a:b][big], cnt[big]):
            top.append((int(cc), int(kk)))
    top.sort(reverse=True)
    top5 = []
    for cc, kk in top[:5]:
        d = digits_of(np.array([kk]), p, w)[0]
        top5.append(dict(count=cc, z=[int(x) for x in d],
                         sector=SECTOR_NAMES[int(sector_codes(d[None, :])[0])]))

    # G_bf(0)
    i = np.searchsorted(key_sorted, 0)
    g0 = int(np.searchsorted(key_sorted, 0, side="right") - i)

    # dilation symmetry check: sampled occupied cells must have G(c.z) = G(z)
    ns = min(ndil_check, len(uniq))
    samp = RNG.choice(len(uniq), size=ns, replace=False)
    hp = [pow(h, j, p) for j in range(1, w + 1)]
    viol = 0
    dig = digits_of(uniq[samp], p, w)
    for row, cnt in zip(dig, counts[samp]):
        z2 = 0
        for j in range(w):
            z2 = z2 * p + (int(row[j]) * hp[j]) % p
        lo = np.searchsorted(key_sorted, z2)
        hi = np.searchsorted(key_sorted, z2, side="right")
        if hi - lo != cnt:
            viol += 1
    assert viol == 0, f"dilation symmetry violated in {viol}/{ns} samples"

    # nulls
    cells = sector_cells(p, w)
    EU = (nbf * (nbf - 1) // 2) / p ** w
    per_sector = {}
    for c, name in SECTOR_NAMES.items():
        cl = cells[c]
        mass = agg[c]["mass"]
        lam = nbf * (cl / p ** w) / cl if cl else 0.0    # uniform null intensity
        per_sector[name] = dict(
            mass=mass, cells_occupied=agg[c]["cells"], max=agg[c]["max"],
            cells_total=cl,
            null_mass=nbf * cl / p ** w,
            null_max_raw=null_max(nbf / p ** w, cl),
            null_max_orbit=null_max(nbf / p ** w, cl // ORBIT_SIZE[c] or (1 if cl else 0)))
    mx = int(counts.max())
    mxsec = max((agg[c]["max"], SECTOR_NAMES[c]) for c in SECTOR_NAMES)[1]
    return dict(
        occupied=len(uniq), max=mx, max_sector=mxsec,
        hist={int(s): int(c) for s, c in enumerate(hist) if c and s},
        top5=top5, G0=g0, pairs=pairs_total,
        E_U_pairs=EU, pairs_over_EU=(pairs_total / EU if EU > 0 else None),
        E_events=EU / 32.0,
        lam_global=nbf / p ** w,
        sectors=per_sector,
        dilation_checked=ns, dilation_violations=viol,
        secs=round(time.time() - t0, 1))


def census(m, primes, tag):
    n, d0, B = 32, 8, 4
    lam0 = math.comb(B, m // d0) if m % d0 == 0 else 0
    path, nbf = build_bf_memmap(n, m, B, d0, f"n32_m{m}")
    bf = np.memmap(path, dtype=np.int8, mode="r", shape=(nbf, m))
    out = dict(n=n, m=m, d0=d0, B=B, N_bf=nbf, C_nm=math.comb(n, m),
               Lambda0_fullstratum=lam0, primes=primes, n_primes=len(primes),
               units="subset counts / unordered subset pairs; 'ev' = orbit events",
               cells={})
    for p in primes:
        t0 = time.time()
        h = order_n_element(p, n)
        key5 = syndrome_keys(bf, nbf, m, p, h, n, wmax=5)
        st5 = cell_stats(key5, p, 5, n, nbf, h)
        key4 = key5 // p                      # sorted, since key5 = key4*p + z5
        del key5
        st4 = cell_stats(key4, p, 4, n, nbf, h)
        del key4
        out["cells"][f"p{p}_w4"] = st4
        out["cells"][f"p{p}_w5"] = st5
        print(f"  m={m} p={p}: w4 max={st4['max']}({st4['max_sector']}) "
              f"pairs={st4['pairs']} r={st4['pairs_over_EU'] and round(st4['pairs_over_EU'],5)} | "
              f"w5 max={st5['max']}({st5['max_sector']}) pairs={st5['pairs']} "
              f"[{time.time()-t0:.0f}s]")
        with open(os.path.join(SCRATCH, f"bf_census_B4_{tag}.json"), "w") as f:
            json.dump(out, f, indent=1)
    return out


# ---------------------------------------------------------------- selfcheck

def selfcheck():
    n, B, d0 = 32, 4, 8
    print("[selfcheck] block-free counts (incl-excl):",
          {m: bf_count_formula(n, m, B, d0) for m in (8, 10, 12)})
    # independent dict-based brute force at m=4, p=97, w=4 and 5
    p = 97
    h = order_n_element(p, n)
    mu = [pow(h, e, p) for e in range(n)]
    fib = {4: Counter(), 5: Counter()}
    for M in itertools.combinations(range(n), 4):
        z = []
        for j in range(1, 6):
            z.append(sum(pow(mu[e], j, p) for e in M) % p)
        fib[4][tuple(z[:4])] += 1
        fib[5][tuple(z)] += 1
    path, nbf = build_bf_memmap(n, 4, B, d0, "n32_m4")
    bf = np.memmap(path, dtype=np.int8, mode="r", shape=(nbf, 4))
    key5 = syndrome_keys(bf, nbf, 4, p, h, n, wmax=5)
    st5 = cell_stats(key5, p, 5, n, nbf, h)
    key4 = key5 // p
    st4 = cell_stats(key4, p, 4, n, nbf, h)
    for w, st in ((4, st4), (5, st5)):
        bh = Counter(fib[w].values())
        assert st["hist"] == {int(k): int(v) for k, v in bh.items()}, (w, st["hist"], bh)
        assert st["max"] == max(fib[w].values())
        assert st["G0"] == fib[w].get(tuple([0] * w), 0)
    print(f"[selfcheck] m=4 p=97 engine == dict brute force (w=4 and w=5): "
          f"hist/max/G0 all equal; N_bf={nbf}; dilation checks passed inside cell_stats")


# ---------------------------------------------------------------- kill-test

def killtest():
    """n=16, w=4, p=1153 exhaustive; norm_per_rung 2.5 cell."""
    n, w, p, d0, B = 16, 4, 1153, 8, 2
    h = order_n_element(p, n)
    mu = [pow(h, e, p) for e in range(n)]
    even_mask = sum(1 << e for e in range(0, n, 2))
    odd_mask = sum(1 << e for e in range(1, n, 2))
    res = dict(n=n, w=w, p=p, d0=d0, B=B, h=h,
               threshold_claim="(1/(2*gamma))(1+log2 k) bits; gamma=1/4 -> k<=12 needs p>576",
               per_m={})
    total_bf_pairs_k12 = 0
    total_bf_pairs_any = 0
    for m in range(1, n):
        fib = {}
        for M in itertools.combinations(range(n), m):
            mask = sum(1 << e for e in M)
            bfree = (mask & even_mask) != even_mask and (mask & odd_mask) != odd_mask
            z = tuple(sum(pow(mu[e], j, p) for e in M) % p for j in range(1, w + 1))
            fib.setdefault(z, []).append((mask, bfree))
        pairs_any = pairs_bf = pairs_bf_k12 = 0
        examples = []
        for z, lst in fib.items():
            if len(lst) < 2:
                continue
            for (ma, ba), (mb, bb) in itertools.combinations(lst, 2):
                pairs_any += 1
                if ba and bb:
                    pairs_bf += 1
                    k = bin(ma ^ mb).count("1")
                    if k <= 12:
                        pairs_bf_k12 += 1
                        examples.append((ma, mb, k))
        total_bf_pairs_any += pairs_bf
        total_bf_pairs_k12 += pairs_bf_k12
        res["per_m"][m] = dict(pairs_all_strata=pairs_any, pairs_blockfree=pairs_bf,
                               pairs_blockfree_k_le_12=pairs_bf_k12,
                               examples=examples[:5])
        if pairs_any:
            print(f"  m={m}: all-strata pairs={pairs_any} bf={pairs_bf} bf(k<=12)={pairs_bf_k12}")
    res["TOTAL_blockfree_pairs_k_le_12"] = total_bf_pairs_k12
    res["TOTAL_blockfree_pairs_any_k"] = total_bf_pairs_any
    res["verdict"] = ("ZERO block-free collisions (convention check passed; one-sided power)"
                      if total_bf_pairs_any == 0 else "NONZERO -- THEOREM KILLED, escalate")
    with open(os.path.join(SCRATCH, "bf_census_B4_killtest.json"), "w") as f:
        json.dump(res, f, indent=1)
    print("[killtest]", res["verdict"])
    return res


# ---------------------------------------------------------------- main

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "selfcheck"
    primes = band_primes()
    print(f"[band] {len(primes)} primes = 1 mod 32 in [97, 6000]: {primes}")
    if cmd == "selfcheck":
        selfcheck()
    elif cmd == "killtest":
        killtest()
    elif cmd == "census":
        which = sys.argv[2] if len(sys.argv) > 2 else "m8"
        if which == "m8":
            census(8, primes, "m8")
        elif which == "m10":
            census(10, primes, "m10")
        elif which == "m12":
            print(f"[budget cap, recorded] m=12 runs on {M12_PRIMES} only")
            census(12, M12_PRIMES, "m12")
    else:
        raise SystemExit(f"unknown subcommand {cmd}")
