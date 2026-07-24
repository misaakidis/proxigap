#!/usr/bin/env python3
r"""Automatic-kind census: auto2 / fold_char0 Aut-reps — the W(n) producers.

At n=16 every window-ready type is automatic (no both). These kinds have
strikingly few distinct |N| values; window-ready = Aut-orbits of 1–2 Norm types.

See notes/c1_fold_sieve.md §9.
"""
from __future__ import annotations

import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_lib import factor_int, fD_of  # noqa: E402
from c1_chebotarev_oddpart import (  # noqa: E402
    classify,
    is_prime_odd,
    iter_orbit_reps,
)


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    n = 1 << v
    lo, hi = n * n, 4 * n * n
    print(f"=== automatic kinds n={n} window=[{lo},{hi}] ===")
    t0 = time.time()
    auto, fold = [], []
    for ms, ms2 in iter_orbit_reps(n):
        c = classify(ms, ms2, n)
        if c is None:
            continue
        if c["kind"] == "auto2":
            auto.append(c)
        elif c["kind"] == "fold_char0":
            fold.append(c)
    print(f"auto2={len(auto)} fold_char0={len(fold)} [{time.time()-t0:.1f}s]")

    for label, rows in (("auto2", auto), ("fold_char0", fold)):
        norms = Counter(r["Na"] for r in rows)
        odds = Counter(int(r["odd"]) for r in rows)
        wr = [
            r for r in rows
            if is_prime_odd(int(r["odd"])) and lo <= int(r["odd"]) <= hi
        ]
        print(f"\n{label}: #distinct|N|={len(norms)} #distinct odd={len(odds)} "
              f"odd=1: {odds.get(1,0)} window-ready={len(wr)}")
        print(f"  |N| → count (factored):")
        for Na, cnt in sorted(norms.items(), key=lambda z: -z[1]):
            print(f"    {Na:10d} = {factor_int(Na):20s}  ×{cnt}")
        if wr:
            print(f"  window-ready Norm types:")
            by = Counter((int(r["odd"]), r["Na"]) for r in wr)
            for (o, Na), cnt in sorted(by.items()):
                print(f"    q={o} |N|={Na}={factor_int(Na)} reps={cnt}")

    # W_auto
    wr_all = [
        r for r in auto + fold
        if is_prime_odd(int(r["odd"])) and lo <= int(r["odd"]) <= hi
    ]
    print(f"\nW_auto(n) = #{len(wr_all)}  (all window-ready automatic)")
    print(f"distinct (q,|N|) pairs: "
          f"{len({(int(r['odd']), r['Na']) for r in wr_all})}")
    # sample fD for each type
    seen = set()
    for r in wr_all:
        key = (r["kind"], int(r["odd"]), r["Na"])
        if key in seen:
            continue
        seen.add(key)
        print(f"  sample {key}: fD={fD_of(r['ms'], r['ms2'])}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
