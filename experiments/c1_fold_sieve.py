#!/usr/bin/env python3
r"""Fold-sieve probe: P(fold OK | odd monoprime q in Conj window).

Among Aut-reps with odd_part(Nα)=q prime in [n²,4n²]:
  - fraction carrying-ready (fold OK)
  - for kind=both: P(q | Nβ) vs naive 1/q
  - per-window-prime table

See notes/c1_fold_sieve.md. Reuses c1_chebotarev_oddpart.classify.
"""
from __future__ import annotations

import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_oddpart import (  # noqa: E402
    classify,
    fires_at_odd,
    is_prime_odd,
    iter_orbit_reps,
    odd_part,
)
from c1_chebotarev_char0_lib import factor_int  # noqa: E402


def collect_rows(n: int, max_reps: int = 0, mode: str = "lex") -> list[dict]:
    rows: list[dict] = []
    if mode == "random":
        import itertools
        import random

        rng = random.Random(0)
        triples = list(itertools.combinations_with_replacement(range(n), 3))
        seen: set[frozenset] = set()
        target = max_reps or 20000
        while len(rows) < target:
            i, j = rng.sample(range(len(triples)), 2)
            ms, ms2 = triples[i], triples[j]
            from c1_chebotarev_char0_lib import orbit_rep_pair

            rep = orbit_rep_pair(ms, ms2, n)
            if rep in seen:
                continue
            seen.add(rep)
            a, b = sorted(rep)
            c = classify(a, b, n)
            if c is None:
                continue
            rows.append(c)
    else:
        for ms, ms2 in iter_orbit_reps(n):
            c = classify(ms, ms2, n)
            if c is None:
                continue
            rows.append(c)
            if max_reps and len(rows) >= max_reps:
                break
    return rows


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    max_reps = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    mode = sys.argv[3] if len(sys.argv) > 3 else "lex"
    n = 1 << v
    lo, hi = n * n, 4 * n * n
    print(f"=== fold sieve n={n}=2^{v} window=[{lo},{hi}] "
          f"max_reps={max_reps or 'all'} mode={mode} ===")
    t0 = time.time()
    rows = collect_rows(n, max_reps, mode)
    print(f"Aut-reps: {len(rows)} [{time.time()-t0:.1f}s]")

    # Monoprime reps with odd in window
    win_mono = [
        r for r in rows
        if is_prime_odd(int(r["odd"])) and lo <= int(r["odd"]) <= hi
    ]
    ready = [r for r in win_mono if fires_at_odd(r)]
    not_ready = [r for r in win_mono if not fires_at_odd(r)]

    print(f"\nmonoprime odd in window: {len(win_mono)} "
          f"({100*len(win_mono)/len(rows):.3f}% of all reps)")
    print(f"  carrying-ready (fold OK): {len(ready)} "
          f"({100*len(ready)/max(1,len(win_mono)):.2f}% of window mono)")
    print(f"  NOT fold OK: {len(not_ready)} "
          f"({100*len(not_ready)/max(1,len(win_mono)):.2f}%)")
    print(f"  P(ready | win mono) = {len(ready)/max(1,len(win_mono)):.4e}")
    print(f"  P(ready | all reps)  = {len(ready)/len(rows):.4e}")

    by_kind_win = Counter(r["kind"] for r in win_mono)
    by_kind_ready = Counter(r["kind"] for r in ready)
    by_kind_bad = Counter(r["kind"] for r in not_ready)
    print(f"\n  window mono by kind: {dict(by_kind_win)}")
    print(f"  ready by kind:       {dict(by_kind_ready)}")
    print(f"  NOT ready by kind:   {dict(by_kind_bad)}")

    # both-only: second norm divisibility
    both_win = [r for r in win_mono if r["kind"] == "both"]
    both_qdiv = [r for r in both_win if int(r["Nb"]) % int(r["odd"]) == 0]
    both_nodiv = [r for r in both_win if int(r["Nb"]) % int(r["odd"]) != 0]
    q_vals = sorted({int(r["odd"]) for r in both_win})
    print(f"\nkind=both with q in window: {len(both_win)}")
    if both_win:
        rate = len(both_qdiv) / len(both_win)
        print(f"  q | Nβ: {len(both_qdiv)}/{len(both_win)} = {rate:.4f}")
        naive = sum(1.0 / q for q in q_vals) / len(q_vals) if q_vals else 0
        print(f"  mean_q 1/q over window primes hit: {naive:.6f}")
        print(f"  ratio emp/naive: {rate/naive:.2f}" if naive else "")

    per_q: dict[int, dict] = defaultdict(lambda: Counter())
    for r in win_mono:
        q = int(r["odd"])
        per_q[q]["total"] += 1
        per_q[q][r["kind"]] += 1
        if fires_at_odd(r):
            per_q[q]["ready"] += 1
        if r["kind"] == "both":
            per_q[q]["both"] += 1
            if int(r["Nb"]) % q == 0:
                per_q[q]["q_div_Nb"] += 1

    print(f"\nper window prime q (monoprime reps):")
    print(f"{'q':>6} {'#rep':>6} {'ready':>6} {'auto2':>6} {'fold0':>6} "
          f"{'both':>6} {'q|Nb':>6} {'1/q':>10}")
    for q in sorted(per_q):
        d = per_q[q]
        print(f"{q:6d} {d['total']:6d} {d['ready']:6d} "
              f"{d['auto2']:6d} {d['fold_char0']:6d} {d['both']:6d} "
              f"{d['q_div_Nb']:6d} {1/q:10.6f}")

    # Archimedean: log2(odd) for window mono vs ready
    if win_mono:
        import numpy as np

        logs_all = [math.log2(int(r["odd"])) for r in win_mono]
        logs_ok = [math.log2(int(r["odd"])) for r in ready]
        print(f"\nlog2(q) window mono: mean={np.mean(logs_all):.2f} "
              f"med={np.median(logs_all):.2f}")
        if ready:
            print(f"log2(q) ready only:  mean={np.mean(logs_ok):.2f} "
                  f"med={np.median(logs_ok):.2f}")

    # Sieve compression factor vs raw monoprime-in-window (§7 emp)
    mono_all = sum(1 for r in rows if is_prime_odd(int(r["odd"])))
    win_frac_raw = len(win_mono) / len(rows)
    win_frac_sieve = len(ready) / len(rows)
    if win_mono:
        cond = len(ready) / len(win_mono)
        print(f"\nsieve compression:")
        print(f"  P(win mono | all)     = {win_frac_raw:.4e}  "
              f"(~25% among mono at n=16)")
        print(f"  P(ready | win mono)   = {cond:.4e}  (fold sieve)")
        print(f"  P(ready | all)        = {win_frac_sieve:.4e}")
        print(f"  product check         = {win_frac_raw*cond:.4e}")

    # Orbit mass on ready window types
    if ready:
        orb_sum = sum(r["orb"] for r in ready)
        print(f"\nready window: {len(ready)} types, orbit mass Σ|Orb|={orb_sum}, "
              f"max orb={max(r['orb'] for r in ready)}")
        for r in sorted(ready, key=lambda x: int(x["odd"])):
            print(f"  q={int(r['odd'])} kind={r['kind']} |N|={factor_int(int(r['Na']))} "
                  f"orb={r['orb']}")

    print(f"\nelapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
