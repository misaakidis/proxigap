#!/usr/bin/env python3
"""max_j T_j — the within-class Aut-orbit count, over full prime windows.

Background. v_2(delta) with delta = sum(beta) - sum(alpha) mod n is an
Aut-INVARIANT of a collision (translations shift both index sums by 3t; scaling
by an odd c sends delta -> c*delta and preserves v_2). It is NOT a complete
invariant -- at n=64, p=7937 there are T=18 orbits collapsing onto 5 v_2 classes
-- so it partitions the orbit set,

        T  =  sum_{j} T_j ,      j = v_2(delta)  in  {0, 1, ..., log_2 n},

and bounding T needs the count WITHIN a class. That is max_j T_j, measured here.

Two definitional points, both load-bearing.

  * Scalings do NOT preserve collisions (x -> x^c is not additive mod p), so the
    class of P is G.P intersect (collisions), not a group orbit, and
    |orbit| = |G|/|Stab| does not apply. It is still a genuine partition: two
    collisions are equivalent iff they lie in one G-orbit, which is reflexive,
    symmetric and transitive. Classes are therefore computed as full G-orbits
    intersected with the collision set, never by |G|/|Stab|.
  * A pair is unordered, and swapping (A,B) sends delta -> -delta. Over Z/2^v,
    v_2(-delta) = v_2(delta), so j is well defined on unordered pairs.

Usage:
    python3 experiments/c1_Tj_within_class.py --n 16 32 64 128
"""

import argparse
import itertools
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from c1_interval_vs_mu_ladder import primitive_root, sieve, window_primes  # noqa: E402


def mu_elements(n, p):
    g = primitive_root(p)
    w = pow(g, (p - 1) // n, p)
    x = np.empty(n, dtype=np.int64)
    cur = 1
    for t in range(n):
        x[t] = cur
        cur = cur * w % p
    return x


_TRIPLES = {}


def triples(n):
    if n not in _TRIPLES:
        _TRIPLES.clear()
        _TRIPLES[n] = np.array(
            list(itertools.combinations_with_replacement(range(n), 3)),
            dtype=np.int32)
    return _TRIPLES[n]


def colliding_pairs(n, p):
    """Every unordered pair of distinct 3-multisets of mu_n sharing (p_1, p_2)."""
    tri = triples(n)
    x = mu_elements(n, p)
    x2 = x * x % p
    s1 = (x[tri[:, 0]] + x[tri[:, 1]] + x[tri[:, 2]]) % p
    s2 = (x2[tri[:, 0]] + x2[tri[:, 1]] + x2[tri[:, 2]]) % p
    codes = s1 * p + s2
    order = np.argsort(codes, kind="stable")
    c = codes[order]
    # Group boundaries as OFFSETS, then slice. Masking with `gid == g` inside the
    # loop is O(#groups x #triples) and dominates everything at n = 256.
    starts = np.flatnonzero(np.r_[True, c[1:] != c[:-1]])
    ends = np.r_[starts[1:], c.size]
    big = np.flatnonzero(ends - starts >= 2)
    pairs = []
    for g in big:
        members = [tuple(int(v) for v in tri[t])
                   for t in order[starts[g]:ends[g]]]
        for A, B in itertools.combinations(members, 2):
            pairs.append((A, B) if A < B else (B, A))
    return pairs


def v2_mod(d, n):
    """v_2 of d in Z/n; n = 2^v so v_2(-d) = v_2(d). Returns v if d == 0."""
    d %= n
    if d == 0:
        return n.bit_length() - 1
    k = 0
    while d % 2 == 0:
        d //= 2
        k += 1
    return k


def classes_and_Tj(n, pairs):
    """Partition collisions into classes (full G-orbit intersect collisions) and
    return (T, {j: T_j}, max_j T_j, class sizes)."""
    pairset = set(pairs)
    units = [c for c in range(1, n, 2)]
    seen = set()
    Tj = {}
    sizes = []
    for P in pairs:
        if P in seen:
            continue
        A, B = P
        orbit = set()
        for c in units:
            cA = [(c * a) % n for a in A]
            cB = [(c * b) % n for b in B]
            for t in range(n):
                A2 = tuple(sorted((a + t) % n for a in cA))
                B2 = tuple(sorted((b + t) % n for b in cB))
                Q = (A2, B2) if A2 < B2 else (B2, A2)
                if Q in pairset:
                    orbit.add(Q)
        seen |= orbit
        j = v2_mod(sum(B) - sum(A), n)
        Tj[j] = Tj.get(j, 0) + 1
        sizes.append(len(orbit))
    T = sum(Tj.values())
    return T, Tj, (max(Tj.values()) if Tj else 0), sizes


def run(ns):
    print("=" * 100)
    print("max_j T_j — Aut-orbit count WITHIN a v_2(delta) class, full windows")
    print("=" * 100)
    print("T = sum_j T_j over j = v_2(delta). v_2(delta) is Aut-invariant but not")
    print("complete, so T is bounded only if the within-class count is.")
    print()
    summary = []
    for n in ns:
        primes = sieve(4 * n * n + 10)
        ps = window_primes(n, primes)
        print(f"--- n = {n}, {len(ps)} primes in the full window ---")
        print(f"{'p':>8} {'#pairs':>8} {'T':>5} {'#classes':>9} {'max_j T_j':>10} "
              f"{'T_j spectrum':>28}")
        rows = []
        for p in ps:
            pairs = colliding_pairs(n, p)
            if not pairs:
                print(f"{p:>8} {0:>8} {0:>5} {0:>9} {0:>10}")
                rows.append((p, 0, 0, 0, 0, {}))
                continue
            T, Tj, mx, sizes = classes_and_Tj(n, pairs)
            spec = "{" + ", ".join(f"{j}:{Tj[j]}" for j in sorted(Tj)) + "}"
            print(f"{p:>8} {len(pairs):>8} {T:>5} {len(Tj):>9} {mx:>10} {spec:>28}")
            rows.append((p, len(pairs), T, len(Tj), mx, Tj))
            sys.stdout.flush()
        if rows:
            mT = max(r[2] for r in rows)
            mmx = max(r[4] for r in rows)
            mcl = max(r[3] for r in rows)
            argp = max(rows, key=lambda r: r[4])[0]
            print(f"   -> n={n}: sup_p T = {mT}, sup_p #classes = {mcl}, "
                  f"**sup_p max_j T_j = {mmx}** (at p={argp}), "
                  f"max_j T_j / n = {mmx/n:.4f}")
            summary.append((n, mT, mcl, mmx, argp))
        print()
    print("=" * 100)
    print(f"{'n':>6} {'sup T':>7} {'sup #cls':>9} {'sup max_j T_j':>14} "
          f"{'at p':>8} {'/n':>8} {'/log2 n':>9}")
    for n, mT, mcl, mmx, argp in summary:
        print(f"{n:>6} {mT:>7} {mcl:>9} {mmx:>14} {argp:>8} "
              f"{mmx/n:>8.4f} {mmx/max(1, n.bit_length()-1):>9.3f}")
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, nargs="+", default=[16, 32, 64, 128])
    args = ap.parse_args()
    run(args.n)


if __name__ == "__main__":
    main()
