"""N1 second-moment structure: T ∈ {0,4} via antipodal blocks (s_census §20).

PREDICTIONS (before run, 2026-07-18):
  P1: T = # live N1 atom-hits is always in {0,4} under sample_fiber.
  P2: Hits come as antipodal geometry pairs {E,−E}, each contributing a
      complementary sign pair {σ,−σ} (2+2=4).
  P3: Hence E[T^2] = 4 E[T] = 384(p−1)/p² (using §19 for E[T]).
  P4: #antipodal cofire orbits = 12 (=96/8).

Claim: [FACT-C] at p=97 (and smoke-check 193/641).
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict

import numpy as np

sys.path.insert(0, "notes")
from verify_almost_all_f import sample_fiber  # noqa: E402
from verify_live_pair import re_from_r, solve_atom_config  # noqa: E402
from verify_live_pair_delta import all_configs, N  # noqa: E402
from verify_live_pair_N1 import cell_of, e_type  # noqa: E402
from verify_live_pair_signs import cd_of, setup  # noqa: E402
from verify_rung32 import build_domain  # noqa: E402


def run(p, n_f=200, seed=11):
    Dh, cells, idx, basis, dlog, logpt = setup(p)
    D = build_domain(p, N)
    rng = np.random.default_rng(seed)
    by_E = defaultdict(list)
    for E, Sigma, signs, rows in all_configs(Dh, p):
        if cd_of(E, Sigma, signs, rows, basis, idx, p) == 1:
            by_E[tuple(sorted(E))].append((tuple(Sigma), signs))

    Ts = []
    geo_hit_sizes = Counter()
    n_active = Counter()
    antipodal = 0
    cofire_orbits = set()
    for _ in range(n_f):
        re = re_from_r(sample_fiber(D, p, rng)[0], D, p)
        active = []
        for E, cfgs in by_E.items():
            hits = []
            for Sigma, signs in cfgs:
                out = solve_atom_config(list(E), list(Sigma), signs, re, p)
                if out is not None and not out[2]:
                    hits.append(signs)
            if hits:
                active.append((E, hits))
                geo_hit_sizes[len(hits)] += 1
        T = sum(len(h) for _, h in active)
        Ts.append(T)
        n_active[len(active)] += 1
        if len(active) == 2:
            E1, E2 = active[0][0], active[1][0]
            if sorted(E1) == sorted(tuple((-y) % p for y in E2)):
                antipodal += 1
                cofire_orbits.add(frozenset((E1, E2)))
        elif len(active) not in (0,):
            pass  # recorded in n_active

    Ts = np.array(Ts, float)
    mu = float(Ts.mean())
    et2 = float((Ts ** 2).mean())
    theory_mu = 96 * (p - 1) / (p * p)
    only_04 = set(Ts.astype(int)).issubset({0, 4})
    print(
        f"RESULT T2-struct p={p} n_f={n_f}: E[T]={mu:.4f} E[T^2]={et2:.4f} "
        f"4*E[T]={4*mu:.4f} theory_mu={theory_mu:.4f} "
        f"T_only_{{0,4}}={only_04} n_active={dict(n_active)} "
        f"geo_hits={dict(geo_hit_sizes)} antipodal_frac="
        f"{antipodal/max(n_active.get(2,1),1):.3f} "
        f"orbits_seen={len(cofire_orbits)}"
    )
    ok = only_04 and abs(et2 - 4 * mu) < 1e-9 and n_active.get(2, 0) + n_active.get(
        0, 0
    ) == n_f
    return ok


if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [97, 193, 641]
    all_ok = True
    for p in primes:
        nf = 200 if p < 200 else 120
        all_ok &= run(p, n_f=nf)
    print(f"ALL_OK={all_ok}")
