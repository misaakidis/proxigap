#!/usr/bin/env python3
"""
rigidity_killtests.py -- kill-tests for the large-p rigidity theorem candidate
(heights_and_the_window.md 8.4; corrected thresholds 7(c1), forced SYMMETRY
7(c2): f_D(e + n/2) = +f_D(e)).

TEST 1 (flat threshold): n=16, w=4 (gamma=1/4), m=4 (+ m=6,8 for power),
primes p = 1 mod 16 spanning 2^16..2^26.  Flat threshold (bits):
    log2 p > 2n(1 + 0.5*log2 k)/w,   k = |M delta M'| <= 2m
(= 20 / 22.3 / 24 bits at m = 4/6/8).  Above it every same-fibre difference
must be antipodally SYMMETRIC; one asymmetric pair above threshold REFUTES
1-2 of the note.  Below it violations are permitted -- their rate is the
continuity table (8.4 test 3), measured on the small-p band where collisions
actually exist.

TEST 2 (recursive threshold): same cell, primes ~2^41, 2^45, 2^50.  Uniform
recursive threshold (4/gamma)(1 + 0.5*log2 k) = 40 / 44.7 / 48 bits at
m = 4/6/8.  Above it every fibre must be a single coset-exchange class
(f_D constant on mu_{d0}-cosets, d0 = 8, B = 2 blocks = parity classes of the
exponent).  At m = 4, 6 (< d0) coset-constant nonzero f_D is impossible, so
ALL fibres must be singletons; at m = 8 exactly the one block-exchange pair
(coset0, coset1) at z = 0 is allowed.  One other collision REFUTES 8.

TEST 3 (larger n): n=32, w=8 (gamma=1/4), m=6, one prime below 2^18 and one
just above 2^24 (flat threshold 22.3 bits).  Exhaustive bucketing of all
C(32,6) = 906192 syndromes (8-tuples mod p), symmetry check on all pairs.

POWER ANALYSIS (reported with every row).  In the flat phase,
w*log2(p) > 2n + n*log2(k) >= log2 C(n,m)^2 >= log2(#pairs), so the annealed
expected collision count is < 1 for the whole ensemble: above threshold the
test can only be failed by an arithmetic conspiracy, and "0 collisions seen"
is exactly what the annealed model predicts too.  The refutation power is
real but one-sided; the two-sided (continuity) content comes from the
small-p rows, where E[collisions] >> 1.

Usage: python3 experiments/rigidity_killtests.py
"""
import sys, math, json, itertools
from collections import defaultdict

import numpy as np
from sympy import isprime

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from sr_pair_search import SCRATCH, mu_cached, d0_of

OUT = f"{SCRATCH}/rigidity_killtests.json"


