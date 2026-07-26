#!/usr/bin/env python3
"""The ghost dichotomy: a geometric reductio, and exactly where it fails mod p.

A GHOST is a collision: distinct 3-multisets A != B of mu_n with e_1(A)=e_1(B)
and e_2(A)=e_2(B).

Ghost Dichotomy (characteristic-free, p odd):
  (G1) A and B are DISJOINT.  If they shared an element, deleting it leaves two
       2-multisets with equal e_1,e_2, and a monic quadratic is determined by
       (e_1,e_2), so they would be equal, forcing A = B.
  (G2) A and B are not BOTH antipodal-type {u,-u,s}.  For such a triple
       e_1 = s and e_2 = -u^2, so equal invariants force s=t and v = +-u, i.e.
       B = A.

Characteristic 0 (the reductio closes):
  (G3) sum_{a in A} z^a - sum_{b in B} z^b = 0 is a vanishing sum of SIX
       elements of mu_n (using -1 in mu_n).  For n = 2^v, G1/Lam-Leung forces it
       to split into three ANTIPODAL PAIRS.  Each pair is either
         (i) z^{a_i} = z^{b_j}  -> A meets B, contradicting (G1); or
         (ii) an antipodal pair inside A (and inside B) -> both antipodal-type,
              contradicting (G2).
       Hence NO characteristic-0 ghosts.  This is Proposition D / Thm L, proved
       by circle geometry in five lines.

Where it fails mod p: (G3) is a characteristic-0 theorem.  For n | p-1 the
completely-split case has no weight obstruction, and the number of six-term
vanishing multisets explodes from the antipodal count C(n/2+2,3) to ~n^4.
(G1) and (G2) survive mod p; only the classification dies.

Usage:
  python3 experiments/ghost_dichotomy.py modp
  python3 experiments/ghost_dichotomy.py char0
  python3 experiments/ghost_dichotomy.py failure
"""
from __future__ import annotations

import sys
from collections import defaultdict
from itertools import combinations_with_replacement

from excess_measure_fit import primes_in, subgroup
from obstruction_M_n import add_zeta, reduce_phi


# ---------------------------------------------------------------- mod p (G1,G2)

