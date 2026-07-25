#!/usr/bin/env python3
r"""W_both census: P(q|Nβ) on window-monoprime both branch.

Full or partial Aut-rep sweep at n=2^v, reporting:
  - window-monoprime counts by kind (auto2 / fold_char0 / both)
  - P(q|Nβ | kind=both, q∈[n²,4n²])
  - all window-ready types (fold OK ∧ monoprime window)
  - W(n) = W_auto + W_both split

See notes/c1_fold_sieve.md §2.1, notes/c1_wboth_n32.md.
"""
from __future__ import annotations

import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_lib import factor_int  # noqa: E402
from c1_chebotarev_oddpart import (  # noqa: E402
    classify,
    fires_at_odd,
    is_prime_odd,
    iter_orbit_reps,
)


def census(n: int, max_reps: int = 0) -> dict:
    lo, hi = n * n, 4 * n * n
    total = win_mono = both_win = both_qdiv = ready = 0
    ready_both: list[dict] = []
    ready_auto: list[dict] = []
    per_q: dict[int, Counter] = defaultdict(Counter)
    by_kind_win = Counter()
    by_kind_ready = Counter()

    for ms, ms2 in iter_orbit_reps(n):
        c = classify(ms, ms2, n)
        if c is None:
            continue
        total += 1
        o = int(c["odd"])
        if is_prime_odd(o) and lo <= o <= hi:
            win_mono += 1
            by_kind_win[c["kind"]] += 1
            per_q[o]["total"] += 1
            per_q[o][c["kind"]] += 1
            if c["kind"] == "both":
                both_win += 1
                if int(c["Nb"]) % o == 0:
                    both_qdiv += 1
                    per_q[o]["q_div_Nb"] += 1
            if fires_at_odd(c):
                ready += 1
                by_kind_ready[c["kind"]] += 1
                per_q[o]["ready"] += 1
                if c["kind"] == "both":
                    ready_both.append(c)
                elif c["kind"] in ("auto2", "fold_char0"):
                    ready_auto.append(c)
        if max_reps and total >= max_reps:
            break

    q_vals = sorted(per_q)
    naive = sum(1.0 / q for q in q_vals) / len(q_vals) if q_vals else 0.0
    rate = both_qdiv / max(1, both_win)
    return dict(
        n=n, lo=lo, hi=hi, total=total, win_mono=win_mono,
        both_win=both_win, both_qdiv=both_qdiv, ready=ready,
        ready_both=ready_both, ready_auto=ready_auto,
        by_kind_win=by_kind_win, by_kind_ready=by_kind_ready,
        per_q=dict(per_q), naive=naive, rate=rate,
    )


def print_report(r: dict, t0: float) -> None:
    n, lo, hi = r["n"], r["lo"], r["hi"]
    total = r["total"]
    print(f"=== W_both census n={n} window=[{lo},{hi}] "
          f"reps={total} [{time.time()-t0:.1f}s] ===")
    print(f"window-monoprime: {r['win_mono']} ({100*r['win_mono']/total:.2f}%)")
    print(f"  by kind: {dict(r['by_kind_win'])}")
    print(f"carrying-ready: {r['ready']} "
          f"({100*r['ready']/max(1,r['win_mono']):.3f}% of win mono)")
    print(f"  by kind: {dict(r['by_kind_ready'])}")
    print(f"W_auto={len(r['ready_auto'])}  W_both={len(r['ready_both'])}  "
          f"W={r['ready']}")

    if r["both_win"]:
        print(f"\nboth branch: q|Nβ = {r['both_qdiv']}/{r['both_win']} "
              f"= {r['rate']:.6f}")
        print(f"  mean_q 1/q = {r['naive']:.6f}")
        print(f"  ratio emp/naive = {r['rate']/r['naive']:.2f}"
              if r["naive"] else "")

    print("\nwindow-ready both types (q, |Nα|, |Nβ|, gcd):")
    for c in sorted(r["ready_both"], key=lambda x: int(x["odd"])):
        q = int(c["odd"])
        g = math.gcd(q, int(c["Nb"]))
        print(f"  q={q:5d} |Na|={factor_int(int(c['Na'])):30s} "
              f"|Nb|={factor_int(int(c['Nb'])):30s} gcd={g} orb={c['orb']}")

    print("\nwindow-ready automatic types:")
    for c in sorted(r["ready_auto"], key=lambda x: int(x["odd"])):
        print(f"  q={int(c['odd']):5d} kind={c['kind']:10s} "
              f"|Na|={factor_int(int(c['Na'])):30s} orb={c['orb']}")

    print("\nper window prime q:")
    print(f"{'q':>6} {'#rep':>6} {'ready':>6} {'auto2':>6} {'fold0':>6} "
          f"{'both':>6} {'q|Nb':>6} {'1/q':>10}")
    for q in sorted(r["per_q"]):
        d = r["per_q"][q]
        print(f"{q:6d} {d['total']:6d} {d.get('ready',0):6d} "
              f"{d.get('auto2',0):6d} {d.get('fold_char0',0):6d} "
              f"{d.get('both',0):6d} {d.get('q_div_Nb',0):6d} {1/q:10.6f}")


def verify_forms() -> bool:
    """Closed forms for the 4 n=32 window-both packages (c1_wboth_n32.md §1.1)."""
    from norm_rung_check import norm_fD

    forms = [
        (1217, 4868, "1+ζ+ζ²−ζ⁹", {0: 1, 1: 1, 2: 1, 9: -1},
         "1+ζ−ζ³+ζ⁵−ζ⁷", {0: 1, 1: 1, 3: -1, 5: 1, 7: -1}),
        (1249, 4996, "1+ζ+ζ³+ζ⁸", {0: 1, 1: 1, 3: 1, 8: 1},
         "1−ζ+ζ²+ζ⁴+ζ⁶", {0: 1, 1: -1, 2: 1, 4: 1, 6: 1}),
        (1409, 2818, "1+ζ−ζ²+ζ⁶", {0: 1, 1: 1, 2: -1, 6: 1},
         "1+ζ+ζ²+ζ⁴+ζ⁵", {0: 1, 1: 1, 2: 1, 4: 1, 5: 1}),
        (2113, 16904, "1+ζ+ζ²−ζ³", {0: 1, 1: 1, 2: 1, 3: -1},
         "1−ζ−ζ³−ζ⁵−ζ⁹", {0: 1, 1: -1, 3: -1, 5: -1, 9: -1}),
    ]
    print("=== verify n=32 window-both closed forms ===")
    ok = True
    for q, Na, n1, f1, n2, f2 in forms:
        N1 = abs(norm_fD(f1, 32))
        N2 = abs(norm_fD(f2, 32))
        s1 = "OK" if N1 == Na else "FAIL"
        s2 = "OK" if N2 == q else "FAIL"
        if N1 != Na or N2 != q:
            ok = False
        print(f"  q={q}: N({n1})={factor_int(N1)} {s1}; "
              f"N({n2})={factor_int(N2)} {s2}")
    print("VERIFY", "OK" if ok else "FAIL")
    return ok


def main() -> None:
    if "--verify-forms" in sys.argv:
        if not verify_forms():
            sys.exit(1)
        return
    args = [a for a in sys.argv[1:] if a != "--verify-forms"]
    v = int(args[0]) if args else 5
    max_reps = int(args[1]) if len(args) > 1 else 0
    n = 1 << v
    t0 = time.time()
    r = census(n, max_reps)
    print_report(r, t0)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
