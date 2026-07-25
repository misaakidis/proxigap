#!/usr/bin/env python3
r"""Sparse Norm census in the Conj:SA window — Lemma F completeness probe.

At n=2^v, enumerate f with support in [0, n/2), size ≤ max_support, coeffs in
{-2,-1,1,2} (at most one |coeff|=2). Record monoprime odd parts
q ≡ 1 (mod n) in [n², 4n²] and their 2-adic valuations v₂(|N|).

Finding (n=32): among the 23 window primes ≡1 mod 32,
  {q : ∃ sparse f with |N(f)| = 2⁹·q or 2¹⁰·q}
    equals exactly the 7 W_auto packages. So the high 2-power sparse Norm
filter selects W_auto with no extras and no misses.

n=64: same census with support in [0,32). Default max_support=4 (≤5 is
~17× heavier). See notes/c1_automatic_norms.md §3.3 / §3.4.

Usage:
  python3 experiments/c1_sparse_window_census.py 5            # n=32
  python3 experiments/c1_sparse_window_census.py 6 --max-support 4
  python3 experiments/c1_sparse_window_census.py 6 --max-support 5
  python3 experiments/c1_sparse_window_census.py 6 --primes-only
"""
from __future__ import annotations

import argparse
import itertools
import multiprocessing as mp
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from norm_rung_check import norm_fD  # noqa: E402

# Empirically observed W_auto package valuations at n=32.
N32_WAUTO = {
    1217: 10,
    1249: 10,
    2273: 9,
    2593: 9,
    2689: 9,
    3137: 9,
    4001: 9,
}
N32_WBOTH = {1217: 2, 1249: 2, 1409: 1, 2113: 3}


def is_prime(q: int) -> bool:
    if q < 2:
        return False
    if q % 2 == 0:
        return q == 2
    i = 3
    while i * i <= q:
        if q % i == 0:
            return False
        i += 2
    return True


def window_primes(n: int) -> list[int]:
    lo, hi = n * n, 4 * n * n
    return [q for q in range(lo | 1, hi + 1, 2) if is_prime(q) and q % n == 1]


def _work_est(half: int, max_support: int) -> int:
    work = 0
    for k in range(1, max_support + 1):
        n_idx = 1
        for i in range(k - 1):
            n_idx = n_idx * (half - 1 - i) // (i + 1)
        if k == 1:
            work += 2
        else:
            all_pm1 = 2 * (2 ** (k - 1))
            one_2 = (k - 1) * 2 * (2 ** (k - 2))
            work += n_idx * (all_pm1 + one_2)
    return work


def _eval_chunk(args: tuple) -> tuple[dict[int, set[int]], int, int]:
    """Worker: evaluate all sparse f with fixed support size k on given idxs."""
    n, win, k, idxs_chunk = args
    local: dict[int, set[int]] = defaultdict(set)
    evaluated = 0
    hits = 0
    for idxs in idxs_chunk:
        for cs in itertools.product([-2, -1, 1, 2], repeat=k - 1):
            if sum(abs(c) == 2 for c in cs) > 1:
                continue
            for c0 in (1, 2):
                if c0 == 2 and any(abs(c) == 2 for c in cs):
                    continue
                f = {0: c0}
                for i, e in enumerate(idxs):
                    f[e] = cs[i]
                N = abs(norm_fD(f, n))
                evaluated += 1
                v = 0
                o = N
                while o % 2 == 0:
                    o //= 2
                    v += 1
                if o in win:
                    local[o].add(v)
                    hits += 1
    return dict(local), evaluated, hits


