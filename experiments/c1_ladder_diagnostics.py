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


def q3_reduced_statistics(qs=(1, 3, 5, 7), vmax=8, cap=3_000_000):
    """The reduced excess Exc0 = Exc - Exc(0,0), and h_max OFF the degenerate
    syndrome.

    Theorem (elementary). For p odd, p != 3, a 3-multiset {a,b,c} of mu_n has
    e_1 = p_2 = 0 iff e_1 = e_2 = 0 iff a,b,c are the roots of x^3 - e_3, i.e.
    {a,b,c} = {t, t*w, t*w^2} with w a primitive cube root of 1. Those lie in
    mu_n iff w in mu_n iff 3 | n. Hence:

        z = (0,0) is attained  <=>  3 | n,
        its fibre is exactly the n/3 multisets {t, tw, tw^2},  each o = 6,
        G(0,0) = 2n,  sum o^2 = 12n,  Exc(0,0) = 4n^2 - 12n.

    So define the REDUCED excess and the REDUCED fibre max

        Exc0(p) := Exc(p) - [3|n](4n^2 - 12n),      h0_max := max_{z != (0,0)} h(z)

    and ask whether the h_max = n/3 carve-out survives the reduction.
    """
    print()
    print("=" * 78)
    print("Q3 — the reduced excess Exc0 = Exc - Exc(0,0), and h_max off (0,0)")
    print("=" * 78)
    print("Theorem: z=(0,0) is attained iff 3|n, with fibre exactly the n/3")
    print("cube-root triples {t,tw,tw^2}, so Exc(0,0) = 4n^2 - 12n identically.")
    print("Question: does the h_max = n/3 carve-out survive removing that class?")
    print()
    print(f"{'q':>3} {'n':>5} {'#p':>4} {'sum Exc/n^3':>12} {'sum Exc0/n^3':>13} "
          f"{'h_max':>6} {'h0_max':>7} {'(0,0) hit':>10}")
    nmax = max(q * (1 << vmax) for q in qs)
    primes = sieve(4 * nmax * nmax + 10)
    rows = []
    for q in qs:
        for v in range(2, vmax + 1):
            n = q * (1 << v)
            if math.comb(n + 2, 3) > cap:
                continue
            ps = window_primes(n, primes)
            if not ps:
                continue
            i_a, j_a, k_a, o = multiset_indices(n)
            tot = 0
            hmax = h0max = 0
            hits = 0
            for p in ps:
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
                tot += int(np.rint(np.dot(G, G))) - d3_exact(n)
                hmax = max(hmax, int(h.max()))
                if (c == 0).any():
                    zg = gid[np.searchsorted(c, 0)]
                    hits += 1
                    h = np.delete(h, zg)
                h0max = max(h0max, int(h.max()))
            n3 = n ** 3
            corr = (4 * n * n - 12 * n) * len(ps) if n % 3 == 0 else 0
            rows.append({"q": q, "n": n, "exc": tot / n3,
                         "exc0": (tot - corr) / n3, "h": hmax, "h0": h0max})
            print(f"{q:>3} {n:>5} {len(ps):>4} {tot/n3:>12.4f} "
                  f"{(tot-corr)/n3:>13.4f} {hmax:>6} {h0max:>7} "
                  f"{str(hits)+'/'+str(len(ps)):>10}")
            sys.stdout.flush()

    print()
    bad = [r for r in rows if r["h0"] > 2]
    print(f"h0_max over ALL {len(rows)} sizes and every prime: "
          f"max = {max(r['h0'] for r in rows)}")
    if bad:
        print("  sizes with h0_max > 2:",
              ", ".join(f"n={r['n']}(h0={r['h0']})" for r in bad))
    else:
        print("  h0_max = 2 UNIFORMLY — the 3|n carve-out does not survive "
              "the reduction.")
    print()
    print("Reduced window sums by q (this is the multiplier-uniform statistic):")
    for q in qs:
        rs = [r for r in rows if r["q"] == q]
        if rs:
            print(f"  q={q}: n={[r['n'] for r in rs]}  "
                  f"sum Exc0/n^3 = {[round(r['exc0'], 4) for r in rs]}")
    return rows
