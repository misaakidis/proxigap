#!/usr/bin/env python3
r"""Chebotarev §1 probe: accident classes as cross-prime Frobenius events.

Label carrying collisions by scale-normalized exponent multisets
(indices into μ_n = ⟨ζ⟩). Same label fires at p iff the corresponding
cyclotomic relation vanishes mod p (norm-divisibility / Chebotarev event).

Measures:
  (1) hit rate per class across critical-window primes
  (2) pairwise co-occurrence vs independence  P(A∧B) / (P(A)P(B))
  (3) whether Var is carried by few frequent classes

See notes/c1_chebotarev_exc.md.
"""
from __future__ import annotations

import itertools
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from excess_measure_fit import R3_excess, subgroup  # noqa: E402
from excess_variance import primes_spread, describe  # noqa: E402


def scale_normalize(ms: tuple[int, ...], n: int) -> tuple[int, ...]:
    """Orbit under a ↦ c·a (mod n) on exponents; pick lex-min representative."""
    best = None
    for c in range(n):
        if math.gcd(c, n) != 1:
            continue
        cand = tuple(sorted((c * x) % n for x in ms))
        if best is None or cand < best:
            best = cand
    return best  # type: ignore[return-value]


def carrying_classes(n: int, p: int) -> set[frozenset[tuple[int, ...]]]:
    """Scale-normalized collision classes: frozensets of exponent multisets."""
    mu = subgroup(n, p)
    buckets: dict[tuple[int, int], set[tuple[int, ...]]] = defaultdict(set)
    for f in itertools.product(range(n), repeat=3):
        s = (int(mu[f[0]]) + int(mu[f[1]]) + int(mu[f[2]])) % p
        q = (int(mu[f[0]]) ** 2 + int(mu[f[1]]) ** 2 + int(mu[f[2]]) ** 2) % p
        ms = tuple(sorted(f))
        buckets[(s, q)].add(ms)
    classes: set[frozenset[tuple[int, ...]]] = set()
    for mss in buckets.values():
        if len(mss) < 2:
            continue
        # normalize whole class by scaling the lex-smallest multiset to its orbit min
        # then scale all members by the same c
        seed = min(mss)
        best_class = None
        for c in range(n):
            if math.gcd(c, n) != 1:
                continue
            scaled = frozenset(tuple(sorted((c * x) % n for x in m)) for m in mss)
            if best_class is None or scaled < best_class:
                best_class = scaled
        assert best_class is not None
        classes.add(best_class)
    return classes


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    budget = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    n = 1 << v
    print(f"=== Chebotarev probe n={n}=2^{v} budget={budget} ===")
    t0 = time.time()
    ps, avail = primes_spread(n, budget)
    print(f"primes: {len(ps)}/{avail} in [n²,4n²]")

    # class -> list of bool hit per prime
    class_hits: dict[frozenset, list[int]] = defaultdict(lambda: [0] * len(ps))
    Ks = []
    Exc = []
    for i, p in enumerate(ps):
        cls = carrying_classes(n, p)
        Ks.append(len(cls))
        Exc.append(R3_excess(n, p))
        for c in cls:
            class_hits[c][i] = 1
        if (i + 1) % 10 == 0:
            print(f"  … {i+1}/{len(ps)} primes ({time.time()-t0:.0f}s)", flush=True)

    # hit rates
    rates = []
    for c, hits in class_hits.items():
        h = sum(hits)
        rates.append((h / len(ps), h, c))
    rates.sort(reverse=True)

    print(f"\n#distinct classes ever seen: {len(rates)}")
    print(f"E[K]={np.mean(Ks):.2f}  relvar(K)={describe(np.array(Ks,float))['relvar']:.3f}")
    print(f"E[Exc]={np.mean(Exc):.1f}  relvar(Exc)={describe(np.array(Exc,float))['relvar']:.3f}")
    print("\nTop hit-rate classes (rate, hits, #multisets in class):")
    for rate, h, c in rates[:12]:
        print(f"  {rate:5.2f}  {h:3d}/{len(ps)}  size={len(c)}  sample={sorted(c)[:3]}…")

    # pairwise: among classes with hit≥2
    frequent = [(c, np.array(hits, float)) for c, hits in class_hits.items() if sum(hits) >= 2]
    print(f"\nClasses with ≥2 hits: {len(frequent)}")
    ratios = []
    indep_ok = 0
    indep_bad = 0
    for i in range(len(frequent)):
        for j in range(i + 1, len(frequent)):
            a, ha = frequent[i]
            b, hb = frequent[j]
            pa, pb = ha.mean(), hb.mean()
            pab = float((ha * hb).mean())
            if pa * pb < 1e-12:
                continue
            r = pab / (pa * pb)
            ratios.append(r)
            # independence within factor 2
            if 0.5 <= r <= 2.0:
                indep_ok += 1
            else:
                indep_bad += 1
    if ratios:
        arr = np.array(ratios)
        print(
            f"pairwise P(A∧B)/(P(A)P(B)): median={np.median(arr):.3f} "
            f"mean={arr.mean():.3f} p10={np.percentile(arr,10):.3f} "
            f"p90={np.percentile(arr,90):.3f}"
        )
        print(f"  factor-of-2 of independence: {indep_ok} ok / {indep_bad} bad "
              f"({100*indep_ok/max(indep_ok+indep_bad,1):.0f}% ok)")
    else:
        print("no pairwise data")

    # sparse family check: how many primes does each class hit?
    hit_counts = [h for _, h, _ in rates]
    print(f"\nhits-per-class: mean={np.mean(hit_counts):.2f} max={max(hit_counts)} "
          f"(Chebotarev: each class should hit O(log N / log p) ~ few primes)")

    # within-prime clustering (the actual overdispersion engine)
    nz = [(p, k, e) for p, k, e in zip(ps, Ks, Exc) if k > 0]
    print(f"\nnonzero primes: {len(nz)}/{len(ps)} "
          f"(hit-rate={len(nz)/len(ps):.2f})")
    for p, k, e in sorted(nz, key=lambda z: -z[1])[:8]:
        print(f"  p={p}  K_class={k}  Exc={e}  Exc/n={e/n:.1f}")
    total_k = sum(Ks) or 1
    cum = 0
    for i, k in enumerate(sorted(Ks, reverse=True)):
        cum += k
        if cum >= 0.8 * total_k:
            print(f"80% of class-mass on top {i+1}/{len(ps)} primes")
            break
    print(f"elapsed {time.time()-t0:.0f}s")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
