#!/usr/bin/env python3
"""
bf_repulsion_null.py -- is block-free syndrome REPULSION real, or a null-model
artifact?  (exponent_race.md 4 caveat; orchestrator follow-up to
sieber_richter_measurements.md.)

THE TWO STRUCTURAL FACTS THE NAIVE HEURISTIC MISSES (both [DERIV], recorded):

  (F1)  Among iid-marginal nulls, the UNIFORM marginal MINIMISES
        E[pairs] = C(N,2) * sum_z q_z^2  (Cauchy-Schwarz).  So conditioning
        on ANY non-uniform syndrome marginal (the exponent_race caveat) can
        only RAISE the expected collision count.  Non-uniformity cannot
        explain a deficit; only symmetry quantisation and genuine negative
        dependence can.

  (F2)  Dilation quantisation.  Block-freeness and fibre-membership are
        mu_n-dilation-equivariant, so accidental collisions arrive in
        MULTIPLETS: one orbit-level event = ~n subset pairs (stabilisers
        <= d0 shrink a few).  The Poissonisable unit is the ORBIT EVENT:
             E_events ~ E_pairs / n ,
        and the z=0 cell (dilation fixed point) receives occupancy in quanta
        of ~n subsets (a whole orbit lands at z=0 or none of it).  Subset-
        level Poisson tails at z=0 are therefore wrong by the orbit factor
        -- this also corrects the z=0 tail bounds previously reported in
        sieber_richter_measurements.md 3 (same class of error as the
        corpus's 54x orbit-floor units conflation).

NULL CHOICE (recorded, with the reason the requested empirical-marginal null
cannot be used directly):  the unbiased content of the empirical marginal is
E[sum_z q_hat_z^2] = sum q^2 + (1 - sum q^2)/N  [DERIV] -- with N ~ 1e4
samples in p^3 ~ 1e6..1e8 cells the shot-noise term 1/N dominates the signal
sum q^2 ~ 1/p^3 by 1-4 orders of magnitude, so the empirical-marginal
"expected pairs" (computed and reported as E_F_shotnoise for documentation)
measures nothing but the sample's own coincidences, condensate pairs
included.  By (F1) this does not matter: uniform is the FLOOR over all iid
marginals, so
     E_pairs >= E_U = C(N_bf,2)/p^w    under every iid null,
and the verdict statistic is the ORBIT-EVENT count E_ev = E_U/mean_orbit_size
(F2), aggregated over the prime band.  At m = n/2 complement duality can pair
up to half the events (M -> M^c preserves collisions when both complements
are also block-free), so the m=8 aggregate is reported both raw and /2
(conservative).
Verdict logic: observed events = 0 with sum E_ev >> 1 => repulsion real at
that scale; observed 0 with sum E_ev = O(1) => no anomaly.

Usage: python3 experiments/bf_repulsion_null.py [n16|dense|zero|all]
"""
import sys, math, json
from collections import Counter

import numpy as np

sys.path.insert(0, "/home/marios/source/proxigap/experiments")
from sr_pair_search import (SCRATCH, d0_of, enum_combos, blockfree_flags,
                            keys_for_prime, mu_cached, is_bf,
                            z0_fibre_members_fast)
from poisson_gas_same_sector import m16_full_table, poisson_tail

OUT = f"{SCRATCH}/bf_repulsion_null.json"


def orbit_decompose(members, n):
    """Exact dilation-orbit decomposition of a list of exponent-tuples.
    Returns (n_orbits, orbit_size_histogram)."""
    seen = set()
    sizes = Counter()
    for M in members:
        S = frozenset(M)
        if S in seen:
            continue
        orb = {frozenset((e + t) % n for e in S) for t in range(n)}
        seen |= orb
        sizes[len(orb)] += 1
    return sum(sizes.values()), dict(sizes)


# ------------------------------------------------- A: n=16 sparse cells

