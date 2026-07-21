#!/usr/bin/env python3
"""
defected_condensate.py -- EXPERIMENT 2: the defected-condensate ansatz.

Question: are the LARGE block-free fibres fed by configurations that are
full-block unions with O(1) defects (block-free by construction once every
used block is defected), or is the measured gas unrelated to near-block
structure?

Construction (exponent coordinates, blocks = residue classes mod B):
  pattern "swap1"   : each used block loses 1 element, replaced by an element
                      of an unused block (t defects for t = m/d0 used blocks);
  pattern "swap2"   : first used block loses 2, others lose 1;
  pattern "antipode": each used block loses an antipodal pair {e, e+n/2}
                      (which sits inside one block since B | n/2), replaced by
                      an antipodal pair in an unused block.
All constructions are checked block-free before use.

Measurement: z = E_w(M_def); fibre sizes G(z) and G_bf(z) from the full
enumeration (n<=32, m<=8) or block-aligned MITM (m=16); baseline = fibre sizes
G_bf(z) through RANDOM block-free M (size-biased in the same way as the
construction probes, so directly comparable), plus the global max G_bf.

Cross-check with Experiment 1: defect score (sum over blocks of
min(fill, missing)) of members of the LARGEST block-free fibres, vs the same
score for random block-free subsets -- if large fibres were defected
condensates, their members' scores would sit near the minimum.

Usage: python3 experiments/defected_condensate.py
"""
import sys, math, json, itertools
from collections import Counter

import numpy as np

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from sr_pair_search import (SCRATCH, RNG, d0_of, prime_band, enum_combos,
                            blockfree_flags, keys_for_prime, power_table,
                            mu_cached, is_bf, defect_score, z0_fibre_members,
                            half_tables)


def make_defected(n, nb, d0, m, pattern, rng, tries=200):
    """One random defected-condensate configuration, or None."""
    t = m // d0
    blocks = [list(range(j, n, nb)) for j in range(nb)]
    used = rng.choice(nb, size=t, replace=False)
    unused = [j for j in range(nb) if j not in set(used.tolist())]
    M = set()
    for j in used.tolist():
        M |= set(blocks[j])
    if pattern == "swap1":
        for j in used.tolist():
            out_e = int(rng.choice(blocks[j]))
            ju = int(rng.choice(unused))
            cand = [e for e in blocks[ju] if e not in M]
            if not cand:
                return None
            in_e = int(rng.choice(cand))
            M.discard(out_e)
            M.add(in_e)
    elif pattern == "swap2":
        for i, j in enumerate(used.tolist()):
            k = 2 if i == 0 else 1
            outs = rng.choice(blocks[j], size=k, replace=False)
            for out_e in outs.tolist():
                M.discard(int(out_e))
            for _ in range(k):
                ju = int(rng.choice(unused))
                cand = [e for e in blocks[ju] if e not in M]
                if not cand:
                    return None
                M.add(int(rng.choice(cand)))
    elif pattern == "antipode":
        half = n // 2
        for j in used.tolist():
            # an antipodal pair inside block j
            e = int(rng.choice([e for e in blocks[j] if e < half]))
            M.discard(e)
            M.discard(e + half)
            ju = int(rng.choice(unused))
            cand = [e2 for e2 in blocks[ju] if e2 < half and e2 not in M
                    and (e2 + half) not in M]
            if not cand:
                return None
            e2 = int(rng.choice(cand))
            M.add(e2)
            M.add(e2 + half)
    if len(M) != m or not is_bf(M, nb, d0):
        return None
    return sorted(M)


def z_of(Mexp, p, n, w, pw):
    return tuple(int(pw[j][list(Mexp)].sum() % p) for j in range(w))


# ------------------------- fibre-size lookup via full enumeration (m <= 8)

