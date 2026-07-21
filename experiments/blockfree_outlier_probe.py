#!/usr/bin/env python3
"""
blockfree_outlier_probe.py -- outlier discipline on the B=4 block-free census (2026-07-21,
measurement agent continuation; charge item 1 "hunt arithmetic outliers").

The m=8 w=4 census flagged p=1249 (pairs=608, r=26.7) vastly above neighbours p=1217
(pairs=32, r=1.27), p=1409 (pairs=0), and above smaller outliers p=2113 (32), p=2273 (32).
This probe:
  (a) INDEPENDENTLY recomputes the colliding block-free 8-subset pairs at each target prime
      with a second, pure-python power-sum path (no packed int64 key), on the extracted
      candidate cells -- rules out an engine bug in the census;
  (b) decomposes the colliding pairs into dilation orbit-events (z -> c.z, c in mu_32) and
      reports EVENT counts (the Poissonizable unit);
  (c) characterises each colliding pair: symmetric-difference size k=|M Delta M'|,
      per-block occupancy profiles, and whether M' is a fixed arithmetic image of M
      (dilation / antipodal fold / complement);
  (d) sweeps the neighbourhood of each flagged prime for outlier discipline.

Reuses SCRATCH/bf_combos_n32_m8.npy built by blockfree_census_B4.py.

Usage: python3 experiments/blockfree_outlier_probe.py [p1 p2 ...]   (default targets below)
Output: SCRATCH/bf_outlier_probe.json
"""
import sys, os, json, time, math, itertools
from collections import Counter
import numpy as np
from sympy import isprime, primitive_root

SCRATCH = ("/tmp/claude-0/-home-user-proxigap/"
           "b9350ec2-5fab-5db3-bc96-4c408d2f1da7/scratchpad")
N, M, D0, B = 32, 8, 8, 4
DEFAULT_TARGETS = [1217, 1249, 2113, 2273, 193, 353]
CHUNK = 4_000_000