def run_n16():
    n, w = 16, 3
    d0 = d0_of(w)
    nb = n // d0
    ps = [97, 113, 193, 241, 257]
    rows = []
    print(f"== A: n=16 w=3 sparse cells; primes {ps} ==")
    print(f"{'m':>2} {'p':>4} {'N_bf':>6} {'N_orb':>5} {'P_obs':>5} "
          f"{'E_U':>8} {'E_F_shot':>10} {'E_ev_flr':>9} {'P(0|ev)':>9}")
    tot_ev = {4: 0.0, 6: 0.0, 8: 0.0}
    for m in (6, 8):
        combos = enum_combos(n, m)
        bf = blockfree_flags(combos, nb, d0)
        N = len(combos)
        N_bf = int(bf.sum())
        # exact orbit count of the bf stratum
        n_orb, orb_hist = orbit_decompose(
            [tuple(c) for c in combos[bf].tolist()], n)
        for p in ps:
            key = keys_for_prime(combos, p, n, w)
            cells = p ** w
            uk, cnt = np.unique(key, return_counts=True)
            kb = key[bf]
            ukb, cntb = np.unique(kb, return_counts=True)
            P_obs = int((cntb.astype(np.int64) * (cntb - 1) // 2).sum())
            # marginals
            sum_q2_full = float((cnt.astype(float) ** 2).sum()) / N ** 2
            # bulk = cells with some odd-index coordinate nonzero:
            s3 = uk % p
            s1 = uk // (p * p)
            bulkmask = ~((s1 == 0) & (s3 == 0))
            Gb = cnt[bulkmask].astype(float)
            sum_q2_blk = float((Gb ** 2).sum()) / float(Gb.sum()) ** 2
            E_U = math.comb(N_bf, 2) / cells
            E_F_shotnoise = math.comb(N_bf, 2) * sum_q2_full
            # orbit events: one orbit-collision event = ~orbit-size subset
            # pairs (one per cell of the shared syndrome orbit), so
            # E_events = E_pairs / mean_orbit_size.  Floor null (F1): E_U.
            mean_os = N_bf / n_orb
            E_ev = E_U / mean_os
            P0 = math.exp(-E_ev)
            tot_ev[m] = tot_ev.get(m, 0.0) + E_ev
            rows.append({"n": n, "w": w, "m": m, "p": p, "N_bf": N_bf,
                         "N_orb": n_orb, "orb_hist": orb_hist,
                         "P_obs_bf_pairs": P_obs,
                         "E_U": E_U, "E_F_shotnoise": E_F_shotnoise,
                         "sum_q2_blk_shotnoise": sum_q2_blk,
                         "E_ev_floor": E_ev, "P0_event": P0})
            print(f"{m:>2} {p:>4} {N_bf:>6} {n_orb:>5} {P_obs:>5} "
                  f"{E_U:>8.2f} {E_F_shotnoise:>10.0f} {E_ev:>9.3f} "
                  f"{P0:>9.3f}")
        del combos, bf
    for m in (6, 8):
        if tot_ev.get(m):
            extra = ("  [/2 complement-conservative: "
                     f"{tot_ev[m]/2:.2f}, P(0)={math.exp(-tot_ev[m]/2):.4f}]"
                     if m == 8 else "")
            print(f"  m={m}: total FLOOR orbit-events across band = "
                  f"{tot_ev[m]:.2f}; P(0 everywhere) <= {math.exp(-tot_ev[m]):.2e}"
                  + extra)
    return rows


# ---------------------------------- B: n=32 m=16 dense cells (Fano trend)

def run_dense():
    n, w, m = 32, 3, 16
    rows = []
    print(f"\n== B: n=32 w=3 m=16 dense tables; Fano/pair-ratio trend ==")
    import os
    want = os.environ.get("BFN_PRIMES", "97,193,257,449")
    plist = [int(x) for x in want.split(",")]
    # int64 throughout: np.add.at into int32 proved pathologically slow
    # (per-element casting); p=449 int64 tables = 2 x 724 MB, acceptable.
    for p, dt in [(q, np.int64) for q in plist]:
        G, Gbf = m16_full_table(n, p, w, m, dtype=dt)
        N = int(G.sum())
        assert N == math.comb(n, m)
        N_bf = int(Gbf.sum())
        cells = p ** w
        # bulk mask (some odd coordinate nonzero)
        ar = np.arange(cells, dtype=np.int64)
        s3 = ar % p
        s1 = ar // (p * p)
        bulk = ~((s1 == 0) & (s3 == 0))
        del ar, s3, s1
        Bb = Gbf[bulk].astype(np.float64)
        mean = Bb.mean()
        fano = float(Bb.var() / mean)
        P_obs = float((Bb * (Bb - 1)).sum() / 2)
        Nb_bulk = float(Bb.sum())
        E_U = Nb_bulk * (Nb_bulk - 1) / 2 / bulk.sum()
        ratio = P_obs / E_U
        rows.append({"n": n, "w": w, "m": m, "p": p, "N_bf": N_bf,
                     "bulk_mean_bf": mean, "bulk_fano_bf": fano,
                     "obs_pairs_bulk": P_obs, "E_U_bulk": E_U,
                     "pair_ratio": ratio,
                     "repulsion_1_minus_fano": 1 - fano})
        print(f"  p={p:>4}: bulk mean_bf={mean:8.3f} Fano_bf={fano:.4f} "
              f"(1-F={1-fano:+.4f})  obs/E_U pairs={ratio:.5f}")
        del G, Gbf, Bb, bulk
    return rows


# ------------------- C: z=0 event-level re-analysis (units correction)

def run_zero():
    """Orbit-quantised re-analysis of the z=0 'outliers' previously reported
    at subset level.  A whole dilation orbit lands at z=0 or none of it, so
    the null there is Poisson in ORBIT EVENTS with mean N_orb_bf/p^w."""
    rows = []
    print(f"\n== C: z=0 orbit-event re-analysis (corrects subset-level tails) ==")
    cases = [
        (32, 3, 16, [97, 193, 257, 449]),
        (32, 2, 8, [97, 193, 929]),
    ]
    for (n, w, m, ps) in cases:
        d0 = d0_of(w)
        nb = n // d0
        combos = None
        if m <= 8:
            combos = enum_combos(n, m)
            bff = blockfree_flags(combos, nb, d0)
            N_bf = int(bff.sum())
            # exact orbit count via Burnside would be nicer; enumeration of
            # canonical forms at C(32,8) is affordable only approximately --
            # use N_bf/n with the stabiliser caveat (error < 1%).
            N_orb = N_bf / n
            del combos, bff
        else:
            N_bf = 378028288 if (n, w, m) == (32, 3, 16) else None
            N_orb = N_bf / n
        for p in ps:
            cells = p ** w
            mem = [M for M in z0_fibre_members_fast(n, p, w, m)
                   if is_bf(M, nb, d0)]
            n_orb0, hist0 = orbit_decompose(mem, n)
            E_ev = N_orb / cells
            pval = poisson_tail(E_ev, n_orb0) if n_orb0 > 0 else 1.0
            rows.append({"n": n, "w": w, "m": m, "p": p,
                         "G_bf0_subsets": len(mem),
                         "z0_orbit_events": n_orb0, "orbit_hist": hist0,
                         "E_events": E_ev, "P_tail": pval})
            print(f"  n={n} w={w} m={m} p={p:>4}: G_bf(0)={len(mem):>5} subsets "
                  f"= {n_orb0:>3} orbit-events (sizes {hist0})  "
                  f"E_ev={E_ev:7.3f}  P[Pois>=obs]={pval:.3g}")
    return rows


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    try:
        with open(OUT) as fh:
            out = json.load(fh)          # merge across subcommand runs
    except Exception:
        out = {}
    def merge(key, rows):
        old = {(r["n"], r["w"], r["m"], r["p"]): r for r in out.get(key, [])}
        for r in rows:
            old[(r["n"], r["w"], r["m"], r["p"])] = r
        out[key] = sorted(old.values(), key=lambda r: (r["n"], r["w"], r["m"], r["p"]))

    if which in ("n16", "all"):
        merge("n16", run_n16())
    if which in ("dense", "all"):
        merge("dense", run_dense())
    if which in ("zero", "all"):
        merge("zero", run_zero())
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    print(f"\nwritten {OUT}")