def first_prime_1modn_above(n, lo):
    k = max(1, (lo - 1) // n + 1)
    while True:
        p = k * n + 1
        if p >= lo and isprime(p):
            return p
        k += 1


def flat_threshold_bits(n, w, k):
    return 2 * n * (1 + 0.5 * math.log2(k)) / w


def recursive_threshold_bits(gamma, k):
    return (4 / gamma) * (1 + 0.5 * math.log2(k))


# ------------------------------------------------------------ core checker

def check_cell(n, w, m, p, save_violations):
    """Exhaustive syndrome bucketing of all C(n,m) subsets of mu_n; for every
    same-fibre pair check antipodal symmetry of f_D and coset-constancy.
    Returns exact counts.  Exponent coordinates; blocks = classes mod B."""
    d0 = d0_of(w)
    nb = n // d0                      # B blocks; coset of e = e mod nb
    half = n // 2
    els = mu_cached(p, n)
    pw = [[pow(els[e], j, p) for e in range(n)] for j in range(1, w + 1)]

    buckets = defaultdict(list)
    for M in itertools.combinations(range(n), m):
        z = tuple(sum(pw[j][e] for e in M) % p for j in range(w))
        buckets[z].append(M)

    tot = math.comb(n, m)
    assert sum(len(v) for v in buckets.values()) == tot

    npairs = nsym = ncoset = 0
    violations = []
    for z, Ms in buckets.items():
        if len(Ms) < 2:
            continue
        for M1, M2 in itertools.combinations(Ms, 2):
            S1, S2 = set(M1), set(M2)
            A, Bx = S1 - S2, S2 - S1
            npairs += 1
            sym = (all(((e + half) % n) in A for e in A)
                   and all(((e + half) % n) in Bx for e in Bx))
            # coset-constant f_D: each residue class mod nb is entirely in A,
            # entirely in Bx, or disjoint from both
            coset = True
            for c in range(nb):
                cls = set(range(c, n, nb))
                inA, inB = len(cls & A), len(cls & Bx)
                if not ((inA == d0 and inB == 0) or (inB == d0 and inA == 0)
                        or (inA == 0 and inB == 0)):
                    coset = False
                    break
            nsym += sym
            ncoset += coset
            if not sym:
                violations.append({"p": p, "n": n, "w": w, "m": m,
                                   "z": [int(x) for x in z],
                                   "M": sorted(S1), "Mp": sorted(S2),
                                   "A": sorted(A), "B": sorted(Bx)})
    if save_violations is not None:
        save_violations.extend(violations)
    return {"n": n, "w": w, "m": m, "p": p, "bits": math.log2(p),
            "subsets": tot, "pairs": npairs, "symmetric": nsym,
            "violations": npairs - nsym, "coset_structured": ncoset,
            "E_ann": math.comb(tot, 2) / p ** w}


def check_cell_numpy(n, w, m, p):
    """Test-3 variant: vectorised syndrome computation for C(32,6) = 906192.
    p up to ~2^25 fits int64 comfortably (sums < m * p < 2^28)."""
    from sr_pair_search import enum_combos
    d0 = d0_of(w)
    nb = n // d0
    half = n // 2
    els = np.array(mu_cached(p, n), dtype=np.int64)
    pw = np.array([[pow(int(x), j, p) for x in els] for j in range(1, w + 1)],
                  dtype=np.int64)
    combos = enum_combos(n, m)
    N = len(combos)
    S = np.zeros((N, w), dtype=np.int64)
    for j in range(w):
        S[:, j] = pw[j][combos].sum(axis=1) % p
    # find duplicate syndrome rows
    order = np.lexsort(S.T[::-1])
    Ss = S[order]
    eq = np.all(Ss[1:] == Ss[:-1], axis=1)
    npairs = nsym = ncoset = 0
    violations = []
    i = 0
    while i < N:
        j = i
        while j < N - 1 and eq[j]:
            j += 1
        if j > i:
            group = order[i:j + 1]
            for a, b in itertools.combinations(group.tolist(), 2):
                S1 = set(combos[a].tolist())
                S2 = set(combos[b].tolist())
                A, Bx = S1 - S2, S2 - S1
                if not A:
                    continue
                npairs += 1
                sym = (all(((e + half) % n) in A for e in A)
                       and all(((e + half) % n) in Bx for e in Bx))
                nsym += sym
                if not sym:
                    violations.append({"p": p, "n": n, "w": w, "m": m,
                                       "M": sorted(S1), "Mp": sorted(S2)})
        i = j + 1
    return {"n": n, "w": w, "m": m, "p": p, "bits": math.log2(p),
            "subsets": N, "pairs": npairs, "symmetric": nsym,
            "violations": npairs - nsym,
            "E_ann": math.comb(N, 2) / p ** w}, violations


# ------------------------------------------------------------------ driver

def main():
    results = {"test1": [], "test2": [], "test3": [], "counterexamples": []}
    ce = results["counterexamples"]

    # -------- TEST 1 + continuity band: n=16, w=4, m in {4,6,8}
    n, w, gamma = 16, 4, 0.25
    band_cont = [17, 97, 113, 193, 241, 257, 337, 353]      # far below threshold
    band_flat = [first_prime_1modn_above(16, 1 << b)
                 for b in (16, 17, 18, 21, 22, 24, 26)]
    print(f"== TEST 1 (flat) n=16 w=4; continuity band {band_cont}; "
          f"flat band {band_flat}")
    print(f"   flat thresholds (bits): m=4: {flat_threshold_bits(n,w,8):.1f}  "
          f"m=6: {flat_threshold_bits(n,w,12):.1f}  m=8: {flat_threshold_bits(n,w,16):.1f}")
    for m in (4, 6, 8):
        thr = flat_threshold_bits(n, w, 2 * m)
        for p in band_cont + band_flat:
            r = check_cell(n, w, m, p, ce)
            r["threshold_bits"] = thr
            r["above"] = r["bits"] > thr
            results["test1"].append(r)
            tag = "ABOVE" if r["above"] else "below"
            print(f"  m={m} p={p:>10} ({r['bits']:5.1f}b {tag} thr {thr:4.1f}b): "
                  f"pairs={r['pairs']:>5} sym={r['symmetric']:>5} "
                  f"VIOL={r['violations']:>5} coset={r['coset_structured']:>4} "
                  f"E_ann={r['E_ann']:.2e}")

    # -------- TEST 2 (recursive): primes ~2^41, 2^45, 2^50
    band_rec = [first_prime_1modn_above(16, 1 << b) for b in (41, 45, 50)]
    print(f"\n== TEST 2 (recursive) n=16 w=4; primes {band_rec}")
    print(f"   recursive thresholds (bits): m=4: {recursive_threshold_bits(gamma,8):.1f}  "
          f"m=6: {recursive_threshold_bits(gamma,12):.1f}  "
          f"m=8: {recursive_threshold_bits(gamma,16):.1f}")
    for m in (4, 6, 8):
        thr = recursive_threshold_bits(gamma, 2 * m)
        for p in band_rec:
            r = check_cell(n, w, m, p, ce)
            r["threshold_bits"] = thr
            r["above"] = r["bits"] > thr
            results["test2"].append(r)
            tag = "ABOVE" if r["above"] else "below"
            # prediction: m<8 -> 0 pairs; m=8 -> exactly the block exchange
            print(f"  m={m} p={p} ({r['bits']:5.1f}b {tag} thr {thr:4.1f}b): "
                  f"pairs={r['pairs']} sym={r['symmetric']} "
                  f"coset={r['coset_structured']} VIOL={r['violations']} "
                  f"E_ann={r['E_ann']:.2e}")

    # -------- TEST 3: n=32, w=8, m=6
    p_lo = first_prime_1modn_above(32, 1 << 17)
    p_hi = first_prime_1modn_above(32, 1 << 24)
    thr = flat_threshold_bits(32, 8, 12)
    print(f"\n== TEST 3 n=32 w=8 m=6; primes [{p_lo}, {p_hi}]; "
          f"flat threshold {thr:.1f} bits")
    for p in (p_lo, p_hi):
        r, viol = check_cell_numpy(32, 8, 6, p)
        r["threshold_bits"] = thr
        r["above"] = r["bits"] > thr
        results["test3"].append(r)
        ce.extend(viol)
        tag = "ABOVE" if r["above"] else "below"
        print(f"  p={p} ({r['bits']:5.1f}b {tag} thr {thr:4.1f}b): "
              f"pairs={r['pairs']} sym={r['symmetric']} VIOL={r['violations']} "
              f"E_ann={r['E_ann']:.2e}")

    # -------- verdicts
    def verdict(rows, label):
        above = [r for r in rows if r["above"]]
        viol_above = sum(r["violations"] for r in above)
        pairs_above = sum(r["pairs"] for r in above)
        v = "REFUTED" if viol_above else "SURVIVES"
        print(f"\n{label}: {v}  (above-threshold rows: {len(above)}, "
              f"pairs={pairs_above}, violations={viol_above})")
        return v

    results["verdict_test1"] = verdict(results["test1"], "TEST 1 (flat, symmetry)")
    # test 2: any pair that is not coset_structured above threshold refutes
    t2above = [r for r in results["test2"] if r["above"]]
    t2bad = sum(r["pairs"] - r["coset_structured"] for r in t2above)
    results["verdict_test2"] = "REFUTED" if t2bad else "SURVIVES"
    print(f"TEST 2 (recursive, coset rigidity): {results['verdict_test2']}  "
          f"(above rows: {len(t2above)}, non-coset pairs above: {t2bad})")
    results["verdict_test3"] = verdict(results["test3"], "TEST 3 (n=32 flat)")

    with open(OUT, "w") as fh:
        json.dump(results, fh, indent=1, default=int)
    print(f"\nwritten {OUT}")


if __name__ == "__main__":
    main()
