#!/usr/bin/env python3
r"""Equality-locus Norm census: both with |Nα|=M_{n/2}(α).

At n=16 the locus has ≤14 distinct |N| and 5 odd_parts, all below n².
See notes/c1_equality_norms.md.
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
    odd_part,
)
from c1_square_link_verify import m_half  # noqa: E402


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    n = 1 << v
    lo, hi = n * n, 4 * n * n
    print(f"=== equality-locus Norms n={n} window=[{lo},{hi}] ===")
    t0 = time.time()
    rows = []
    for ms, ms2 in iter_orbit_reps(n):
        c = classify(ms, ms2, n)
        if c is None or c["kind"] != "both":
            continue
        if m_half(fD_of(ms, ms2), n) != c["Na"]:
            continue
        rows.append(c)
    print(f"equality both: {len(rows)} [{time.time()-t0:.1f}s]")

    norms = Counter(r["Na"] for r in rows)
    odds = Counter(int(r["odd"]) for r in rows)
    mono = [r for r in rows if is_prime_odd(int(r["odd"]))]
    win = [r for r in mono if lo <= int(r["odd"]) <= hi]
    print(f"#distinct |N|={len(norms)} #distinct odd={len(odds)} "
          f"odd=1={odds.get(1,0)} mono={len(mono)} window-ready={len(win)}")

    print("\n|N| → count (factored):")
    for Na, cnt in sorted(norms.items(), key=lambda z: -z[1]):
        print(f"  {Na:10d} = {factor_int(Na):25s} ×{cnt}  odd={odd_part(Na)}")

    print("\nodd_parts:")
    for o, cnt in sorted(odds.items()):
        loc = (
            "WIN" if lo <= o <= hi and is_prime_odd(o)
            else "below" if o < lo
            else "above" if o > hi
            else "comp"
        )
        print(f"  odd={o:6d} ×{cnt:5d}  /n²={o/(n*n):.3f}  {loc}")

    if mono:
        locs = [int(r["odd"]) / (n * n) for r in mono]
        print(
            f"\nmono odd/n²: frac_<1={sum(x<1 for x in locs)/len(locs):.3f} "
            f"[1,4]={sum(1<=x<=4 for x in locs)/len(locs):.3f} "
            f">4={sum(x>4 for x in locs)/len(locs):.3f}"
        )


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
