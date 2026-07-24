#!/usr/bin/env python3
r"""Chebotarev §1b: char-0 Norm types of carrying collisions + hot packages.

Start from real F_p carrying collisions (not a blind Aut-rep sweep): build f_D,
compute N(α)=Norm_{ℚ(ζ_n)/ℚ}(f_D(ζ)), classify the doubled form (auto / Nb=0 /
both), factor |N|.

Finding to verify: hot-prime packages are Aut-orbits of one (or few) monoprime
Norm types N = 2^a · p, not independent joint Frobenius of many α.

See notes/c1_chebotarev_exc.md §6.
"""
from __future__ import annotations

import itertools
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from audit_norm_rung_independent import norm_via_resultant  # noqa: E402
from excess_measure_fit import subgroup  # noqa: E402
from excess_variance import primes_spread  # noqa: E402
from norm_rung_check import is_phi_n_divisible  # noqa: E402

from c1_chebotarev_char0_lib import (  # noqa: E402
    double_exponents,
    fD_of,
    factor_int,
    orbit_rep_pair,
)


def carrying_pairs(n: int, p: int) -> list[tuple[tuple, tuple]]:
    mu = subgroup(n, p)
    buckets: dict[tuple, set] = defaultdict(set)
    for f in itertools.product(range(n), repeat=3):
        s = (int(mu[f[0]]) + int(mu[f[1]]) + int(mu[f[2]])) % p
        q = (int(mu[f[0]]) ** 2 + int(mu[f[1]]) ** 2 + int(mu[f[2]]) ** 2) % p
        buckets[(s, q)].add(tuple(sorted(f)))
    out = []
    for mss in buckets.values():
        mss = sorted(mss)
        if len(mss) < 2:
            continue
        for i in range(len(mss)):
            for j in range(i + 1, len(mss)):
                out.append((mss[i], mss[j]))
    return out


def classify_pair(ms, ms2, n: int) -> dict | None:
    f = fD_of(ms, ms2)
    if is_phi_n_divisible(f, n):
        return None
    Na = norm_via_resultant(f, n)
    if Na == 0:
        return None
    g = double_exponents(f, n)
    if not g:
        kind = "auto2"
        Nb = 0
    elif is_phi_n_divisible(g, n):
        kind = "fold_char0"  # Nb=0 identically
        Nb = 0
    else:
        kind = "both"
        Nb = norm_via_resultant(g, n)
    return dict(
        ms=ms, ms2=ms2, Na=abs(Na), Nb=abs(Nb), kind=kind,
        fac=factor_int(abs(Na)), rep=orbit_rep_pair(ms, ms2, n),
    )


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    n = 1 << v
    budget = {4: 40, 5: 40, 6: 30}.get(v, 20)
    print(f"=== char-0 package census n={n}=2^{v} ===")
    t0 = time.time()
    ps, avail = primes_spread(n, budget)
    print(f"primes: {len(ps)}/{avail} in [n²,4n²]")

    # per prime: orbit-reps of carrying pairs + Norm types
    type_hits: dict[tuple, list[int]] = defaultdict(list)  # (Na,kind) -> primes
    for i, p in enumerate(ps):
        pairs = carrying_pairs(n, p)
        if not pairs:
            continue
        types = {}
        reps = set()
        for ms, ms2 in pairs:
            c = classify_pair(ms, ms2, n)
            if c is None:
                continue
            key = (c["Na"], c["kind"], c["Nb"])
            types[key] = types.get(key, 0) + 1
            reps.add(c["rep"])
            type_hits[key].append(p)
        print(f"\np={p}  carrying_pairs={len(pairs)}  Aut-reps={len(reps)}  "
              f"#Norm-types={len(types)}")
        for (Na, kind, Nb), cnt in sorted(types.items(), key=lambda z: -z[1]):
            odd = Na
            while odd % 2 == 0:
                odd //= 2
            print(f"  type |Nα|={Na}={factor_int(Na)}  kind={kind}  |Nb|={Nb}  "
                  f"pairs={cnt}  odd_part={odd}  odd==p? {odd == p}")

    # cross-prime: does any Norm-type hit two primes?
    print("\n--- Norm-types across window ---")
    for key, plist in sorted(type_hits.items(), key=lambda z: -len(set(z[1]))):
        Na, kind, Nb = key
        uniq = sorted(set(plist))
        print(f"  |Nα|={Na} kind={kind} hits_primes={uniq} "
              f"(n_distinct={len(uniq)})")

    # summary verdict line
    multi = sum(1 for plist in type_hits.values() if len(set(plist)) >= 2)
    mono = 0
    for (Na, kind, Nb), plist in type_hits.items():
        for p in set(plist):
            odd = Na
            while odd % 2 == 0:
                odd //= 2
            if odd == p:
                mono += 1
    print(f"\ntypes with ≥2 host primes: {multi}")
    print(f"monoprime incidences (odd_part(N)=host p): {mono}")
    print(f"elapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