def ghosts(n: int, p: int):
    """All ghost pairs (A,B) as exponent multisets, at a given prime."""
    mu = [int(x) for x in subgroup(n, p)]
    buckets: dict[tuple[int, int], list[tuple[int, int, int]]] = defaultdict(list)
    for i, j, k in combinations_with_replacement(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        buckets[(e1, e2)].append((i, j, k))
    out = []
    for trips in buckets.values():
        if len(trips) >= 2:
            for A, B in combinations_with_replacement(trips, 2):
                if A != B:
                    out.append((A, B))
    return out


def is_antipodal_type(T, n: int) -> bool:
    """T = {u,-u,s}: some two exponents differ by n/2."""
    a, b, c = T
    h = n // 2
    return (a - b) % n == h or (a - c) % n == h or (b - c) % n == h


def run_modp() -> None:
    print("(G1)/(G2) mod p: disjointness, and not-both-antipodal")
    print(f"{'n':>5} {'p':>7} {'ghosts':>7} {'share elt':>10} {'both anti':>10} {'one anti':>9}")
    for n in (16, 32, 64):
        for p in primes_in(n, 400):
            gs = ghosts(n, p)
            if not gs:
                continue
            share = 0
            both = 0
            one = 0
            for A, B in gs:
                if set(A) & set(B):
                    share += 1
                ia, ib = is_antipodal_type(A, n), is_antipodal_type(B, n)
                if ia and ib:
                    both += 1
                elif ia or ib:
                    one += 1
            print(f"{n:5d} {p:7d} {len(gs):7d} {share:10d} {both:10d} {one:9d}")
            assert share == 0, f"(G1) FAILED at n={n} p={p}"
            assert both == 0, f"(G2) FAILED at n={n} p={p}"
    print("  -> (G1) and (G2) hold on every window prime tested. Both are")
    print("     characteristic-free; only the classification (G3) is char-0.\n")


# ---------------------------------------------------------------- char 0

def is_zero_char0(exps_pos, exps_neg, n: int) -> bool:
    """Is sum z^a - sum z^b = 0 exactly in Z[zeta_n]?"""
    f = add_zeta(exps_pos, n)
    g = add_zeta(exps_neg, n)
    L = max(len(f), len(g))
    d = [(f[i] if i < len(f) else 0) - (g[i] if i < len(g) else 0) for i in range(L)]
    return not any(reduce_phi(d, n))


def antipodal_partition(T6, n: int) -> bool:
    """Can the 6-multiset T6 of exponents be split into 3 antipodal pairs?"""
    h = n // 2
    rest = list(T6)

    def rec(items):
        if not items:
            return True
        a = items[0]
        for idx in range(1, len(items)):
            if (items[idx] - a) % n == h:
                nxt = items[1:idx] + items[idx + 1:]
                if rec(nxt):
                    return True
        return False

    return rec(sorted(rest))


def run_char0(ns=(8, 16, 32)) -> None:
    print("char 0: no ghosts, and every 6-term vanishing sum is antipodal")
    for n in ns:
        # (a) six-term vanishing MULTISETS of mu_n, and their structure
        total = 0
        anti = 0
        for T in combinations_with_replacement(range(n), 6):
            f = reduce_phi(add_zeta(T, n), n)
            if not any(f):
                total += 1
                if antipodal_partition(T, n):
                    anti += 1
        pred = (n // 2 + 2) * (n // 2 + 1) * (n // 2) // 6  # C(n/2+2,3)
        print(
            f"  n={n:3d}: 6-term vanishing multisets = {total:6d}  "
            f"all antipodal? {anti == total}  C(n/2+2,3) = {pred}"
        )
        assert anti == total, f"non-antipodal vanishing sum at n={n}"
        assert total == pred, (total, pred)

        # (b) ONE condition alone (equal e_1) does have ghosts -- and they are
        #     exactly the antipodal-type triples, i.e. case (ii) of the dichotomy.
        one_cond: dict[tuple, list] = defaultdict(list)
        for A in combinations_with_replacement(range(n), 3):
            one_cond[tuple(reduce_phi(add_zeta(A, n), n))].append(A)
        pairs1 = [
            (A, B)
            for g in one_cond.values()
            if len(g) > 1
            for A, B in combinations_with_replacement(g, 2)
            if A != B
        ]
        all_anti = all(
            is_antipodal_type(A, n) and is_antipodal_type(B, n) for A, B in pairs1
        )
        print(
            f"        equal-e_1-only ghosts: {len(pairs1):5d}  "
            f"all antipodal-type? {all_anti}"
        )
        assert all_anti, "an equal-e_1 ghost that is not antipodal-type"

        # (c) BOTH conditions: no char-0 ghosts at all (Proposition D)
        two_cond: dict[tuple, list] = defaultdict(list)
        for A in combinations_with_replacement(range(n), 3):
            k1 = tuple(reduce_phi(add_zeta(A, n), n))
            k2 = tuple(reduce_phi(add_zeta([2 * a for a in A], n), n))
            two_cond[(k1, k2)].append(A)
        ghosts0 = sum(len(g) - 1 for g in two_cond.values() if len(g) > 1)
        print(f"        char-0 ghosts (both conditions): {ghosts0}")
        assert ghosts0 == 0, "a char-0 ghost would contradict Proposition D"
    print("  -> the reductio closes in char 0: antipodal classification + (G1),(G2).")
    print("     Note the two conditions are BOTH needed: e_1 alone leaves exactly")
    print("     the antipodal ghosts, and e_2 removes them (e_2 = -u^2).\n")


# ---------------------------------------------------------------- the failure

def run_failure() -> None:
    """Quantify the collapse of (G3) mod p."""
    print("the failure of (G3): six-term vanishing multisets, char 0 vs mod p")
    print(
        f"{'n':>5} {'p':>7} {'condensate':>11} {'mod p':>8} "
        f"{'gas=M/p':>9} {'cond+gas':>9}"
    )
    for n in (16, 32):
        cond = (n // 2 + 2) * (n // 2 + 1) * (n // 2) // 6  # C(n/2+2,3)
        M = 1
        for t in range(6):
            M = M * (n + 5 - t) // (t + 1)  # C(n+5,6) six-multisets
        for p in primes_in(n, 2):
            mu = [int(x) for x in subgroup(n, p)]
            cnt = 0
            for T in combinations_with_replacement(range(n), 6):
                if sum(mu[t] for t in T) % p == 0:
                    cnt += 1
            print(
                f"{n:5d} {p:7d} {cond:11d} {cnt:8d} {M/p:9.0f} {cond + M/p:9.0f}"
            )
    print(
        "  -> mod p the count is (antipodal CONDENSATE, O(n^3)) + (accidental GAS,\n"
        "     ~C(n+5,6)/p = O(n^4)).  In char 0 only the condensate exists and the\n"
        "     classification is exhaustive; mod p the gas dominates, which is exactly\n"
        "     where the reductio loses its finiteness -- hence 'collisions are\n"
        "     accidental'.\n"
    )


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    if which in ("all", "modp"):
        run_modp()
    if which in ("all", "char0"):
        run_char0()
    if which in ("all", "failure"):
        run_failure()


if __name__ == "__main__":
    main()
