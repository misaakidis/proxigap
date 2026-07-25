#!/usr/bin/env python3
r"""n=64 carrying window census — W_auto / W_both ground truth.

Sweeps all primes q≡1 mod 64 in [n²,4n²], classifies carrying collisions,
and reports monoprime automatic / both packages (with equality check).

See notes/c1_automatic_norms.md §3.5.
"""
from __future__ import annotations

import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_census import carrying_pairs, classify_pair  # noqa: E402
from c1_chebotarev_char0_lib import factor_int, fD_of  # noqa: E402
from c1_square_link_verify import m_half  # noqa: E402
from norm_rung_check import norm_fD  # noqa: E402


def verify_forms() -> bool:
    """Closed forms for n=64 W packages (c1_automatic_norms.md §3.5)."""
    n = 64
    forms = [
        ("β 7937", {0: 1, 9: 1, 28: 1}, 7937),
        ("β 14657", {0: 1, 19: 1, 9: -1}, 14657),
        ("β 15809", {0: 1, 11: 1, 8: -1}, 15809),
        ("auto2 7937", {0: 1, 9: 1, 28: 1, 32: -1, 41: -1, 60: -1},
         2**32 * 7937),
        ("auto2 14657", {0: 1, 19: 1, 41: 1, 9: -1, 32: -1, 51: -1},
         2**32 * 14657),
        ("auto2 15809", {0: 1, 11: 1, 40: 1, 8: -1, 32: -1, 43: -1},
         2**32 * 15809),
        ("fold carrying", {0: 1, 11: 1, 27: 1, 3: -1, 32: -1, 51: -1},
         2**24 * 15809),
        ("fold sparse", {0: 1, 1: -2, 8: -1, 16: -1, 24: 1},
         2**24 * 15809),
    ]
    print("=== verify n=64 package closed forms ===")
    ok = True
    for name, f, want in forms:
        got = abs(norm_fD(f, n))
        status = "OK" if got == want else "FAIL"
        if got != want:
            ok = False
        print(f"  {status} {name}: N={factor_int(got)}")
    print("VERIFY", "OK" if ok else "FAIL")
    return ok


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


def odd(N: int) -> int:
    N = abs(N)
    while N % 2 == 0:
        N //= 2
    return N


def v2(N: int) -> int:
    N = abs(N)
    v = 0
    while N % 2 == 0:
        N //= 2
        v += 1
    return v


def main() -> None:
    n = 64
    lo, hi = n * n, 4 * n * n
    window = [q for q in range(lo | 1, hi + 1, 2) if is_prime(q) and q % n == 1]
    print(f"=== n={n} carrying window census ({len(window)} primes) ===")
    t0 = time.time()
    w_auto: dict[int, list] = defaultdict(list)
    w_both: dict[int, list] = defaultdict(list)

    for i, p in enumerate(window):
        pairs = carrying_pairs(n, p)
        by: Counter = Counter()
        samples: dict = {}
        for ms, ms2 in pairs:
            c = classify_pair(ms, ms2, n)
            if c is None:
                continue
            if odd(c["Na"]) != p:
                continue
            a = v2(c["Na"])
            key = (c["kind"], a, c["Na"])
            by[key] += 1
            samples.setdefault(key, fD_of(ms, ms2))
        for (kind, a, Na), cnt in by.items():
            fD = samples[(kind, a, Na)]
            rec = (kind, a, Na, cnt, fD)
            if kind in ("auto2", "fold_char0"):
                w_auto[p].append(rec)
            elif kind == "both":
                eq = m_half(fD, n) == Na
                w_both[p].append(rec + (eq,))
        if (i + 1) % 10 == 0:
            print(f"  [{i+1}/{len(window)}] [{time.time()-t0:.0f}s]", flush=True)

    print(f"\nW_auto primes={len(w_auto)}  W_both primes={len(w_both)} "
          f"[{time.time()-t0:.0f}s]")
    print("\n--- W_auto ---")
    auto_reps = 0
    for p in sorted(w_auto):
        for kind, a, Na, cnt, fD in w_auto[p]:
            auto_reps += cnt
            print(f"  q={p} {kind:10s} v2={a:2d} |N|={factor_int(Na):20s} "
                  f"reps={cnt} fD={fD}")
    print(f"sum carrying reps W_auto={auto_reps}")
    print(f"V_auto2={sorted({a for rs in w_auto.values() for k,a,_,_,_ in rs if k=='auto2'})}")
    print(f"V_fold ={sorted({a for rs in w_auto.values() for k,a,_,_,_ in rs if k=='fold_char0'})}")

    print("\n--- W_both (monoprime) ---")
    both_reps = 0
    for p in sorted(w_both):
        for kind, a, Na, cnt, fD, eq in w_both[p]:
            both_reps += cnt
            print(f"  q={p} v2={a:2d} |N|={factor_int(Na):20s} reps={cnt} "
                  f"eq={eq}")
    print(f"sum carrying reps W_both={both_reps}")
    print(f"W ≥ {auto_reps + both_reps}  W/n ≥ {(auto_reps+both_reps)/n:.1f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    if "--verify-forms" in sys.argv:
        if not verify_forms():
            sys.exit(1)
    else:
        main()
