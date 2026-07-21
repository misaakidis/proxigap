#!/usr/bin/env python3
"""
poisson_gas_same_sector.py -- EXPERIMENT 3: Poisson-vs-gas SAME-SECTOR
re-measurement (HANDOFF_2026-07-21.md 7.4, PHYSICS_REALITIES.md 3).

THE TENSION.  The corpus measured (i) Poisson level statistics -- Fano factor
~ 1 for the fibre-size histogram OFF the z=0 cell, at w=2
(fibre_distribution_exact.py) -- and (ii) a gas N_sp growing with m, measured
AT z=0 (Nsp_prime_dependence.py).  Poisson (integrable) predicts no gas; a
growing gas contradicts integrability.  Suspicion: sector mismatch -- the two
statements were never measured on the same sector.

THIS SCRIPT measures BOTH statistics on the SAME objects: for each (n, m, w, p)
it computes the full fibre-size table split into total G(z) and block-free
G_bf(z) (gas candidates), then reports, per mu_n-dilation sector
(zero / short / bulk, as in rem_correlation.py orbit classification):
  - Fano factor of G and of G_bf (off the z=0 cell and per sector);
  - the z=0 cell: G(0), G_bf(0), Lambda_0 = C(B, m/d0), N_sp = (G(0)-Lam0)/n;
  - Poisson tail test: P(Poisson(lambda_bf) >= G_bf(0)) -- is the z=0 gas an
    outlier of the SAME Poisson law that fits the bulk?
  - max of G_bf off z=0 vs the Poisson-EV prediction for p^w-1 cells.

w = 2 rows are CONTINUITY ROWS ONLY (degenerate corner, Lambda_0 exponential
at m ~ n/2 -- see THE_RESIDUE.md 7); challenge-regime conclusions are drawn
from w = 3 and w = 5.  Same d0 = 4 for w in {2,3}: identical blocks, so the
w=2 -> w=3 comparison isolates the effect of one extra constraint at fixed
sector geometry.

Conventions and helpers are shared with sr_pair_search.py (exponent
coordinates, cached generator, block = residue class mod B).

Usage: python3 experiments/poisson_gas_same_sector.py [small|n32|m16|all]
"""
import sys, math, json
from collections import Counter

import numpy as np

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from sr_pair_search import (SCRATCH, d0_of, prime_band, enum_combos,
                            blockfree_flags, keys_for_prime, key_to_z,
                            sector_of, power_table, mu_cached, is_bf)
import itertools


# ------------------------------------------------------- statistics helpers

def poisson_tail(lam, k):
    """P(Poisson(lam) >= k), stable enough for our ranges."""
    if k <= 0:
        return 1.0
    if lam <= 0:
        return 0.0
    # sum from k upward
    from math import lgamma, exp, log
    tot, j = 0.0, k
    while j < k + 10000:
        lt = -lam + j * log(lam) - lgamma(j + 1)
        t = exp(lt) if lt > -745 else 0.0
        tot += t
        if j > lam and t < 1e-18 * max(tot, 1e-300):
            break
        j += 1
    return min(1.0, tot)


def poisson_ev(lam, cells):
    """Smallest t with cells * P(Poisson(lam) >= t) < 1 (the EV level)."""
    t = 0
    while t < 100000:
        if cells * poisson_tail(lam, t) < 1:
            return t
        t += 1
    return t


def stats_from_counts(nonzero_counts, cells):
    """(mean, fano, max) of an occupancy table given its nonzero entries and
    the total number of cells (empties included)."""
    s1 = int(nonzero_counts.sum()) if len(nonzero_counts) else 0
    s2 = int((nonzero_counts.astype(np.int64) ** 2).sum()) if len(nonzero_counts) else 0
    mean = s1 / cells
    var = s2 / cells - mean * mean
    fano = var / mean if mean > 0 else float("nan")
    mx = int(nonzero_counts.max()) if len(nonzero_counts) else 0
    return mean, fano, mx


# ------------------------------------------------- full-table measurement

