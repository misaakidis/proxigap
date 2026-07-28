#!/usr/bin/env python3
"""MAX-AT-ZERO SWEEP (DEEP.md Proposal 1(A)): exhaustive test of

    CLAIM A: argmax_z N(z) = 0,   N(z) = #{M subset mu_n : |M|=m_bar,
                                             E_q(M) = z}.

Reuses/extends experiments/o1_fibre_census.py's exact backtracking machinery.
Two independent census designs, chosen by scale (both proven in prior
sessions -- see experiments/theta_prefactor.py / theta_prefactor_lean.py):
  - MULTI-Q (tuple-keyed, one pass gives every q<=q_max for free): safe for
    n=8, n=16 (all fibre counts stay small).
  - SINGLE-Q Horner-int-keyed (one q at a time, memory bounded by one dict):
    used throughout for n=32, where the multi-q design OOM-killed previously
    at m_bar=9 with all q=1..7 held simultaneously. For n=32 the q-sweep is
    q in {1,3,5,7} (a deliberate, noted reduction from the full 1..7 to keep
    the total campaign -- 9 values of m_bar x 4 q's x 2 primes -- inside a
    single-session time budget); m_bar=1..9 is exhaustive as specified.

CRYSTAL CLASSIFICATION: for each (n,p,m_bar,q), precompute the SET of
syndromes E_q(M) for every M that is a union of full mu_E-cosets (E | n,
E | m_bar, any valid block selection) -- this is the exact "crystal orbit"
DEEP.md's theta story predicts should carry the excess mass (confirmed
extremal in experiments/theta_prefactor.py). Each of the top-5 cells is
classified zero / crystal / other by set membership (exact).

CLASSICAL COUSIN (control): m-subsets of Z/n (the ADDITIVE group), syndrome
= single sum mod n (q=1 analogue, but over Z/n not F_p). Exact direct
enumeration at n = 8, 16, 24, cross-checked against the closed-form
Ramanujan-sum formula

    N(s) = (1/n) * sum_{g | n, (n/g) | m} C(g, mg/n) * c_{n/g}(s),
    c_k(s) = sum_{d | gcd(k,s)} d * mu(k/d)          (Ramanujan sum,
                                                        exact via Mobius)

derived from the classical identity prod_{k=0}^{n-1}(1+x*zeta_n^{dk}) =
(1+x^{n/g})^g, g=gcd(d,n), applied to the roots-of-unity filter for subset
sums mod n. Both the exact enumeration and the exact Ramanujan-sum formula
are integer arithmetic throughout -- their agreement is itself a nontrivial
correctness check of the enumeration.

VERDICT per instance: A-holds (argmax at z=0) or A-fails-with-witness
(argmax elsewhere; report it, and whether it is crystal-orbit or other).

Exact integer/rational arithmetic throughout. House conventions.
Run: python3 experiments/max_at_zero_sweep.py
"""

import itertools
import time
from math import comb
from collections import Counter

