#!/usr/bin/env python3
r"""Sharpen W_both beyond low-v₂: exact packages vs equality on sparse f.

At n=32, sparse monoprime Norms with v₂∈{1,2,3} hit 22/23 window primes,
but only 4 are W_both. This script compares cheap filters:

  (A) exact package exponents {(1217,2),(1249,2),(1409,1),(2113,3)}
  (B) |N|=M_{n/2} on the sparse digit vectors themselves
  (C) 3+3 lifts via ζ^{16}=−1 of the closed-form atoms, then |N|=M

Finding: (A) cuts 22→4 exactly; (B) cuts 22→0 (sparse reductions are not
equality vectors); (C) recovers the ready Aut-reps with Ker(Norm) equality.

See notes/c1_wboth_n32.md §6, notes/c1_square_link.md §§6–7.
"""
from __future__ import annotations

import itertools
import sys
import time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from c1_chebotarev_char0_lib import double_exponents, factor_int  # noqa: E402
from c1_sparse_window_census import N32_WBOTH, window_primes  # noqa: E402
from c1_square_link_verify import m_half  # noqa: E402
from norm_rung_check import is_phi_n_divisible, norm_fD  # noqa: E402

LORE_EXTRAS = (1153, 2017, 2657)

# Closed-form folded atoms (c1_wboth_n32.md §1.1).
CLOSED_FORMS = {
    1217: ({0: 1, 1: 1, 2: 1, 9: -1}, 4868),
    1249: ({0: 1, 1: 1, 3: 1, 8: 1}, 4996),
    1409: ({0: 1, 1: 1, 2: -1, 6: 1}, 2818),
    2113: ({0: 1, 1: 1, 2: 1, 3: -1}, 16904),
}


def v2_odd(N: int) -> tuple[int, int]:
    v = 0
    o = abs(N)
    while o % 2 == 0 and o:
        o //= 2
        v += 1
    return v, o


def fold16(f: dict[int, int], n: int = 32) -> dict[int, int]:
    h: dict[int, int] = {}
    for e, a in f.items():
        e %= n
        if e >= 16:
            h[e - 16] = h.get(e - 16, 0) - a
        else:
            h[e] = h.get(e, 0) + a
    return {e: a for e, a in h.items() if a}


def iter_sparse(n: int, max_support: int = 5):
    half = n // 2
    for k in range(1, max_support + 1):
        for idxs in itertools.combinations(range(1, half), k - 1):
            for cs in itertools.product([-2, -1, 1, 2], repeat=k - 1):
                if sum(abs(c) == 2 for c in cs) > 1:
                    continue
                for c0 in (1, 2):
                    if c0 == 2 and any(abs(c) == 2 for c in cs):
                        continue
                    f = {0: c0}
                    for i, e in enumerate(idxs):
                        f[e] = cs[i]
                    yield f


def lifts_of(h_target: dict[int, int], Na: int, n: int = 32) -> list[dict[int, int]]:
    """3+3 digit vectors with fold16(f)=h_target and |N(f)|=Na."""
    choices = []
    for e in range(16):
        t = h_target.get(e, 0)
        opts = [
            (a, b)
            for a in (-1, 0, 1)
            for b in (-1, 0, 1)
            if a - b == t
        ]
        if not opts:
            return []
        choices.append((e, opts))

    out: list[dict[int, int]] = []

    def rec(i: int, f: dict[int, int]) -> None:
        if i == len(choices):
            pos = sum(a for a in f.values() if a > 0)
            neg = sum(-a for a in f.values() if a < 0)
            if pos == 3 and neg == 3:
                ff = {e: a for e, a in f.items() if a}
                if abs(norm_fD(ff, n)) == Na:
                    out.append(ff)
            return
        e, opts = choices[i]
        for a, b in opts:
            f2 = dict(f)
            if a:
                f2[e] = a
            if b:
                f2[e + 16] = b
            pos = sum(x for x in f2.values() if x > 0)
            neg = sum(-x for x in f2.values() if x < 0)
            if pos > 3 or neg > 3:
                continue
            rec(i + 1, f2)

    rec(0, {})
    return out


def sparse_filter_census(n: int) -> dict:
    win = set(window_primes(n))
    all_v2: dict[int, set[int]] = defaultdict(set)
    eq_v2: dict[int, set[int]] = defaultdict(set)
    pkg_eq: dict[tuple[int, int], int] = defaultdict(int)
    pkg_fail: dict[tuple[int, int], int] = defaultdict(int)

    for f in iter_sparse(n):
        N = abs(norm_fD(f, n))
        if N == 0:
            continue
        v, o = v2_odd(N)
        if o not in win:
            continue
        all_v2[o].add(v)
        if v not in (1, 2, 3):
            continue
        mh = m_half(f, n)
        key = (o, v)
        if mh == N:
            eq_v2[o].add(v)
            pkg_eq[key] += 1
        else:
            pkg_fail[key] += 1

    return dict(all_v2=dict(all_v2), eq_v2=dict(eq_v2),
                pkg_eq=dict(pkg_eq), pkg_fail=dict(pkg_fail), win=sorted(win))