def measure(n, w, m, p, combos, bf):
    d0 = d0_of(w)
    nb = n // d0
    key = keys_for_prime(combos, p, n, w)
    cells = p ** w
    lam0 = math.comb(nb, m // d0) if m % d0 == 0 else 0

    out = {"n": n, "w": w, "m": m, "p": p, "d0": d0, "B": nb,
           "N": len(combos), "N_bf": int(bf.sum()), "cells": cells,
           "lambda0": lam0}

    res = {}
    for tag, kk in (("all", key), ("bf", key[bf])):
        uk, cnt = np.unique(kk, return_counts=True)
        # z=0 cell
        i0 = np.searchsorted(uk, 0)
        g0 = int(cnt[i0]) if i0 < len(uk) and uk[i0] == 0 else 0
        # vectorised sector split of the NONZERO cells: 'short' = all nonzero
        # coordinates sit at even indices j (=> stabiliser > 1 for n = 2^v)
        coords = []
        rem = uk.copy()
        for _ in range(w):
            coords.append(rem % p)
            rem //= p
        coords = coords[::-1]           # coords[j-1] = z_j
        odd_zero = np.ones(len(uk), dtype=bool)
        for j in range(1, w + 1):
            if j % 2 == 1:
                odd_zero &= coords[j - 1] == 0
        is_zero = uk == 0
        is_short = odd_zero & ~is_zero
        sec = {"zero": cnt[is_zero], "short": cnt[is_short],
               "bulk": cnt[~odd_zero]}
        res[tag] = {"g0": g0, "sec": sec}

    # cell counts per sector (exact, from the label structure):
    # 'short' = z != 0 whose nonzero coordinates all sit at even indices j
    # (then g = gcd of indices is even and gcd(n, g) > 1).  Count:
    n_short = 0
    even_idx = [j for j in range(1, w + 1) if j % 2 == 0]
    n_short = p ** len(even_idx) - 1          # all-even-support z, minus z=0
    n_bulk = cells - 1 - n_short
    sec_cells = {"zero": 1, "short": n_short, "bulk": n_bulk}

    for tag in ("all", "bf"):
        r = res[tag]
        lam_glob = (out["N"] if tag == "all" else out["N_bf"]) / cells
        row = {"lambda_global": lam_glob}
        for s in ("zero", "short", "bulk"):
            arr = np.asarray(r["sec"][s], dtype=np.int64)
            mean, fano, mx = stats_from_counts(arr, sec_cells[s])
            row[s] = {"cells": sec_cells[s], "mean": mean, "fano": fano,
                      "max": mx}
        # off-zero combined
        offarr = np.concatenate([np.asarray(r["sec"]["short"], dtype=np.int64),
                                 np.asarray(r["sec"]["bulk"], dtype=np.int64)])
        mean, fano, mx = stats_from_counts(offarr, cells - 1)
        row["off"] = {"mean": mean, "fano": fano, "max": mx,
                      "pois_ev": poisson_ev(mean, cells - 1)}
        row["g0"] = r["g0"]
        row["p_pois_g0"] = poisson_tail(row["bulk"]["mean"], r["g0"])
        out[tag] = row

    out["N_sp_orbits"] = (out["all"]["g0"] - lam0) / n
    out["gas_at_0_subsets"] = out["bf"]["g0"]
    return out


def print_row(r):
    a, b = r["all"], r["bf"]
    print(f"  p={r['p']:>6} w={r['w']}: G(0)={a['g0']:>6} Lam0={r['lambda0']:>4} "
          f"N_sp={r['N_sp_orbits']:>8.2f}or  G_bf(0)={b['g0']:>6} "
          f"| bulk: mean_bf={b['bulk']['mean']:>8.3f} fano_bf={b['bulk']['fano']:>7.3f} "
          f"max_bf={b['bulk']['max']:>5} EV={b['off']['pois_ev']:>4} "
          f"| short: fano_bf={b['short']['fano']:>7.3f} max={b['short']['max']:>5} "
          f"| P[Pois>=G_bf(0)]={b['p_pois_g0']:.2e}")


def run_small(out_json):
    all_res = []
    for (n, ws, ms, ps) in [
        (16, (2, 3), (4, 5, 6, 7, 8), prime_band(16, 12)),
    ]:
        for m in ms:
            combos = enum_combos(n, m)
            for w in ws:
                d0 = d0_of(w)
                bf = blockfree_flags(combos, n // d0, d0)
                print(f"\n== n={n} m={m} w={w} (d0={d0} B={n//d0}) "
                      f"C(n,m)={len(combos)} bf={int(bf.sum())} "
                      f"primes({len(ps)})={ps}"
                      + ("   [w=2 CONTINUITY ROW - degenerate corner]" if w == 2 else ""))
                for p in ps:
                    r = measure(n, w, m, p, combos, bf)
                    all_res.append({k: v for k, v in r.items()
                                    if k not in ()})
                    print_row(r)
    with open(out_json, "w") as fh:
        json.dump(all_res, fh, indent=1, default=float)
    print(f"\nwritten {out_json}")


def run_n32(out_json):
    all_res = []
    ps = prime_band(32, 10)
    for m in (4, 6, 8):
        combos = enum_combos(32, m)
        for w in (2, 3, 5):
            if w == 5 and m < 8:
                continue
            d0 = d0_of(w)
            bf = blockfree_flags(combos, 32 // d0, d0)
            ps_w = ps if w != 5 else ps[:8]
            print(f"\n== n=32 m={m} w={w} (d0={d0} B={32//d0}) "
                  f"C(n,m)={len(combos)} bf={int(bf.sum())} "
                  f"primes({len(ps_w)})={ps_w}"
                  + ("   [w=2 CONTINUITY ROW - degenerate corner]" if w == 2 else ""))
            for p in ps_w:
                r = measure(32, w, m, p, combos, bf)
                all_res.append(r)
                print_row(r)
        del combos
    with open(out_json, "w") as fh:
        json.dump(all_res, fh, indent=1, default=float)
    print(f"\nwritten {out_json}")


# ---------------------- m = n/2 full table via block-aligned MITM bincount

def half_key_arrays(n, p, w, half_exps, nb, d0):
    """For each size j: (K, bfflag) with K an (N_j, w) int64 array of power
    sums of j-subsets of the half, bfflag True iff the half-subset contains
    no full block (blocks lie inside one half by construction)."""
    pw = power_table(p, n, w)
    out = {}
    hn = len(half_exps)
    for j in range(hn + 1):
        combs = list(itertools.combinations(range(hn), j))
        N = len(combs)
        K = np.zeros((N, w), dtype=np.int64)
        bfl = np.zeros(N, dtype=bool)
        exp_arr = np.array(half_exps, dtype=np.int64)
        for i, c in enumerate(combs):
            ex = exp_arr[list(c)]
            for jj in range(w):
                K[i, jj] = int(pw[jj][ex].sum() % p)
            cnt = Counter((int(e) % nb) for e in ex)
            bfl[i] = all(v < d0 for v in cnt.values())
        out[j] = (K, bfl)
    return out


def m16_full_table(n, p, w, m, chunk_rows=256):
    """Dense G(z) and G_bf(z) tables (size p^w) for m = n/2 via block-aligned
    MITM + bincount.  Feasible for w=3, p <= ~193 (p^3 int64 array)."""
    d0 = d0_of(w)
    nb = n // d0
    half0 = [e for e in range(n) if (e % nb) < nb // 2]
    half1 = [e for e in range(n) if (e % nb) >= nb // 2]
    HA = half_key_arrays(n, p, w, half0, nb, d0)
    HB = half_key_arrays(n, p, w, half1, nb, d0)
    cells = p ** w
    G = np.zeros(cells, dtype=np.int64)
    Gbf = np.zeros(cells, dtype=np.int64)
    for j in range(0, m + 1):
        if j not in HA or (m - j) not in HB:
            continue
        KA, bfa = HA[j]
        KB, bfb = HB[m - j]
        if len(KA) == 0 or len(KB) == 0:
            continue
        for lo in range(0, len(KA), chunk_rows):
            hi = min(len(KA), lo + chunk_rows)
            idx = None
            for jj in range(w):
                s = (KA[lo:hi, jj][:, None] + KB[None, :, jj]) % p
                idx = s if idx is None else idx * p + s
            np.add.at(G, idx.ravel(), 1)
            # block-free rows x block-free cols
            rb = bfa[lo:hi]
            if rb.any() and bfb.any():
                sub = idx[rb][:, bfb]
                np.add.at(Gbf, sub.ravel(), 1)
    return G, Gbf


def run_m16(out_json, ps=(97, 193)):
    n, m, w = 32, 16, 3
    d0 = d0_of(w)
    nb = n // d0
    lam0 = math.comb(nb, m // d0)
    all_res = []
    print(f"== n=32 m=16 w=3 FULL fibre table via block-aligned MITM; "
          f"primes={list(ps)} (subset of band: p^3 table must fit RAM) ==")
    for p in ps:
        G, Gbf = m16_full_table(n, p, w, m)
        tot = int(G.sum())
        assert tot == math.comb(n, m), (tot, math.comb(n, m))
        cells = p ** w
        res = {"n": n, "w": w, "m": m, "p": p, "lambda0": lam0,
               "N": tot, "N_bf": int(Gbf.sum()), "cells": cells}
        # sector labels: z=0 index 0; short = (0, s2, 0) -> index s2*p
        short_idx = (np.arange(1, p) * p).astype(np.int64)
        for tag, T in (("all", G), ("bf", Gbf)):
            g0 = int(T[0])
            short = T[short_idx]
            mask = np.ones(cells, dtype=bool)
            mask[0] = False
            mask[short_idx] = False
            bulk = T[mask]
            row = {"g0": g0}
            for s, arr, nc in (("short", short, p - 1),
                               ("bulk", bulk, cells - p)):
                mean = arr.sum() / nc
                fano = float(arr.var() + (arr.mean() - mean) ** 0) / mean if mean > 0 else float("nan")
                # arr here is dense already (includes zeros) -> plain var/mean
                fano = float(arr.var() / mean) if mean > 0 else float("nan")
                row[s] = {"cells": int(nc), "mean": float(mean),
                          "fano": fano, "max": int(arr.max())}
            off = T[np.arange(cells) != 0]
            mean_off = off.sum() / (cells - 1)
            row["off"] = {"mean": float(mean_off),
                          "fano": float(off.var() / mean_off) if mean_off else float("nan"),
                          "max": int(off.max()),
                          "pois_ev": poisson_ev(mean_off, cells - 1)}
            row["p_pois_g0"] = poisson_tail(row["bulk"]["mean"], g0)
            res[tag] = row
        res["N_sp_orbits"] = (res["all"]["g0"] - lam0) / n
        all_res.append(res)
        print_row(res)
        del G, Gbf
    with open(out_json, "w") as fh:
        json.dump(all_res, fh, indent=1, default=float)
    print(f"\nwritten {out_json}")


# --------------------- z=0-only gas growth with m (full band, all feasible m)

def run_zerogrowth():
    """G(0), G_bf(0) vs m at n=32 for w=3 and w=5, full band -- the 'gas grows
    with m' claim re-measured on the challenge-adjacent w, z=0 sector, both
    all-strata and block-free units."""
    from sr_pair_search import z0_fibre_members
    ps = prime_band(32, 10)
    print("\n== z=0 gas growth with m (n=32; MITM; full band) ==")
    for w in (3, 5):
        d0 = d0_of(w)
        nb = 32 // d0
        for m in (8, 12, 16, 20, 24):
            lam0 = math.comb(nb, m // d0) if m % d0 == 0 else 0
            line = f"  w={w} m={m:>2} Lam0={lam0:>3}: "
            for p in ps:
                mem = z0_fibre_members(32, p, w, m)
                bf = sum(1 for M in mem if is_bf(M, nb, d0))
                line += f" {len(mem)}/{bf}"
            print(line + f"   (G(0)/G_bf(0) per p={ps})")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("small", "all"):
        run_small(f"{SCRATCH}/pg_small.json")
    if which in ("n32", "all"):
        run_n32(f"{SCRATCH}/pg_n32.json")
    if which in ("m16", "all"):
        run_m16(f"{SCRATCH}/pg_m16.json")
    if which in ("zero", "all"):
        run_zerogrowth()