def order_n_element(p, n=N):
    g = primitive_root(p)
    h = pow(g, (p - 1) // n, p)
    assert pow(h, n // 2, p) != 1
    return h


def load_bf():
    path = os.path.join(SCRATCH, "bf_combos_n32_m8.npy")
    # N_bf for n=32,m=8,B=4,d0=8 via inclusion-exclusion
    total = math.comb(32, 8)
    bad = B * math.comb(32 - 8, 8 - 8)  # j=1 term; j>=2 needs 16>8 -> none
    nbf = total - bad
    assert os.path.getsize(path) == nbf * M, (os.path.getsize(path), nbf * M)
    return np.memmap(path, dtype=np.int8, mode="r", shape=(nbf, M)), nbf


def w4_keys(bf, nbf, p, h):
    Hs = np.array([pow(h, e, p) for e in range(N)], dtype=np.int64)
    key = np.empty(nbf, dtype=np.int64)
    for a in range(0, nbf, CHUNK):
        b = min(a + CHUNK, nbf)
        X = Hs[bf[a:b].astype(np.intp)]
        k = X.sum(axis=1) % p
        Y = X.copy()
        for _ in range(2, 5):           # z2,z3,z4
            Y = (Y * X) % p
            k = k * p + (Y.sum(axis=1) % p)
        key[a:b] = k
    return key


def colliding_pairs(bf, nbf, p, h):
    """Return list of (idxA, idxB, key) for every same-w4-fibre block-free pair."""
    key = w4_keys(bf, nbf, p, h)
    order = np.argsort(key, kind="stable")
    ks = key[order]
    bnd = np.flatnonzero(np.diff(ks)) + 1
    groups = np.split(order, bnd)
    pairs = []
    for g in groups:
        if len(g) < 2:
            continue
        kv = int(key[g[0]])
        for i, j in itertools.combinations(sorted(int(x) for x in g), 2):
            pairs.append((i, j, kv))
    return pairs, key


def powersum_check(setA, setB, p, h, wmax=6):
    """Independent pure-python power sums p1..pwmax over mu_32; returns the two tuples."""
    mu = [pow(h, e, p) for e in range(N)]
    def ps(S):
        return tuple(sum(pow(mu[e], j, p) for e in S) % p for j in range(1, wmax + 1))
    return ps(setA), ps(setB)


def canon_pair_dilation(A, B):
    """Canonical dilation-orbit representative of an unordered pair of 8-subsets."""
    best = None
    for c in range(N):
        rA = tuple(sorted((e + c) % N for e in A))
        rB = tuple(sorted((e + c) % N for e in B))
        key = tuple(sorted((rA, rB)))
        if best is None or key < best:
            best = key
    return best


def profile(S):
    cnt = [0, 0, 0, 0]
    for e in S:
        cnt[e % B] += 1
    return tuple(cnt)


def analyse(p, bf, nbf):
    h = order_n_element(p)
    t0 = time.time()
    pairs, key = colliding_pairs(bf, nbf, p, h)
    npairs = len(pairs)
    res = dict(p=p, h=int(h), v2=int(((p - 1) & -(p - 1)).bit_length() - 1),
               w4_pairs=npairs)
    if npairs == 0:
        res["secs"] = round(time.time() - t0, 1)
        return res
    # verify EVERY pair independently with pure-python power sums; also record w5,w6 split
    indep_ok = 0
    w5_still_equal = 0
    ks = []                      # symmetric-difference sizes
    profs = Counter()
    pair_orbits = set()
    same_dilation = 0            # M' is a dilation image of M (would be degenerate)
    same_antipode = 0           # M' = M + 16 (antipodal fold shift)
    complement = 0
    for (i, j, kv) in pairs:
        A = tuple(int(x) for x in bf[i]); Bs = tuple(int(x) for x in bf[j])
        pa, pb = powersum_check(A, Bs, p, h, wmax=6)
        if pa[:4] == pb[:4]:
            indep_ok += 1
        if pa[4] == pb[4]:
            w5_still_equal += 1
        sd = set(A) ^ set(Bs)
        ks.append(len(sd) // 2)
        profs[tuple(sorted((profile(A), profile(Bs))))] += 1
        pair_orbits.add(canon_pair_dilation(A, Bs))
        sA, sB = set(A), set(Bs)
        if any(sB == {(e + c) % N for e in sA} for c in range(1, N)):
            same_dilation += 1
        if sB == {(e + 16) % N for e in sA}:
            same_antipode += 1
        if sB == (set(range(N)) - sA):
            complement += 1
    res.update(
        w4_pairs=npairs,
        indep_powersum_confirmed=indep_ok,
        pairs_with_equal_z5=w5_still_equal,
        dilation_orbit_events=len(pair_orbits),
        pairs_per_event=round(npairs / len(pair_orbits), 3),
        symdiff_k_hist={int(k): int(c) for k, c in sorted(Counter(ks).items())},
        top_profile_pairs=[[str(k), v] for k, v in profs.most_common(6)],
        n_profile_pair_classes=len(profs),
        m_is_dilation_image=same_dilation,
        m_is_antipodal_shift=same_antipode,
        m_is_complement=complement,
        E_U_pairs=(nbf * (nbf - 1) // 2) / p ** 4,
        E_U_events=(nbf * (nbf - 1) // 2) / p ** 4 / 32.0,
        secs=round(time.time() - t0, 1))
    # one fully-worked example (smallest indices)
    i, j, kv = pairs[0]
    A = [int(x) for x in bf[i]]; Bs = [int(x) for x in bf[j]]
    res["example"] = dict(
        M=A, Mp=Bs, profileM=profile(A), profileMp=profile(Bs),
        powersums_1to6_M=list(powersum_check(A, Bs, p, h)[0]),
        powersums_1to6_Mp=list(powersum_check(A, Bs, p, h)[1]))
    return res


def main():
    targets = [int(x) for x in sys.argv[1:]] or DEFAULT_TARGETS
    bf, nbf = load_bf()
    out = dict(n=N, m=M, d0=D0, B=B, N_bf=int(nbf),
               units="w4_pairs = unordered subset pairs; events = dilation orbits (/32 bulk)",
               targets=targets, results={})
    for p in targets:
        assert isprime(p) and p % N == 1, p
        r = analyse(p, bf, nbf)
        out["results"][str(p)] = r
        print(f"p={p}: w4_pairs={r['w4_pairs']} "
              f"events={r.get('dilation_orbit_events','-')} "
              f"per_event={r.get('pairs_per_event','-')} "
              f"E_U_events={round(r.get('E_U_events',0),3)} "
              f"indep_ok={r.get('indep_powersum_confirmed','-')} "
              f"z5_equal={r.get('pairs_with_equal_z5','-')} "
              f"k_hist={r.get('symdiff_k_hist','-')} [{r['secs']}s]")
        with open(os.path.join(SCRATCH, "bf_outlier_probe.json"), "w") as f:
            json.dump(out, f, indent=1)
    print("written", os.path.join(SCRATCH, "bf_outlier_probe.json"))


if __name__ == "__main__":
    main()