def sparse_v2_census(
    n: int,
    max_support: int = 5,
    min_support: int = 1,
    progress_every: float = 10.0,
    jobs: int = 1,
) -> tuple[dict[int, set[int]], dict]:
    """q → {v₂ : ∃ sparse f with |N| = 2^v · q}.

    Returns (v2s, stats) with timing / enumeration counts.
    """
    half = n // 2
    win = frozenset(window_primes(n))
    v2s: dict[int, set[int]] = defaultdict(set)
    t0 = time.time()
    t_last = t0
    evaluated = 0
    hits = 0
    min_support = max(1, min_support)
    max_support = max(min_support, max_support)
    work_est = _work_est(half, max_support) - (
        _work_est(half, min_support - 1) if min_support > 1 else 0
    )
    jobs = max(1, jobs)

    def _merge(local: dict[int, set[int]], ev: int, hi: int) -> None:
        nonlocal evaluated, hits, t_last
        for q, vs in local.items():
            v2s[q].update(vs)
        evaluated += ev
        hits += hi
        now = time.time()
        if now - t_last >= progress_every:
            pct = 100.0 * evaluated / max(work_est, 1)
            rate = evaluated / max(now - t0, 1e-9)
            eta = (work_est - evaluated) / max(rate, 1e-9)
            print(
                f"  … eval={evaluated}/{work_est} "
                f"({pct:.1f}%) hits={hits} "
                f"{rate:.0f}/s eta={eta:.0f}s jobs={jobs}",
                flush=True,
            )
            t_last = now

    for k in range(min_support, max_support + 1):
        idxs_list = list(itertools.combinations(range(1, half), k - 1))
        if jobs == 1 or len(idxs_list) < jobs:
            local, ev, hi = _eval_chunk((n, win, k, idxs_list))
            _merge(local, ev, hi)
            continue
        # Fine chunks so imap_unordered reports progress often (~few seconds).
        # Target ~2000 norms/chunk ≈ 10s single-thread at n=64.
        norms_per_idxs = (
            2 if k == 1
            else (2 * (2 ** (k - 1)) + (k - 1) * 2 * (2 ** (k - 2)))
        )
        target_norms = 2000
        chunk_size = max(1, target_norms // max(norms_per_idxs, 1))
        chunks = [
            idxs_list[i : i + chunk_size]
            for i in range(0, len(idxs_list), chunk_size)
        ]
        tasks = [(n, win, k, ch) for ch in chunks]
        print(
            f"  k={k}: {len(idxs_list)} idx-tuples → {len(chunks)} chunks "
            f"(~{chunk_size} idxs/chunk)",
            flush=True,
        )
        with mp.Pool(jobs) as pool:
            for local, ev, hi in pool.imap_unordered(_eval_chunk, tasks):
                _merge(local, ev, hi)

    stats = {
        "evaluated": evaluated,
        "work_est": work_est,
        "hits": hits,
        "seconds": time.time() - t0,
        "max_support": max_support,
        "min_support": min_support,
        "jobs": jobs,
    }
    return dict(v2s), stats


def analyze_high_v2(
    n: int,
    win: list[int],
    v2s: dict[int, set[int]],
) -> None:
    """Report v₂ profile and candidate high-v₂ filters (W_auto analogues)."""
    max_v_by_q = {q: max(v2s[q]) if q in v2s and v2s[q] else -1 for q in win}
    all_v = sorted({v for s in v2s.values() for v in s})
    print(f"\nv₂ values observed (any sparse monoprime): {all_v}")

    # Histogram: how many primes attain each max-v₂.
    max_hist = Counter(max_v_by_q[q] for q in win)
    print("max-v₂ histogram (#primes by their highest sparse v₂):")
    for mv in sorted(max_hist):
        label = "none" if mv < 0 else str(mv)
        print(f"  max_v2={label:>4}: {max_hist[mv]} primes")

    # Global frequency of each v₂ (prime may contribute multiple).
    v_hist = Counter()
    for q in win:
        for v in v2s.get(q, ()):
            v_hist[v] += 1
    print("v₂ coverage (#primes that admit that exact v₂):")
    for v in sorted(v_hist):
        print(f"  v2={v:2d}: {v_hist[v]} primes")

    # High-v₂ probe: thresholds near half-field scale.
    # Emp anchors: n=16 → {5,8}; n=32 → {9,10}; n=64 unknown.
    half = n // 2
    print(f"\nHigh-v₂ filter candidates (n/2={half}):")
    # Propose singleton and pair windows at the top of the observed spectrum.
    if not all_v:
        print("  (no monoprime sparse Norms hit window primes)")
        return

    top = sorted(all_v, reverse=True)
    # Consider filters = top-k singleton/pairs that keep small candidate sets.
    proposals: list[set[int]] = []
    for k in (1, 2, 3):
        if len(top) >= k:
            proposals.append(set(top[:k]))
    # Also explicit near-half windows if anything lives there.
    near_half = {v for v in all_v if v >= half - 4}
    if near_half and near_half not in proposals:
        proposals.append(near_half)
    # Mid-high band inspired by n=32's {9,10} ≈ half/2-ish growth.
    for lo in range(max(all_v) - 3, max(all_v) + 1):
        band = {v for v in all_v if v >= lo}
        if band and band not in proposals:
            proposals.append(band)

    seen: set[frozenset[int]] = set()
    for filt in proposals:
        key = frozenset(filt)
        if key in seen:
            continue
        seen.add(key)
        cand = [q for q in win if v2s.get(q, set()) & filt]
        print(
            f"  v2∈{sorted(filt)}: {len(cand)} primes → {cand}"
        )


def report_n32(win: list[int], v2s: dict[int, set[int]]) -> None:
    auto_vals = {9, 10}
    cand = [q for q in win if v2s.get(q, set()) & auto_vals]
    print(f"\nW_auto filter v2∈{{9,10}}: {cand}")
    print(f"  equals known W_auto? {set(cand) == set(N32_WAUTO)}")
    print(f"  known W_auto: {sorted(N32_WAUTO)}")

    both_vals = {1, 2, 3}
    both_cand = [q for q in win if v2s.get(q, set()) & both_vals]
    print(
        f"\nW_both exponent filter v2∈{{1,2,3}}: {len(both_cand)} primes "
        f"(too loose; need Ker(Norm)/equality)"
    )
    print(f"  known W_both: {sorted(N32_WBOTH)}")
    print(f"  subset? {set(N32_WBOTH) <= set(both_cand)}")

    print("\npackage Norms present in sparse class:")
    ok = True
    for q, a in sorted(N32_WAUTO.items()):
        has = a in v2s.get(q, set())
        if not has:
            ok = False
        print(f"  |N|=2^{a}·{q}: {'OK' if has else 'MISS'}")
    for q, a in sorted(N32_WBOTH.items()):
        has = a in v2s.get(q, set())
        if not has:
            ok = False
        print(f"  |N|=2^{a}·{q} (both): {'OK' if has else 'MISS'}")
    print("VERIFY", "OK" if ok and set(cand) == set(N32_WAUTO) else "FAIL")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "v",
        nargs="?",
        type=int,
        default=5,
        help="n = 2^v (default 5 → n=32)",
    )
    ap.add_argument(
        "--max-support",
        type=int,
        default=None,
        help="max |supp f| (default: 5 for n≤32, 4 for n≥64)",
    )
    ap.add_argument(
        "--min-support",
        type=int,
        default=1,
        help="min |supp f| (use 5 to skip cheaper sizes already banked)",
    )
    ap.add_argument(
        "--primes-only",
        action="store_true",
        help="only list window primes ≡1 mod n",
    )
    ap.add_argument(
        "--progress-every",
        type=float,
        default=15.0,
        help="progress print interval in seconds",
    )
    ap.add_argument(
        "--jobs",
        type=int,
        default=1,
        help="parallel workers (ProcessPool; useful for n≥64, support≤5)",
    )
    args = ap.parse_args()
    n = 1 << args.v
    max_support = args.max_support
    if max_support is None:
        max_support = 4 if n >= 64 else 5

    win = window_primes(n)
    print(f"=== sparse window census n={n} ===")
    print(f"#primes ≡1 mod {n} in [{n*n},{4*n*n}]: {len(win)}")
    print(f"primes: {win}")
    if args.primes_only:
        return

    print(
        f"enumerating sparse f: support⊂[0,{n//2}), "
        f"size∈[{args.min_support},{max_support}], "
        f"coeffs ±1/±2 (≤1 of |2|), jobs={args.jobs}"
    )
    v2s, stats = sparse_v2_census(
        n,
        max_support=max_support,
        min_support=args.min_support,
        progress_every=args.progress_every,
        jobs=args.jobs,
    )
    print(
        f"sparse census [{stats['seconds']:.1f}s]; "
        f"evaluated={stats['evaluated']} (est {stats['work_est']}); "
        f"jobs={stats['jobs']}; "
        f"#primes hit: {sum(1 for q in win if q in v2s)}/{len(win)}"
    )

    print("\nv₂ profiles (monoprime sparse Norms):")
    for q in win:
        print(f"  q={q:5d}  v2={sorted(v2s.get(q, []))}")

    analyze_high_v2(n, win, v2s)

    if n == 32:
        report_n32(win, v2s)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
