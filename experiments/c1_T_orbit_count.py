"""T measured directly: count Aut-orbits of carrying collisions at a hot prime.

Exc(p) counts triples (x,y,z) in mu_n^3 colliding in (sum, sum of squares) mod p.
Group the COLLIDING PAIRS into orbits under the explicit group
   scaling  e -> c*e  (c a unit, phi(n) of them)   x   translation e -> e+t (n)
and report T = #orbits, orbit sizes, and Exc/T. No aggregate inference.

Structural facts (proved: notes/c1_T_orbit_structure.md):
  * Translations ALWAYS preserve collisions (multiply sums by omega^t).
  * Translation-stabilizers of a 3-multiset pair have size in {1,2}, so
    translation-orbit sizes are in {n, n/2} — hence always 2-powers.
  * Extra scalings (notably c = 1 + n/2) may merge orbits, producing Aut-orbit
    sizes in {n/2, n, 2n}.

Usage:
  python3 experiments/c1_T_orbit_count.py            # default cases
  python3 experiments/c1_T_orbit_count.py 128 33409  # single (n,p)
  python3 experiments/c1_T_orbit_count.py --hot 128  # all Exc>0 window primes
"""
from __future__ import annotations

import argparse
import itertools
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from excess_measure_fit import R3_excess, primes_in, subgroup  # noqa: E402


def colliding_pairs(n: int, p: int):
    mu = subgroup(n, p)
    buckets = defaultdict(list)
    for T3 in itertools.combinations_with_replacement(range(n), 3):
        s = sum(int(mu[e]) for e in T3) % p
        q = sum(int(mu[e]) ** 2 for e in T3) % p
        buckets[(s, q)].append(T3)
    pairs = set()
    for v in buckets.values():
        if len(v) < 2:
            continue
        for i in range(len(v)):
            for j in range(i + 1, len(v)):
                pairs.add(frozenset((v[i], v[j])))
    return pairs


def orbits_at(n: int, p: int):
    """Return (#colliding pairs, list of Aut-orbit sizes)."""
    pairs = colliding_pairs(n, p)
    units = [c for c in range(1, n) if math.gcd(c, n) == 1]
    seen = set()
    sizes = []
    for P in pairs:
        if P in seen:
            continue
        A, B = tuple(P)
        orb = set()
        for c in units:
            for t in range(n):
                a = tuple(sorted((c * x + t) % n for x in A))
                b = tuple(sorted((c * x + t) % n for x in B))
                Q = frozenset((a, b))
                if Q in pairs:
                    orb.add(Q)
        seen |= orb
        sizes.append(len(orb))
    return len(pairs), sizes


def translation_orbits_at(n: int, p: int):
    """Same under translations only (always a subgroup of the Aut action)."""
    pairs = colliding_pairs(n, p)
    seen = set()
    sizes = []
    for P in pairs:
        if P in seen:
            continue
        A, B = tuple(P)
        orb = set()
        for t in range(n):
            a = tuple(sorted((x + t) % n for x in A))
            b = tuple(sorted((x + t) % n for x in B))
            Q = frozenset((a, b))
            if Q in pairs:
                orb.add(Q)
        seen |= orb
        sizes.append(len(orb))
    return len(pairs), sizes


DEFAULT_CASES = [
    (16, 337),
    (16, 257),
    (32, 1217),
    (32, 1249),
    (32, 1409),
    (32, 2113),
    (64, 7937),
    (64, 14657),
    (64, 15809),
]


def report(n: int, p: int, npairs: int, sizes: list[int], tag: str = "Aut") -> None:
    grp = n * len([c for c in range(1, n) if math.gcd(c, n) == 1])
    T = len(sizes)
    print(
        f"n={n:3d} p={p:5d}   colliding pairs {npairs:6d}   "
        f"T_{tag} = #orbits = {T:3d}   T/n = {T / n:.4f}"
    )
    print(
        f"        orbit sizes {dict(Counter(sizes))}   "
        f"|group| = n*phi(n) = {grp}"
    )
    print(
        f"        pairs/T = {npairs / max(1, T):.1f}      "
        f"n^2/4 = {n * n // 4}"
    )


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("n", nargs="?", type=int)
    ap.add_argument("p", nargs="?", type=int)
    ap.add_argument(
        "--hot",
        type=int,
        metavar="N",
        help="run on every Exc>0 window prime at N",
    )
    ap.add_argument(
        "--translation",
        action="store_true",
        help="count translation-orbits instead of full Aut-orbits",
    )
    args = ap.parse_args(argv)

    orbit_fn = translation_orbits_at if args.translation else orbits_at
    tag = "trans" if args.translation else "Aut"

    if args.hot is not None:
        n = args.hot
        ps = primes_in(n, 10**9)
        print(f"# hot-prime Aut-orbit census at n={n}  (window primes {len(ps)})")
        t0 = time.time()
        hot = 0
        Ts = []
        for p in ps:
            e = R3_excess(n, p)
            if e <= 0:
                continue
            hot += 1
            npairs, sizes = orbit_fn(n, p)
            T = len(sizes)
            Ts.append(T)
            print(
                f"  p={p:6d}  Exc={e:7d}  Exc/n^3={e / n**3:.4f}  "
                f"pairs={npairs:5d}  T={T:3d}  T/n={T / n:.4f}  "
                f"sizes={dict(Counter(sizes))}",
                flush=True,
            )
        print(
            f"# {hot} hot primes in {time.time() - t0:.1f}s; "
            f"T in [{min(Ts)},{max(Ts)}]  max T/n={max(Ts) / n:.4f}"
        )
        return

    if args.n is not None and args.p is not None:
        cases = [(args.n, args.p)]
    else:
        cases = DEFAULT_CASES

    for n, p in cases:
        npairs, sizes = orbit_fn(n, p)
        report(n, p, npairs, sizes, tag=tag)


if __name__ == "__main__":
    main()