def run_enumerated():
    results = []
    for (n, w, m) in [(16, 3, 4), (16, 3, 8), (32, 3, 8), (32, 5, 8)]:
        d0 = d0_of(w)
        nb = n // d0
        if m % d0:
            continue
        ps = prime_band(n, 10 if n == 32 else 12,
                        extra_above=(3000,) if n == 32 else (3000, 12000))
        combos = enum_combos(n, m)
        bf = blockfree_flags(combos, nb, d0)
        print(f"\n== n={n} w={w} m={m} (d0={d0} B={nb}) t={m//d0} used blocks; "
              f"primes({len(ps)})={ps}")
        for p in ps:
            pw = power_table(p, n, w)
            key = keys_for_prime(combos, p, n, w)
            kb = np.sort(key[bf])
            key_s = np.sort(key)

            def gcount(zt, arr):
                kk = 0
                for c in zt:
                    kk = kk * p + c
                lo = np.searchsorted(arr, kk, "left")
                hi = np.searchsorted(arr, kk, "right")
                return int(hi - lo)

            row = {"n": n, "w": w, "m": m, "p": p}
            for pattern in ("swap1", "swap2", "antipode"):
                zs, gs, gbs = set(), [], []
                for _ in range(400):
                    M = make_defected(n, nb, d0, m, pattern, RNG)
                    if M is None:
                        continue
                    zt = z_of(M, p, n, w, pw)
                    if zt in zs:
                        continue
                    zs.add(zt)
                    gs.append(gcount(zt, key_s))
                    gbs.append(gcount(zt, kb))
                if gbs:
                    row[pattern] = {"n_distinct_z": len(gbs),
                                    "G_mean": float(np.mean(gs)),
                                    "Gbf_mean": float(np.mean(gbs)),
                                    "Gbf_max": int(np.max(gbs)),
                                    "Gbf_frac_ge2": float(np.mean(np.array(gbs) >= 2))}
            # baseline: fibres through random block-free M
            bidx = np.flatnonzero(bf)
            samp = RNG.choice(bidx, size=min(400, len(bidx)), replace=False)
            gbs0 = []
            for i in samp.tolist():
                zt = z_of(combos[i].tolist(), p, n, w, pw)
                gbs0.append(gcount(zt, kb))
            gbs0 = np.array(gbs0)
            # global max of G_bf over all z, and defect scores of its members
            ukb, cntb = np.unique(kb, return_counts=True)
            imax = int(np.argmax(cntb))
            zmax_members = []
            kk = int(ukb[imax])
            sel = np.flatnonzero(key == kk)
            for i in sel.tolist():
                if bf[i]:
                    zmax_members.append(combos[i].tolist())
            ds_max = [defect_score(M, nb, d0) for M in zmax_members]
            ds_rand = [defect_score(combos[i].tolist(), nb, d0)
                       for i in samp[:200].tolist()]
            row["baseline"] = {"Gbf_mean_random_bf": float(gbs0.mean()),
                               "Gbf_max_global": int(cntb.max()),
                               "defect_min_possible": m // d0 if m // d0 else 0,
                               "defect_scores_maxfibre": dict(Counter(ds_max)),
                               "defect_scores_random": dict(Counter(ds_rand))}
            results.append(row)
            pat = "  ".join(
                f"{q}: Gbf~{row[q]['Gbf_mean']:.2f} max={row[q]['Gbf_max']}"
                for q in ("swap1", "swap2", "antipode") if q in row)
            print(f"  p={p:>6}: {pat} | random-bf Gbf~{gbs0.mean():.2f} "
                  f"globalmax={int(cntb.max())} "
                  f"maxfibre-defects={dict(Counter(ds_max))}")
        del combos, bf
    return results


# ------------------------------------------- m = 16 via MITM count per z

def mitm_counts(n, p, w, m, zt, TA, TB):
    """(G(z), G_bf(z)) for one z via precomputed half tables with bf flags."""
    tot = bft = 0
    nb, d0 = n // d0_of(w), d0_of(w)
    for j in TA:
        if m - j not in TB:
            continue
        for k, la in TA[j].items():
            want = tuple((zt[i] - k[i]) % p for i in range(w))
            lb = TB[m - j].get(want)
            if lb:
                tot += len(la) * len(lb)
                nbfa = sum(1 for c in la if is_bf(c, nb, d0))
                nbfb = sum(1 for c in lb if is_bf(c, nb, d0))
                bft += nbfa * nbfb
    return tot, bft


def run_m16():
    results = []
    for (n, w, m, npr) in [(32, 3, 16, 6), (32, 5, 16, 6)]:
        d0 = d0_of(w)
        nb = n // d0
        ps = prime_band(n, npr, extra_above=())
        print(f"\n== n={n} w={w} m={m} (d0={d0} B={nb}) t={m//d0}; MITM; "
              f"primes({len(ps)})={ps}")
        half0 = [e for e in range(n) if (e % nb) < nb // 2]
        half1 = [e for e in range(n) if (e % nb) >= nb // 2]
        for p in ps:
            pw = power_table(p, n, w)
            TA = half_tables(n, p, w, half0, range(0, 17))
            TB = half_tables(n, p, w, half1, range(0, 17))
            row = {"n": n, "w": w, "m": m, "p": p}
            for pattern in ("swap1", "swap2", "antipode"):
                zs, gs, gbs = set(), [], []
                for _ in range(60):
                    M = make_defected(n, nb, d0, m, pattern, RNG)
                    if M is None:
                        continue
                    zt = z_of(M, p, n, w, pw)
                    if zt in zs:
                        continue
                    zs.add(zt)
                    g, gb = mitm_counts(n, p, w, m, zt, TA, TB)
                    gs.append(g)
                    gbs.append(gb)
                if gbs:
                    row[pattern] = {"n_distinct_z": len(gbs),
                                    "G_mean": float(np.mean(gs)),
                                    "Gbf_mean": float(np.mean(gbs)),
                                    "Gbf_max": int(np.max(gbs))}
            # baseline: random block-free M of size 16
            gbs0 = []
            for _ in range(60):
                while True:
                    M = sorted(RNG.choice(n, size=m, replace=False).tolist())
                    if is_bf(M, nb, d0):
                        break
                zt = z_of(M, p, n, w, pw)
                g, gb = mitm_counts(n, p, w, m, zt, TA, TB)
                gbs0.append(gb)
            row["baseline_random_bf_Gbf_mean"] = float(np.mean(gbs0))
            row["baseline_random_bf_Gbf_max"] = int(np.max(gbs0))
            results.append(row)
            pat = "  ".join(
                f"{q}: Gbf~{row[q]['Gbf_mean']:.2f} max={row[q]['Gbf_max']}"
                for q in ("swap1", "swap2", "antipode") if q in row)
            print(f"  p={p:>6}: {pat} | random-bf Gbf~{np.mean(gbs0):.2f} "
                  f"max={np.max(gbs0)}")
    return results


if __name__ == "__main__":
    res = run_enumerated()
    res += run_m16()
    out = f"{SCRATCH}/defected_condensate.json"
    with open(out, "w") as fh:
        json.dump(res, fh, indent=1, default=float)
    print(f"\nwritten {out}")
