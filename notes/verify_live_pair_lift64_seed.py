"""n=64 N1 seed geometry: omit-mate + occupancy (s_census_pricing §33).

PREDICTIONS (before run, 2026-07-18):
  P1: Every hunted fiber-cdim-1 config has omit-mate exactly 1.
  P2: E always meets ≥1 cell in ≥2 points (no all-singleton E).
  P3: Conditioning on omit-mate=1 raises frac_cd1 vs raw ~5e-5.
  P4: N1 E_occ / Σ_occ histograms concentrate on a few types (cover seed).

Claim: [FACT-C] on hunted sample; cover Boolean OPEN.
"""
from __future__ import annotations

import sys
import time
from collections import Counter

import numpy as np

sys.path.insert(0, "notes")
from verify_live_pair_lift64 import (  # noqa: E402
    AGR2,
    N,
    NUNK,
    S0,
    cell_of,
    coeff_matrix,
    matrix_rank,
)
from verify_rung32 import build_domain  # noqa: E402


def fiber_cd(rows, E, Sigma, Dh, cells, p):
    idx = {y: i for i, y in enumerate(Dh)}
    basis = [[1 if cell_of(y, p) == c else 0 for y in Dh] for c in cells]
    pts = list(E) + list(Sigma)
    B = [[basis[j][idx[pt]] for j in range(len(cells))] for pt in pts]
    rA = matrix_rank(rows, p, ncols=NUNK)
    aug = [rows[r][:] + B[r][:] for r in range(len(rows))]
    return matrix_rank(aug, p, ncols=NUNK + len(cells)) - rA, rA


def mate_omits(E, Sigma, Dh, p):
    omitted = [y for y in Dh if y not in E and y not in Sigma]
    return [o for o in omitted if (p - o) % p in E]


def e_occ(E, p):
    return tuple(sorted(Counter(cell_of(y, p) for y in E).values(), reverse=True))


def s_occ_sig(Sigma, p):
    vals = sorted(Counter(cell_of(y, p) for y in Sigma).values(), reverse=True)
    return tuple(vals)


def hunt_n1(p, n_hunt=150000, seed=0):
    assert (p - 1) % N == 0, p
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    rng = np.random.default_rng(seed)
    hits = []
    omit_hist = Counter()
    t0 = time.time()
    for i in range(n_hunt):
        E = tuple(sorted(rng.choice(Dh, size=AGR2, replace=False).tolist()))
        rest = [y for y in Dh if y not in E]
        Sigma = tuple(sorted(rng.choice(rest, size=S0, replace=False).tolist()))
        signs = tuple(int(x) for x in rng.choice([-1, 1], size=S0))
        rows = coeff_matrix(E, Sigma, signs, p)
        if rows is None:
            continue
        cd, rA = fiber_cd(rows, E, Sigma, Dh, cells, p)
        if rA != NUNK or cd != 1:
            continue
        om = mate_omits(E, Sigma, Dh, p)
        omit_hist[len(om)] += 1
        hits.append(
            {
                "E": E,
                "Sigma": Sigma,
                "signs": signs,
                "n_omit": len(om),
                "e_occ": e_occ(E, p),
                "s_occ": s_occ_sig(Sigma, p),
                "n_dbl": sum(
                    1
                    for v in Counter(cell_of(y, p) for y in E).values()
                    if v == 2
                ),
            }
        )
        if (i + 1) % 25000 == 0:
            print(
                f"  hunt {i+1}/{n_hunt} hits={len(hits)} [{time.time()-t0:.0f}s]",
                flush=True,
            )
    print(
        f"RESULT hunt64 p={p}: n_hunt={n_hunt} n1={len(hits)} "
        f"omit_hist={dict(omit_hist)} [{time.time()-t0:.0f}s]",
        flush=True,
    )
    return hits


def sample_omit1(p, n_sample=20000, seed=1):
    """Random configs conditioned on omit-mate==1; measure cd1 fraction."""
    D = build_domain(p, N)
    Dh = sorted({x * x % p for x in D})
    cells = sorted({cell_of(y, p) for y in Dh})
    rng = np.random.default_rng(seed)
    tried = 0
    kept = 0
    n1 = 0
    e_hist = Counter()
    s_hist = Counter()
    t0 = time.time()
    # Rejection sample until n_sample omit-mate=1 configs evaluated.
    while kept < n_sample:
        tried += 1
        E = tuple(sorted(rng.choice(Dh, size=AGR2, replace=False).tolist()))
        rest = [y for y in Dh if y not in E]
        Sigma = tuple(sorted(rng.choice(rest, size=S0, replace=False).tolist()))
        if len(mate_omits(E, Sigma, Dh, p)) != 1:
            continue
        signs = tuple(int(x) for x in rng.choice([-1, 1], size=S0))
        rows = coeff_matrix(E, Sigma, signs, p)
        if rows is None:
            continue
        cd, rA = fiber_cd(rows, E, Sigma, Dh, cells, p)
        kept += 1
        if rA == NUNK and cd == 1:
            n1 += 1
            e_hist[e_occ(E, p)] += 1
            s_hist[s_occ_sig(Sigma, p)] += 1
        if kept % 5000 == 0:
            print(
                f"  omit1 {kept}/{n_sample} (tried={tried}) cd1={n1} "
                f"[{time.time()-t0:.0f}s]",
                flush=True,
            )
    frac = n1 / kept if kept else 0
    # Raw N_cfg scale: estimate |omit1| ≈ (kept/tried)*N_cfg, N1 ≈ frac*|omit1|*…
    # Here report precision only.
    print(
        f"RESULT omit1-64 p={p}: kept={kept} tried={tried} "
        f"omit1_rate={kept/tried:.4g} frac_cd1={frac:.4g} n1={n1} "
        f"e_occ_n1={dict(e_hist.most_common(8))} "
        f"s_occ_n1={dict(s_hist.most_common(8))} [{time.time()-t0:.0f}s]",
        flush=True,
    )
    return kept, tried, n1, e_hist, s_hist


def summarize_hits(hits):
    e_hist = Counter(h["e_occ"] for h in hits)
    s_hist = Counter(h["s_occ"] for h in hits)
    dbl = Counter(h["n_dbl"] for h in hits)
    omit = Counter(h["n_omit"] for h in hits)
    print(
        f"  hit summary: omit={dict(omit)} n_dbl={dict(dbl)} "
        f"e_occ={dict(e_hist.most_common(10))} s_occ={dict(s_hist.most_common(10))}",
        flush=True,
    )
    bad_omit = sum(1 for h in hits if h["n_omit"] != 1)
    bad_sing = sum(1 for h in hits if h["n_dbl"] == 0)
    return bad_omit, bad_sing


if __name__ == "__main__":
    # usage: python verify_live_pair_lift64_seed.py [p ...] [hunt=N] [omit1=N]
    primes = []
    n_hunt = 150000
    n_omit1 = 20000
    for a in sys.argv[1:]:
        if a.startswith("hunt="):
            n_hunt = int(a[5:])
        elif a.startswith("omit1="):
            n_omit1 = int(a[6:])
        else:
            primes.append(int(a))
    if not primes:
        primes = [193, 769]
    for p in primes:
        hits = hunt_n1(p, n_hunt=n_hunt, seed=p % 10007)
        bad_o, bad_s = summarize_hits(hits)
        print(f"  P1 omit!=1 failures: {bad_o}/{len(hits)}", flush=True)
        print(f"  P2 all-singleton-E failures: {bad_s}/{len(hits)}", flush=True)
        sample_omit1(p, n_sample=n_omit1, seed=p % 10007 + 1)
    print("DONE")
