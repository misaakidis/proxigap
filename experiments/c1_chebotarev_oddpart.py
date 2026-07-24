#!/usr/bin/env python3
r"""Chebotarev §1c: law of odd_part(N(α)) over Aut-reps of 3+3 digit vectors.

For each Aut-orbit rep of a pair of distinct exponent 3-multisets:
  N = |Norm(f_D)|,  odd = N / 2^{v_2(N)}
Classify fold (auto2 / fold_char0 / both / skip if Φ|f).
Report:
  (1) distribution of log odd, ω(odd), monoprime rate
  (2) fraction with odd prime ≡1 (mod n), and in Conj window [n²,4n²]
  (3) predicted vs measured Exc: for each window prime p, sum orbit-mass
      of types with p | odd(N)

See notes/c1_chebotarev_exc.md §7.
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

from excess_measure_fit import R3_excess, isp  # noqa: E402
from excess_variance import primes_spread  # noqa: E402
from norm_rung_check import is_phi_n_divisible, norm_fD  # noqa: E402

from c1_chebotarev_char0_lib import (  # noqa: E402
    double_exponents,
    fD_of,
    factor_int,
    orbit_rep_pair,
    units,
)


def odd_part(m: int) -> int:
    m = abs(m)
    while m % 2 == 0 and m:
        m //= 2
    return m


def is_prime_odd(m: int) -> bool:
    if m < 3 or m % 2 == 0:
        return False
    return isp(m)


def omega_odd(m: int) -> int:
    m = odd_part(m)
    if m <= 1:
        return 0
    w = 0
    d = 3
    while d * d <= m:
        if m % d == 0:
            w += 1
            while m % d == 0:
                m //= d
        d += 2
    if m > 1:
        w += 1
    return w


def iter_orbit_reps(n: int):
    triples = list(itertools.combinations_with_replacement(range(n), 3))
    seen: set[frozenset] = set()
    for i, ms in enumerate(triples):
        for ms2 in triples[i + 1 :]:
            rep = orbit_rep_pair(ms, ms2, n)
            if rep in seen:
                continue
            a, b = sorted(rep)
            seen.add(rep)
            yield a, b


def classify(ms, ms2, n: int) -> dict | None:
    f = fD_of(ms, ms2)
    if is_phi_n_divisible(f, n):
        return None
    Na = norm_fD(f, n)
    if Na == 0:
        return None
    g = double_exponents(f, n)
    if not g:
        kind = "auto2"
        Nb = 0
    elif is_phi_n_divisible(g, n):
        kind = "fold_char0"
        Nb = 0
    else:
        Nb = norm_fD(g, n)
        if Nb == 0:
            kind = "fold_char0"
        else:
            kind = "both"
    # Aut-orbit size of unordered pair under (Z/n)*
    orb = set()
    for c in units(n):
        a = tuple(sorted((c * x) % n for x in ms))
        b = tuple(sorted((c * x) % n for x in ms2))
        orb.add(frozenset((a, b)))
    return dict(
        Na=abs(Na), Nb=abs(Nb), kind=kind, odd=odd_part(Na),
        odd_b=odd_part(Nb) if Nb else 1,
        orb=len(orb), ms=ms, ms2=ms2,
    )


def fires_at_odd(r: dict) -> bool:
    """True if odd_part(Nα) alone guarantees the quadratic condition.

    auto2 / fold_char0: second power sum is automatic in every char.
    both: need also odd_part(Nβ) sharing that prime (here: odd | odd_b or odd_b==1
    with Nb=0 already excluded). Conservative: require odd | Nb (i.e. odd | odd_b
    after stripping 2 from Nb — equivalent to odd | Nb since odd is odd).
    """
    if r["kind"] in ("auto2", "fold_char0"):
        return True
    o = int(r["odd"])
    if o <= 1:
        return False
    return int(r["Nb"]) % o == 0


def main() -> None:
    v = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    max_reps = int(sys.argv[2]) if len(sys.argv) > 2 else 0  # 0 = all
    mode = sys.argv[3] if len(sys.argv) > 3 else "lex"  # lex | random
    n = 1 << v
    print(f"=== odd_part law n={n}=2^{v} max_reps={max_reps or 'all'} mode={mode} ===")
    t0 = time.time()

    rows = []
    if mode == "random":
        import random
        rng = random.Random(0)
        triples = list(itertools.combinations_with_replacement(range(n), 3))
        seen: set[frozenset] = set()
        target = max_reps or 20000
        while len(rows) < target:
            i, j = rng.sample(range(len(triples)), 2)
            ms, ms2 = triples[i], triples[j]
            rep = orbit_rep_pair(ms, ms2, n)
            if rep in seen:
                continue
            seen.add(rep)
            a, b = sorted(rep)
            c = classify(a, b, n)
            if c is None:
                continue
            rows.append(c)
            if len(rows) % 5000 == 0:
                print(f"  … {len(rows)} types ({time.time()-t0:.0f}s)", flush=True)
    else:
        for ms, ms2 in iter_orbit_reps(n):
            c = classify(ms, ms2, n)
            if c is None:
                continue
            rows.append(c)
            if max_reps and len(rows) >= max_reps:
                break
            if len(rows) % 5000 == 0:
                print(f"  … {len(rows)} types ({time.time()-t0:.0f}s)", flush=True)

    print(f"excess-capable Aut-reps: {len(rows)} [{time.time()-t0:.1f}s]")
    by_kind = Counter(r["kind"] for r in rows)
    print(f"  by kind: {dict(by_kind)}")

    odds = np.array([r["odd"] for r in rows], dtype=object)
    # stats on log2(odd)
    logs = np.array([math.log2(int(o)) if int(o) > 1 else 0.0 for o in odds])
    print(f"\nlog2(odd): mean={logs.mean():.2f} med={np.median(logs):.2f} "
          f"p90={np.percentile(logs,90):.2f} max={logs.max():.2f}")

    omegas = [omega_odd(int(o)) for o in odds]
    print(f"ω(odd): {dict(Counter(omegas))}")

    mono = sum(1 for o in odds if is_prime_odd(int(o)))
    print(f"monoprime odd (ω=1 and prime): {mono}/{len(rows)} "
          f"({100*mono/len(rows):.1f}%)")

    # --- fold-correct firing at a prime p ---
    def type_fires_at(r: dict, p: int) -> bool:
        if int(r["Na"]) % p != 0:
            return False
        if r["kind"] in ("auto2", "fold_char0"):
            return True
        return int(r["Nb"]) % p == 0

    lo, hi = n * n, 4 * n * n
    # carrying-ready monoprime (structural subclass)
    ready = [r for r in rows if is_prime_odd(int(r["odd"])) and fires_at_odd(r)]
    print(f"\ncarrying-ready monoprime (odd prime + fold OK): {len(ready)}/"
          f"{len(rows)} ({100*len(ready)/len(rows):.2f}%)")
    print(f"  by kind: {dict(Counter(r['kind'] for r in ready))}")
    in_win_mono = [r for r in ready if lo <= int(r["odd"]) <= hi]
    print(f"  of which odd in [{lo},{hi}]: {len(in_win_mono)}")

    win_summary: dict[tuple, int] = Counter()
    for r in in_win_mono:
        win_summary[(int(r["odd"]), r["kind"], int(r["Na"]))] += 1
    print("\n  window monoprime carrying-ready (odd, kind, |N| → #reps):")
    for (o, kind, Na), cnt in sorted(win_summary.items()):
        print(f"    p={o} kind={kind} |N|={Na}={factor_int(Na)}  reps={cnt}")

    # full prediction: any type with p|Na and fold OK (covers multi-odd like 97·2017)
    ps, avail = primes_spread(n, 10**9)
    print(f"\n--- predicted vs measured Exc (full window {len(ps)}/{avail}) ---")
    print(f"{'p':>6} {'Exc':>8} {'Exc/n':>7} {'#types':>7} {'orb_sum':>8} "
          f"{'hit?':>5}")
    false_pos = false_neg = true_pos = true_neg = 0
    for p in ps:
        e = R3_excess(n, p)
        firing = [r for r in rows if type_fires_at(r, p)]
        nfire = len(firing)
        pr = sum(r["orb"] for r in firing)
        hit_pred = nfire > 0
        hit_act = e > 0
        if hit_pred and hit_act:
            true_pos += 1
        elif hit_pred and not hit_act:
            false_pos += 1
        elif (not hit_pred) and hit_act:
            false_neg += 1
        else:
            true_neg += 1
        if hit_pred or hit_act:
            print(f"{p:6d} {e:8d} {e/n:7.1f} {nfire:7d} {pr:8d} "
                  f"{'Y' if hit_act else 'n':>5}")
    print(f"\nconfusion (pred=∃ type with p|Nα ∧ fold OK): "
          f"TP={true_pos} FP={false_pos} FN={false_neg} TN={true_neg}")

    print(f"\nannealed: P(carrying-ready monoprime odd in window)="
          f"{len(in_win_mono)/len(rows):.4e}")
    print(f"  mean orb all={np.mean([r['orb'] for r in rows]):.1f}  "
          f"ready={np.mean([r['orb'] for r in ready]) if ready else 0:.1f}")

    if ready:
        locs = np.array([int(r["odd"]) / (n * n) for r in ready], float)
        print(f"\ncarrying-ready odd/n²: mean={locs.mean():.2f} "
              f"med={np.median(locs):.2f} "
              f"frac_<1={np.mean(locs<1):.3f} "
              f"frac_[1,4]={np.mean((locs>=1)&(locs<=4)):.3f} "
              f"frac_>4={np.mean(locs>4):.3f}")

    mono_rows = [r for r in rows if is_prime_odd(int(r["odd"]))]
    if mono_rows:
        locs = np.array([int(r["odd"]) / (n * n) for r in mono_rows], float)
        print(f"all-monoprime odd/n² (no fold filter): "
              f"frac_[1,4]={np.mean((locs>=1)&(locs<=4)):.3f} "
              f"count={len(mono_rows)}")

    # kind split among types that actually fire somewhere in window
    actual_fire_kinds = Counter()
    for p in ps:
        if R3_excess(n, p) == 0:
            continue
        for r in rows:
            if type_fires_at(r, p):
                actual_fire_kinds[r["kind"]] += 1
    print(f"\nkinds among (type,p) fire events in window: {dict(actual_fire_kinds)}")

    print(f"\nelapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