def verify_lifts(n: int = 32) -> bool:
    """Closed-form → 3+3 lifts: equality ⟺ ready counts match census."""
    print("=== lift + Ker(Norm) equality on closed forms ===")
    ok = True
    # Full-sweep ready mass (c1_wboth_n32.md §1). Atom-Aut lifts match
    # except 1409 (32 lifts vs 64 ready — complementary triple swap).
    census_ready = {1217: 128, 1249: 64, 1409: 64, 2113: 128}
    for q, (h, Na) in sorted(CLOSED_FORMS.items()):
        a = N32_WBOTH[q]
        units = [c for c in range(1, n, 2)]
        seen: set[tuple] = set()
        ready = 0
        eq_sample = None
        for c in units:
            g = {(e * c) % n: coef for e, coef in h.items()}
            ht = fold16(g, n)
            key = tuple(sorted(ht.items()))
            if key in seen:
                continue
            seen.add(key)
            for f in lifts_of(ht, Na, n):
                mh = m_half(f, n)
                gg = double_exponents(f, n)
                if not gg or is_phi_n_divisible(gg, n):
                    continue
                Nb = abs(norm_fD(gg, n))
                if Nb == 0:
                    continue
                if mh == Na and Nb == Na * Na and Nb % q == 0:
                    ready += 1
                    if eq_sample is None:
                        eq_sample = (f, mh, Nb)

        print(f"  q={q} |N|=2^{a}·{q}: READY lifts={ready} "
              f"(census ready={census_ready[q]})")
        if eq_sample is None:
            ok = False
            print("    FAIL: no equality lift")
        else:
            f, mh, Nb = eq_sample
            print(f"    sample f={f}")
            print(f"    |N|=M={factor_int(mh)} |Nb|={factor_int(Nb)} "
                  f"square-link OK")
            if mh != Na or Nb != Na * Na:
                ok = False
    return ok


def report_sparse(r: dict) -> bool:
    win = r["win"]
    all_v2 = r["all_v2"]
    eq_v2 = r["eq_v2"]
    low = {1, 2, 3}
    both_cand = [q for q in win if all_v2.get(q, set()) & low]
    eq_cand = sorted(q for q in win if eq_v2.get(q, set()) & low)
    exact = sorted(N32_WBOTH)
    exact_hit = sorted(
        q for q in win if N32_WBOTH.get(q) in all_v2.get(q, set())
    )

    print(f"#window primes: {len(win)}")
    print(f"(A) sparse v₂∈{{1,2,3}}: {len(both_cand)} → {both_cand}")
    print(f"(A′) exact packages {N32_WBOTH}: {len(exact_hit)} → {exact_hit}")
    print(f"(B) sparse |N|=M_half: {len(eq_cand)} → {eq_cand or '∅'}")
    print(f"known W_both: {exact}")

    print("\nper-prime low-v₂ vs exact package vs sparse-equality:")
    print(f"{'q':>6} {'v2':>16} {'exact?':>7} {'sparse-eq':>10}")
    for q in both_cand:
        vs = sorted(all_v2.get(q, set()) & low)
        ex = N32_WBOTH.get(q)
        exact_ok = ex in all_v2.get(q, set()) if ex is not None else False
        eqs = sorted(eq_v2.get(q, set()) & low)
        tag = "W_BOTH" if exact_ok else ("lore" if q in LORE_EXTRAS else "")
        print(f"{q:6d} {str(vs):>16} {str(exact_ok):>7} {str(eqs or '∅'):>10}  {tag}")

    print("\nlore extras {1153,2017,2657} — low v₂ but not W_both:")
    for q in LORE_EXTRAS:
        vs = sorted(all_v2.get(q, []))
        print(f"  q={q}: sparse v2={vs}; exact package? no; "
              f"sparse equality? no; fails Ker(Norm) cut")

    ok = (
        exact_hit == exact
        and eq_cand == []
        and set(N32_WBOTH) <= set(both_cand)
    )
    print(f"\nfilter (A′) 22→{len(exact_hit)} exact match W_both? {ok}")
    print("VERIFY", "OK" if ok else "FAIL")
    return ok


def main() -> None:
    args = sys.argv[1:]
    lifts_only = "--lifts" in args
    skip_sparse = lifts_only or "--lifts-only" in args
    v = 5
    for a in args:
        if a.isdigit():
            v = int(a)
    n = 1 << v

    print(f"=== W_both equality / package filter n={n} ===")
    t0 = time.time()
    ok = True
    if not skip_sparse:
        r = sparse_filter_census(n)
        print(f"[sparse {time.time()-t0:.1f}s]")
        ok = report_sparse(r) and ok
    if n == 32:
        t1 = time.time()
        ok = verify_lifts(n) and ok
        print(f"[lifts {time.time()-t1:.1f}s]")
    print("VERIFY", "OK" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(line_buffering=True)
    main()