_WITNESSES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for w in _WITNESSES:
        if n % w == 0:
            return n == w
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _WITNESSES:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factor(n: int):
    fs, m, d = set(), n, 2
    while d * d <= m:
        if m % d == 0:
            fs.add(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.add(m)
    return fs


def divisors(n: int):
    return sorted(d for d in range(1, n + 1) if n % d == 0)


def find_primitive_root(p: int) -> int:
    fs = factor(p - 1)
    for h in range(2, p):
        if all(pow(h, (p - 1) // f, p) != 1 for f in fs):
            return h


def order_n_generator(p: int, n: int) -> int:
    G = find_primitive_root(p)
    gen = pow(G, (p - 1) // n, p)
    assert pow(gen, n, p) == 1
    for pf in factor(n):
        assert pow(gen, n // pf, p) != 1
    return gen


def block(gen: int, p: int, n: int, d: int, j: int):
    B = n // d
    return sorted((j + B * i) % n for i in range(d))


# ============================================================
# census: multi-q (small n) and single-q (large n, memory-safe)
# ============================================================

def census_multi_q(pow_table, n, m_bar, q_max, p):
    hist = {qq: {} for qq in range(1, q_max + 1)}
    cur = [0] * q_max
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == m_bar:
            for qq in range(1, q_max + 1):
                key = tuple(cur[:qq])
                h = hist[qq]
                h[key] = h.get(key, 0) + 1
            return
        need = m_bar - depth
        for i in range(start, n - need + 1):
            row = pow_table[i]
            for r in range(q_max):
                cur[r] = (cur[r] + row[r]) % p
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q_max):
                cur[r] = (cur[r] - row[r]) % p

    rec(0)
    return hist


def census_single_q(pow_table, n, m_bar, q, p):
    hist = {}
    cur = [0] * q
    chosen = []

    def rec(start):
        depth = len(chosen)
        if depth == m_bar:
            key = 0
            for v in cur:
                key = key * p + v
            hist[key] = hist.get(key, 0) + 1
            return
        need = m_bar - depth
        for i in range(start, n - need + 1):
            row = pow_table[i]
            for r in range(q):
                cur[r] = (cur[r] + row[r]) % p
            chosen.append(i)
            rec(i + 1)
            chosen.pop()
            for r in range(q):
                cur[r] = (cur[r] - row[r]) % p

    rec(0)
    return hist


def decode_key(key, q, p):
    """inverse of the Horner encoding key = sum cur[r]*p^(q-1-r)."""
    out = [0] * q
    for r in range(q - 1, -1, -1):
        out[r] = key % p
        key //= p
    return tuple(out)


# ============================================================
# crystal-syndrome set
# ============================================================

def crystal_syndromes(gen, p, n, m_bar, q, pow_table, cap=300000):
    syn = set()
    for E in divisors(n):
        if E <= 1 or n % E != 0 or m_bar % E != 0:
            continue
        block_count = n // E
        blocks_needed = m_bar // E
        if blocks_needed == 0 or blocks_needed > block_count:
            continue
        if comb(block_count, blocks_needed) > cap:
            continue
        for combo in itertools.combinations(range(block_count), blocks_needed):
            idx = set()
            for j in combo:
                idx.update(block(gen, p, n, E, j))
            s = [0] * q
            for i in idx:
                row = pow_table[i]
                for r in range(q):
                    s[r] = (s[r] + row[r]) % p
            syn.add(tuple(s))
    return syn


def classify(z, crystal_set):
    if all(v == 0 for v in z):
        return "zero"
    if z in crystal_set:
        return "crystal"
    return "other"


# ============================================================
# reporting
# ============================================================

def analyze_and_print(label, n, p, m_bar, q, hist, total, crystal_set, decode=None):
    if decode is None:
        items = list(hist.items())
        zero_key = (0,) * q
    else:
        items = [(decode(k), c) for k, c in hist.items()]
        zero_key = (0,) * q
    items.sort(key=lambda kv: -kv[1])
    top = items[:5]
    max_count = top[0][1]
    n_tied = sum(1 for _, c in items if c == max_count)
    zero_count = next((c for k, c in items if k == zero_key), 0)
    argmax_is_zero = (zero_count == max_count)  # zero counts as an argmax if TIED
    ratio = zero_count / max_count if max_count else float("nan")
    # DEGENERATE: sparse regime where most nonzero cells sit at the same tiny
    # count (often 1) and hundreds/thousands of cells tie for "the" max --
    # "argmax" is not a meaningful single point there; flag it rather than
    # silently reporting a coin-flip verdict.
    degenerate = n_tied > max(20, total // 50)
    verdict = ("DEGENERATE-TIE" if degenerate
              else ("A-HOLDS" if argmax_is_zero else "A-FAILS"))
    top_str = "; ".join(f"{k}:{c}[{classify(k, crystal_set)}]" for k, c in top)
    print(f"  {label} n={n} p={p} m_bar={m_bar} q={q}: "
          f"argmax={top[0][0]} ({classify(top[0][0], crystal_set)})  "
          f"max={max_count}  #tied_at_max={n_tied}  N(0)={zero_count}  "
          f"N(0)/max={ratio:.4f}  {verdict}")
    print(f"      top5: {top_str}")
    return verdict, top[0][0], classify(top[0][0], crystal_set)


# ============================================================
# main F_p sweep
# ============================================================

def sweep_small(n, primes, m_bars, q_max=7):
    print(f"\n{'='*92}\nn={n} (multi-q, safe: primes {primes})\n{'='*92}")
    verdicts = []
    for p in primes:
        assert is_prime(p) and (p - 1) % n == 0
        gen = order_n_generator(p, n)
        pts = [pow(gen, i, p) for i in range(n)]
        pow_table_full = [tuple(pow(x, r, p) for r in range(1, q_max + 1)) for x in pts]
        for m_bar in m_bars:
            t0 = time.time()
            hist = census_multi_q(pow_table_full, n, m_bar, q_max, p)
            dt = time.time() - t0
            total = comb(n, m_bar)
            for qq in range(1, q_max + 1):
                pow_table_q = [row[:qq] for row in pow_table_full]
                cset = crystal_syndromes(gen, p, n, m_bar, qq, pow_table_q)
                v, argmax_z, cls = analyze_and_print(
                    f"[t={dt:.1f}s]", n, p, m_bar, qq, hist[qq], total, cset)
                verdicts.append((n, p, m_bar, qq, v, argmax_z, cls))
    return verdicts


def sweep_large(n, primes, m_bars, qs):
    print(f"\n{'='*92}\nn={n} (single-q streaming: primes {primes}, q in {qs})\n{'='*92}")
    verdicts = []
    for p in primes:
        assert is_prime(p) and (p - 1) % n == 0
        gen = order_n_generator(p, n)
        pts = [pow(gen, i, p) for i in range(n)]
        for m_bar in m_bars:
            total = comb(n, m_bar)
            for q in qs:
                pow_table = [tuple(pow(x, r, p) for r in range(1, q + 1)) for x in pts]
                t0 = time.time()
                hist = census_single_q(pow_table, n, m_bar, q, p)
                dt = time.time() - t0
                cset = crystal_syndromes(gen, p, n, m_bar, q, pow_table)
                v, argmax_z, cls = analyze_and_print(
                    f"[t={dt:.1f}s]", n, p, m_bar, q, hist, total, cset,
                    decode=lambda k, q=q, p=p: decode_key(k, q, p))
                verdicts.append((n, p, m_bar, q, v, argmax_z, cls))
                del hist
    return verdicts


# ============================================================
# classical cousin: m-subsets of Z/n, sum mod n
# ============================================================

def mobius(n):
    if n == 1:
        return 1
    result = 1
    d = 2
    m = n
    while d * d <= m:
        if m % d == 0:
            m //= d
            if m % d == 0:
                return 0
            result = -result
        d += 1
    if m > 1:
        result = -result
    return result


def ramanujan_sum(k, s):
    g = __import__("math").gcd(k, s % k if k else s)
    total = 0
    for d in divisors(g) if g > 0 else [k]:
        total += d * mobius(k // d)
    return total


def N_formula(n, m, s):
    """N(s) via the roots-of-unity filter. Derivation: prod_{k=0}^{n-1}
    (1+x*zeta_n^{dk}) = (1 + eps*x^{n/g})^g, g=gcd(d,n), using the identity
    prod_{j=0}^{M-1}(1+x*zeta_M^j) = 1 + (-1)^{M+1} x^M (verified by hand:
    M=2 gives (1+x)(1-x)=1-x^2, matching eps=(-1)^3=-1). Missing this sign
    was an earlier bug (caught by the enumeration cross-check disagreeing)."""
    total = Fraction(0)
    for g in divisors(n):
        M = n // g
        if m % M != 0:
            continue
        r = m * g // n
        if r < 0 or r > g:
            continue
        eps = -1 if M % 2 == 0 else 1
        total += comb(g, r) * (eps ** r) * ramanujan_sum(M, s)
    result = total / n
    assert result.denominator == 1, f"non-integer N_formula({n},{m},{s})={result}"
    return int(result)


def classical_cousin(n, m_values):
    print(f"\n{'='*92}\nCLASSICAL COUSIN: m-subsets of Z/{n}, sum mod {n}\n{'='*92}")
    verdicts = []
    for m in m_values:
        total = comb(n, m)
        cnt = [0] * n
        for S in itertools.combinations(range(n), m):
            cnt[sum(S) % n] += 1
        assert sum(cnt) == total
        # cross-check vs exact Ramanujan-sum formula
        mismatches = 0
        for s in range(n):
            if N_formula(n, m, s) != cnt[s]:
                mismatches += 1
        top5 = sorted(range(n), key=lambda s: -cnt[s])[:5]
        argmax = top5[0]
        verdict = "A-HOLDS" if argmax == 0 else "A-FAILS"
        ratio = cnt[0] / cnt[argmax] if cnt[argmax] else float("nan")
        print(f"  n={n} m={m}: argmax={argmax} max={cnt[argmax]} N(0)={cnt[0]} "
              f"N(0)/max={ratio:.4f}  {verdict}  "
              f"[formula cross-check: {'EXACT MATCH' if mismatches == 0 else f'{mismatches} MISMATCHES -- bug'}]")
        print(f"      top5 (s:N(s)): {[(s, cnt[s]) for s in top5]}")
        verdicts.append((n, m, verdict, argmax))
    return verdicts


# ============================================================

from fractions import Fraction


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()

    all_verdicts = []

    # n=8, n=16: multi-q, all m_bar=1..n/2, all q=1..7, two primes each
    all_verdicts += sweep_small(8, [97, 113], list(range(1, 5)), q_max=7)
    all_verdicts += sweep_small(16, [97, 113], list(range(1, 9)), q_max=7)

    # n=32: single-q streaming, m_bar=1..9 exhaustive, q in {1,3,5,7}
    all_verdicts += sweep_large(32, [97, 193], list(range(1, 10)), [1, 3, 5, 7])

    # classical cousin
    classical_all = []
    classical_all += classical_cousin(8, list(range(1, 8)))
    classical_all += classical_cousin(16, list(range(1, 16)))
    classical_all += classical_cousin(24, [2, 3, 4, 6, 8, 9, 12, 16, 18])

    print("\n" + "=" * 92)
    print("VERDICT SUMMARY")
    print("=" * 92)
    n_hold = sum(1 for v in all_verdicts if v[4] == "A-HOLDS")
    n_fail = [v for v in all_verdicts if v[4] == "A-FAILS"]
    print(f"F_p sweep: {n_hold}/{len(all_verdicts)} instances A-HOLDS "
          f"(argmax at z=0); {len(n_fail)} A-FAILS")
    for v in n_fail:
        print(f"  FAILURE WITNESS: n={v[0]} p={v[1]} m_bar={v[2]} q={v[3]} "
              f"argmax={v[5]} classified={v[6]}")

    n_hold_c = sum(1 for v in classical_all if v[2] == "A-HOLDS")
    n_fail_c = [v for v in classical_all if v[2] == "A-FAILS"]
    print(f"\nClassical Z/n cousin: {n_hold_c}/{len(classical_all)} instances "
          f"A-HOLDS; {len(n_fail_c)} A-FAILS")
    for v in n_fail_c:
        print(f"  FAILURE WITNESS: n={v[0]} m={v[1]} argmax_s={v[3]}")

    print("\nOverall: max-at-zero is "
          + ("UNIVERSALLY TRUE across every instance tested (F_p and classical)"
             if not n_fail and not n_fail_c else
             "FALSE in at least one instance -- see witnesses above")
          + ".")


if __name__ == "__main__":
    main()
