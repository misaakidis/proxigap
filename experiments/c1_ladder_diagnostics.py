#!/usr/bin/env python3
"""Diagnostics on the q*2^v ladder result.

Two questions the ladder run raised.

Q1. When 3 | n the window sum of Exc/n^3 sits at ~4 instead of ~0.2-0.7, a
    ~15x rise in the TYPICAL Exc while the MAX is unchanged. Where does it come
    from? The obvious candidate — the mu_3 orbit {x, xw, xw^2}, which is the
    whole of h_max = n/3 — contributes only O(n^2), i.e. O(1/n) of Exc/n^3. So
    if the rise is real it is a bulk effect, not that one class. Measure the
    split directly.

Q2. n = 112 = 7*16 produced h_max = 3 with 3 coprime to n — a triple that the
    cube-root orbit cannot explain, like the known n = 88 = 8*11 case. Exhibit
    it and check whether it is a Z-relation (an antipodal matching) or genuinely
    mod-p.

Usage:
    python3 experiments/c1_ladder_diagnostics.py
"""

import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from c1_interval_vs_mu_ladder import (           # noqa: E402
    d3_exact, multiset_indices, primitive_root, sieve, window_primes)


def mu_elements(n, p):
    g = primitive_root(p)
    w = pow(g, (p - 1) // n, p)
    x = np.empty(n, dtype=np.int64)
    cur = 1
    for t in range(n):
        x[t] = cur
        cur = cur * w % p
    return x


def exc_split_at_zero(n, p):
    """Total Exc, and the part carried by the single syndrome z = (0,0)."""
    i_a, j_a, k_a, o = multiset_indices(n)
    x = mu_elements(n, p)
    x2 = x * x % p
    s1 = (x[i_a] + x[j_a] + x[k_a]) % p
    s2 = (x2[i_a] + x2[j_a] + x2[k_a]) % p
    codes = s1 * p + s2

    order = np.argsort(codes, kind="stable")
    c, ow = codes[order], o[order]
    newg = np.r_[True, c[1:] != c[:-1]]
    gid = np.cumsum(newg) - 1
    G = np.bincount(gid, weights=ow)
    h = np.bincount(gid).astype(np.int64)
    sq = np.bincount(gid, weights=ow.astype(float) ** 2)

    R3 = float(np.dot(G, G))
    exc_per_class = G * G - sq                       # = 2*sum_{A<B} o(A)o(B)
    zero_gid = gid[np.searchsorted(c, 0)] if (c == 0).any() else -1
    exc_zero = float(exc_per_class[zero_gid]) if zero_gid >= 0 else 0.0
    h_zero = int(h[zero_gid]) if zero_gid >= 0 else 0

    return {"Exc": R3 - d3_exact(n), "Exc_zero": exc_zero,
            "h_zero": h_zero, "h_max": int(h.max())}


def q1_bulk_vs_zero():
    print("=" * 78)
    print("Q1 — when 3|n, is the Exc rise carried by z=(0,0) or by the bulk?")
    print("=" * 78)
    print("The mu_3 orbit {x, xw, xw^2} has e_1 = x(1+w+w^2) = 0 and")
    print("e_2 = x^2(1+w^2+w^4) = 0, so ALL n/3 of those multisets land on the")
    print("single syndrome z = (0,0). Each has o = 6, so G(0,0) >= 2n and that")
    print("one class contributes EXACTLY")
    print()
    print("        Exc(0,0)  =  G^2 - sum o^2  =  4n^2 - 12n     per prime,")
    print()
    print("which is O(1/n) of n^3 per prime but is present at EVERY prime in the")
    print("window. The 'predicted' column below is that closed form times #p;")
    print("if it matches the measured column, the whole 3|n anomaly is this one")
    print("algebraic family and nothing else.")
    print()
    print(f"{'n':>5} {'#p':>4} {'sum Exc/n^3':>12} {'sum Exc(0,0)/n^3':>17} "
          f"{'predicted':>10} {'BULK (rest)':>12} {'h(0,0)':>7} {'n/3':>5}")
    primes = sieve(4 * 192 * 192 + 10)
    for n in (12, 24, 48, 96, 192, 16, 32, 64, 128):
        ps = window_primes(n, primes)
        if not ps:
            continue
        multiset_indices(n)
        tot = zer = 0.0
        hz = hm = 0
        for p in ps:
            r = exc_split_at_zero(n, p)
            tot += r["Exc"]
            zer += r["Exc_zero"]
            hz = max(hz, r["h_zero"])
            hm = max(hm, r["h_max"])
        n3 = n ** 3
        pred = (4 * n * n - 12 * n) * len(ps) / n3 if n % 3 == 0 else 0.0
        print(f"{n:>5} {len(ps):>4} {tot/n3:>12.4f} {zer/n3:>17.4f} "
              f"{pred:>10.4f} {(tot-zer)/n3:>12.4f} {hz:>7} "
              f"{n//3 if n%3==0 else 0:>5}")
        sys.stdout.flush()
    print()
    print("Reading: the predicted column is a closed form with no fitted")
    print("parameter. If it reproduces the measured Exc(0,0) column, then the")
    print("whole 3|n excess is ONE explicit algebraic family — and the BULK")
    print("column is the quantity to compare across q, since it is what remains")
    print("after that family is removed.")


def q2_exhibit_triple(n=112):
    print()
    print("=" * 78)
    print(f"Q2 — the h_max = 3 event at n = {n} (3 does not divide n)")
    print("=" * 78)
    primes = sieve(4 * n * n + 10)
    ps = window_primes(n, primes)
    i_a, j_a, k_a, o = multiset_indices(n)

    found = 0
    for p in ps:
        x = mu_elements(n, p)
        x2 = x * x % p
        s1 = (x[i_a] + x[j_a] + x[k_a]) % p
        s2 = (x2[i_a] + x2[j_a] + x2[k_a]) % p
        codes = s1 * p + s2
        order = np.argsort(codes, kind="stable")
        c = codes[order]
        newg = np.r_[True, c[1:] != c[:-1]]
        gid = np.cumsum(newg) - 1
        h = np.bincount(gid)
        if h.max() < 3:
            continue
        for g in np.flatnonzero(h >= 3):
            sel = order[gid == g]
            trip = [(int(i_a[t]), int(j_a[t]), int(k_a[t])) for t in sel]
            z1, z2 = int(c[gid == g][0]) // p, int(c[gid == g][0]) % p
            print(f"\np = {p},  fibre size {h[g]},  syndrome (e1,e2) = ({z1},{z2})")
            print(f"  exponent triples (indices into mu_{n} = <w>):")
            for t in trip:
                vals = [int(x[i]) for i in t]
                print(f"    w^{t}   ->  values {vals}")
            # Z-relation test: is the difference of indicator vectors a signed
            # sum of antipodal pairs? antipode of index i is i + n/2 mod n.
            half = n // 2
            for a in range(len(trip)):
                for b in range(a + 1, len(trip)):
                    A, B = list(trip[a]), list(trip[b])
                    multi = {}
                    for i in A:
                        multi[i] = multi.get(i, 0) + 1
                    for i in B:
                        multi[i] = multi.get(i, 0) - 1
                    live = {i: v for i, v in multi.items() if v}
                    anti = all(
                        (i + half) % n in live and live[(i + half) % n] == -v
                        for i, v in live.items())
                    print(f"    pair ({a},{b}): support {sorted(live)}  "
                          f"antipodal-matched: {anti}")
            found += 1
            if found >= 3:
                return
    if not found:
        print("  no fibre of size >= 3 found in the full window")


def main():
    q1_bulk_vs_zero()
    q2_exhibit_triple(112)


if __name__ == "__main__":
    main()
