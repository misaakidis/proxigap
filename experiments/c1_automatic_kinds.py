#!/usr/bin/env python3
r"""Automatic-kind census: auto2 / fold_char0 Aut-reps — the W(n) producers.

At n=16 every window-ready type is automatic (no both). These kinds have
strikingly few distinct |N| values; window-ready = Aut-orbits of 1–2 Norm types.

See notes/c1_fold_sieve.md §8–9, notes/c1_automatic_norms.md.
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
from norm_rung_check import norm_fD  # noqa: E402

# Closed-form templates at n=16 (notes/c1_automatic_norms.md §2).
N16_AUTO2: dict[int, dict[int, int]] = {
    256: {0: 1, 8: -1},
    512: {0: 1, 1: 1, 8: -1, 9: -1},
    1024: {0: 1, 2: 1, 8: -1, 10: -1},
    4096: {0: 1, 4: 1, 8: -1, 12: -1},
    4352: {0: 1, 1: 1, 3: 1, 8: -1, 9: -1, 11: -1},
    12544: {0: 1, 1: 1, 7: 1, 8: -1, 9: -1, 15: -1},
    20736: {0: 1, 2: 1, 6: 1, 8: -1, 10: -1, 14: -1},
    65536: {0: 2, 8: -2},
    65792: {0: 2, 1: 1, 8: -2, 9: -1},
    73984: {0: 2, 2: 1, 8: -2, 10: -1},
    160000: {0: 2, 4: 1, 8: -2, 12: -1},
    1679616: {0: 3, 8: -3},
}
N16_FOLD: dict[int, dict[int, int]] = {
    32: {0: 1, 4: 1, 1: -1, 5: -1},
    64: {0: 1, 4: 1, 2: -1, 6: -1},
    544: {0: 1, 1: 1, 4: 1, 3: -1, 9: -1, 15: -1},
    1088: {0: 1, 1: 1, 4: 1, 2: -1, 6: -1, 9: -1},
    3104: {0: 1, 1: 1, 4: 1, 3: -1, 7: -1, 9: -1},
    3136: {0: 1, 1: 1, 4: 1, 2: -1, 9: -1, 14: -1},
    5184: {0: 2, 4: 1, 2: -1, 8: -1, 14: -1},
    9248: {0: 2, 4: 1, 3: -1, 7: -1, 8: -1},
    10784: {0: 2, 4: 1, 1: -1, 5: -1, 8: -1},
    18496: {0: 2, 4: 1, 2: -1, 6: -1, 8: -1},
}

# n=32 window fold_char0 packages (notes/c1_automatic_norms.md §3).
N32_WINDOW_PACKS: dict[int, tuple[int, dict[int, int]]] = {
    1217: (2**10 * 1217, {0: 1, 1: -2, 2: -1, 8: -1, 10: 1}),
    1249: (2**10 * 1249, {0: 1, 1: -2, 6: -1, 8: -1, 14: 1}),
    2273: (2**9 * 2273, {0: 1, 1: -2, 3: -1, 8: -1, 11: -1}),
    2593: (2**9 * 2593, {0: 1, 1: -2, 7: -1, 8: -1, 15: -1}),
    2689: (2**9 * 2689, {0: 1, 1: -2, 5: -1, 8: -1, 13: -1}),
    3137: (2**9 * 3137, {0: 1, 1: -2, 3: -1, 8: 1, 11: 1}),
    4001: (2**9 * 4001, {0: 1, 1: -2, 5: 1, 8: -1, 13: 1}),
}
N32_WINDOW_ATOMS: dict[int, dict[int, int]] = {
    1217: {0: 1, 1: 1, 3: -1, 5: 1, 7: -1},
    1249: {0: 1, 1: -1, 2: 1, 4: 1, 6: 1},
    2273: {0: 1, 1: -1, 2: -1, 4: 1, 12: 1},
    2593: {0: 1, 1: -1, 2: -1, 4: 1, 6: 1},
    2689: {0: 1, 1: -1, 2: 1, 3: -1, 8: -1},
    4001: {0: 1, 1: -1, 2: 1, 3: -1, 7: -1},
}


def verify_n32_window() -> bool:
    print("=== verify n=32 window fold_char0 packages ===")
    ok = True
    for q, (want, f) in sorted(N32_WINDOW_PACKS.items()):
        got = abs(norm_fD(f, 32))
        status = "OK" if got == want else "FAIL"
        if got != want:
            ok = False
        print(f"  pack q={q}: N={factor_int(got)} expect={factor_int(want)} {status}")
    for q, f in sorted(N32_WINDOW_ATOMS.items()):
        got = abs(norm_fD(f, 32))
        status = "OK" if got == q else "FAIL"
        if got != q:
            ok = False
        print(f"  atom q={q}: N={factor_int(got)} {status}")
    print("VERIFY", "OK" if ok else "FAIL")
    return ok


def verify_closed_forms(n: int, auto: list, fold: list) -> bool:
    """Check every distinct |N| matches a known template Norm."""
    if n != 16:
        print("verify: only n=16 templates implemented")
        return True
    ok = True
    obs_auto = {r["Na"] for r in auto}
    obs_fold = {r["Na"] for r in fold}
    for label, obs, templates in (
        ("auto2", obs_auto, N16_AUTO2),
        ("fold_char0", obs_fold, N16_FOLD),
    ):
        for Na in sorted(obs):
            fD = templates.get(Na)
            if fD is None:
                print(f"  MISSING template {label} |N|={Na}")
                ok = False
                continue
            got = abs(norm_fD(fD, n))
            if got != Na:
                print(f"  MISMATCH {label} |N|={Na} template gives {got}")
                ok = False
        extra = set(templates) - obs
        if extra:
            print(f"  unused templates {label}: {sorted(extra)}")
    print(f"verify n=16: auto2 {len(obs_auto)}/{len(N16_AUTO2)}, "
          f"fold {len(obs_fold)}/{len(N16_FOLD)} — "
          f"{'OK' if ok else 'FAIL'}")
    return ok


def main() -> None:
    if "--verify-n32-window" in sys.argv:
        if not verify_n32_window():
            sys.exit(1)
        return
    args = [a for a in sys.argv[1:] if a not in ("--verify", "--verify-n32-window")]
    verify = "--verify" in sys.argv
    v = int(args[0]) if args else 4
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

    if verify:
        if not verify_closed_forms(n, auto, fold):
            sys.exit(1)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
