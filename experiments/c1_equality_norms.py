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
    verify = "--verify" in sys.argv
    n = 1 << v
    if verify:
        from norm_rung_check import norm_fD

        templates = {
            "1+ζ": ({0: 1, 1: 1}, 2),
            "1+ζ²": ({0: 1, 2: 1}, 4),
            "1+ζ⁴": ({0: 1, 4: 1}, 16),
            "2": ({0: 2}, 256),
            "1+ζ+ζ³": ({0: 1, 1: 1, 3: 1}, 17),
            "1+ζ+ζ⁷": ({0: 1, 1: 1, 7: 1}, 49),
            "1+ζ²+ζ⁶": ({0: 1, 2: 1, 6: 1}, 81),
            "1+ζ+ζ³+ζ⁷": ({0: 1, 1: 1, 3: 1, 7: 1}, 194),
        }
        print("=== verify equality Norm templates n=16 ===")
        ok = True
        for name, (f, expect) in templates.items():
            got = abs(norm_fD(f, 16))
            status = "OK" if got == expect else "FAIL"
            if got != expect:
                ok = False
            print(f"  N({name})={got} expect={expect} {status}")
        # derived list
        derived = [
            (2, 2), (4, 4), (8, 8), (16, 16), (32, 32), (64, 64), (256, 256),
            (34, 2 * 17), (68, 4 * 17), (136, 8 * 17), (272, 16 * 17),
            (98, 2 * 49), (324, 4 * 81), (194, 194),
        ]
        print("derived |N| set:", sorted(x for x, _ in derived))
        print("VERIFY", "OK" if ok else "FAIL")
        return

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
