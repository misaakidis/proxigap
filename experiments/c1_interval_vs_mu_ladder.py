#!/usr/bin/env python3
"""Interval-vs-mu_n control, and the n = q*2^v ladder.

Two experiments, both aimed at the Eisenstein / disc(-3) reading of Conj:SA.

EXPERIMENT A — the control nobody ran.
Evaluate the SAME functional over an interval [1,N] instead of over mu_n, where
there is no modulus and no group. If Exc grows like N^3 log N there while it is
bounded by C n^3 on mu_n, then Conj:SA is the statement that restricting to
mu_{2^v} destroys whatever produces the interval's log. Eliminating x_3 from
the two syndrome equations leaves the Eisenstein form x1^2 + x1 x2 + x2^2
(discriminant -3), so the predicted log is the second moment of a class-number
/ divisor sum: sum_{m<=X} r(m)^2 ~ X log X.

EXPERIMENT B — the ladder.
The mechanism predicts that 3 | n is special and that other odd multipliers are
not. So sweep n = q*2^v for q in {1,3,5,7} over full prime windows and compare.
The sharp prediction: h_max = n/3 exactly when 3 | n (via the orbit
{x, x*w, x*w^2} with w a primitive cube root of unity in mu_n), and q = 5, 7
should look like q = 1.

Definitions (all exact, no sampling):
    A ranges over 3-multisets of the domain
    o(A)   = number of ordered triples giving A: 6 / 3 / 1
    z(A)   = (sum a, sum a^2), taken mod p on mu_n and over Z on the interval
    G(z)   = sum of o(A) over A with z(A) = z
    R_3    = sum_z G(z)^2
    D_3    = sum_A o(A)^2 = 36*C(n,3) + 9*n*(n-1) + n          (exact)
    Exc    = R_3 - D_3 = 2 * sum over colliding pairs of o(A)o(B)
    h(z)   = number of multisets with syndrome z (unweighted)
    K      = sum_z C(h(z),2) = number of colliding pairs

Usage:
    python3 experiments/c1_interval_vs_mu_ladder.py --interval
    python3 experiments/c1_interval_vs_mu_ladder.py --ladder
    python3 experiments/c1_interval_vs_mu_ladder.py --both
"""

import argparse
import math
import sys

import numpy as np


# ----------------------------------------------------------------- primes

def sieve(limit):
    flags = np.ones(limit + 1, dtype=bool)
    flags[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if flags[i]:
            flags[i * i::i] = False
    return np.flatnonzero(flags)


def factorize(m):
    fs, d = set(), 2
    while d * d <= m:
        while m % d == 0:
            fs.add(d)
            m //= d
        d += 1
    if m > 1:
        fs.add(m)
    return fs


def primitive_root(p):
    if p == 2:
        return 1
    fs = factorize(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fs):
            return g
    raise RuntimeError(f"no primitive root for {p}")


# ------------------------------------------------- 3-multiset index arrays

_IDX_CACHE = {}


def multiset_indices(n):
    """Index arrays (i,j,k) with i<=j<=k over range(n), plus the o(A) weights.

    Built once per n and reused across every prime in that n's window — this is
    what makes a full-window census affordable.
    """
    if n in _IDX_CACHE:
        return _IDX_CACHE[n]
    ii, jj, kk = [], [], []
    for i in range(n):
        for j in range(i, n):
            k = np.arange(j, n, dtype=np.int32)
            ii.append(np.full(k.size, i, dtype=np.int32))
            jj.append(np.full(k.size, j, dtype=np.int32))
            kk.append(k)
    i_arr = np.concatenate(ii)
    j_arr = np.concatenate(jj)
    k_arr = np.concatenate(kk)

    eq_ij = i_arr == j_arr
    eq_jk = j_arr == k_arr
    n_eq = eq_ij.astype(np.int8) + eq_jk.astype(np.int8)   # 0, 1, or 2
    o = np.where(n_eq == 0, 6, np.where(n_eq == 1, 3, 1)).astype(np.int64)

    _IDX_CACHE.clear()          # only ever need the current n
    _IDX_CACHE[n] = (i_arr, j_arr, k_arr, o)
    return _IDX_CACHE[n]


def d3_exact(n):
    return 36 * math.comb(n, 3) + 9 * n * (n - 1) + n


def stats_from_codes(codes, o):
    """Given one integer code per multiset, return (R_3, h_max, K, n_classes)."""
    order = np.argsort(codes, kind="stable")
    c = codes[order]
    ow = o[order]
    # group boundaries
    starts = np.flatnonzero(np.r_[True, c[1:] != c[:-1]])
    gid = np.cumsum(np.r_[True, c[1:] != c[:-1]]) - 1
    G = np.bincount(gid, weights=ow)
    h = np.bincount(gid).astype(np.int64)
    R3 = int(np.rint(np.dot(G, G)))
    K = int((h * (h - 1) // 2).sum())
    return R3, int(h.max()), K, starts.size


# ------------------------------------------------------ EXPERIMENT A: interval

def interval_stats(N):
    """The same functional on {1,...,N} with syndromes taken over Z."""
    i_arr, j_arr, k_arr, o = multiset_indices(N)
    x = np.arange(1, N + 1, dtype=np.int64)
    x2 = x * x
    s1 = x[i_arr] + x[j_arr] + x[k_arr]          # <= 3N
    s2 = x2[i_arr] + x2[j_arr] + x2[k_arr]       # <= 3N^2
    codes = s1 * (3 * N * N + 1) + s2            # injective packing
    R3, hmax, K, ncls = stats_from_codes(codes, o)
    D3 = d3_exact(N)
    return {"N": N, "R3": R3, "D3": D3, "Exc": R3 - D3,
            "h_max": hmax, "K": K, "classes": ncls}


def run_interval(Ns):
    print("=" * 78)
    print("EXPERIMENT A — the interval control  (domain {1..N}, syndromes over Z)")
    print("=" * 78)
    print(f"{'N':>5} {'Exc':>14} {'Exc/N^3':>10} {'Exc/(N^3 lnN)':>14} "
          f"{'h_max':>6} {'K/N^3':>9}")
    rows = []
    for N in Ns:
        r = interval_stats(N)
        n3 = N ** 3
        r["Exc_n3"] = r["Exc"] / n3
        r["Exc_n3log"] = r["Exc"] / (n3 * math.log(N))
        r["K_n3"] = r["K"] / n3
        rows.append(r)
        print(f"{N:>5} {r['Exc']:>14} {r['Exc_n3']:>10.4f} "
              f"{r['Exc_n3log']:>14.4f} {r['h_max']:>6} {r['K_n3']:>9.5f}")
        sys.stdout.flush()

    print()
    print("Growth diagnostics (consecutive pairs):")
    print(f"{'N0->N1':>12} {'log-log slope of Exc':>22} {'ratio of Exc/N^3':>18}")
    for a, b in zip(rows, rows[1:]):
        slope = math.log(b["Exc"] / a["Exc"]) / math.log(b["N"] / a["N"])
        print(f"{str(a['N'])+'->'+str(b['N']):>12} {slope:>22.4f} "
              f"{b['Exc_n3']/a['Exc_n3']:>18.4f}")

    print()
    print("If Exc ~ C*N^3*log N then Exc/N^3 rises linearly in log N with slope C.")
    xs = np.array([math.log(r["N"]) for r in rows])
    ys = np.array([r["Exc_n3"] for r in rows])
    if len(xs) >= 2:
        C, b = np.polyfit(xs, ys, 1)
        pred = 18 / math.pi ** 2
        print(f"  least-squares fit  Exc/N^3 = {C:.4f} * ln N + ({b:.4f})")
        print(f"  predicted leading constant 18/pi^2 = {pred:.4f}"
              f"   ->  ratio {C/pred:.3f}")
        resid = ys - (C * xs + b)
        print(f"  residuals: {np.array2string(resid, precision=4)}")
    print()
    print("h_max over the interval:",
          ", ".join(f"N={r['N']}:{r['h_max']}" for r in rows))
    return rows


# -------------------------------------------------------- EXPERIMENT B: ladder

def mu_stats(n, p):
    """Exc, h_max, K for the 3-multisets of mu_n inside F_p."""
    i_arr, j_arr, k_arr, o = multiset_indices(n)
    g = primitive_root(p)
    w = pow(g, (p - 1) // n, p)
    x = np.empty(n, dtype=np.int64)
    cur = 1
    for t in range(n):
        x[t] = cur
        cur = cur * w % p
    assert len(set(x.tolist())) == n, "mu_n not generated correctly"
    x2 = x * x % p
    s1 = (x[i_arr] + x[j_arr] + x[k_arr]) % p
    s2 = (x2[i_arr] + x2[j_arr] + x2[k_arr]) % p
    codes = s1 * p + s2
    R3, hmax, K, ncls = stats_from_codes(codes, o)
    D3 = d3_exact(n)
    return {"n": n, "p": int(p), "R3": R3, "D3": D3, "Exc": R3 - D3,
            "h_max": hmax, "K": K}


def window_primes(n, primes):
    lo, hi = n * n, 4 * n * n
    sel = primes[(primes > lo) & (primes < hi)]
    return [int(p) for p in sel if (p - 1) % n == 0]


def run_ladder(qs, vmax, primes, max_multisets):
    print("=" * 78)
    print("EXPERIMENT B — the n = q*2^v ladder  (full prime windows, no sampling)")
    print("=" * 78)
    print("Prediction from the Eisenstein reading: h_max = n/3 exactly when 3|n")
    print("(orbit {x, xw, xw^2}, w a primitive cube root of 1 in mu_n), and")
    print("q = 5,7 should behave like q = 1.")
    print()
    print(f"{'q':>3} {'n':>5} {'3|n':>4} {'#p':>4} {'max Exc/n^3':>12} "
          f"{'sum Exc/n^3':>12} {'max h':>6} {'n/3':>6} {'max K/n^2':>10}")
    results = []
    for q in qs:
        for v in range(2, vmax + 1):
            n = q * (1 << v)
            if math.comb(n + 2, 3) > max_multisets:
                continue
            ps = window_primes(n, primes)
            if not ps:
                continue
            multiset_indices(n)          # warm the cache once for this n
            rows = [mu_stats(n, p) for p in ps]
            n3 = n ** 3
            mx = max(r["Exc"] / n3 for r in rows)
            sm = sum(r["Exc"] / n3 for r in rows)
            hm = max(r["h_max"] for r in rows)
            kmx = max(r["K"] / n ** 2 for r in rows)
            best = max(rows, key=lambda r: r["Exc"])
            results.append({"q": q, "n": n, "primes": len(ps), "max_exc_n3": mx,
                            "sum_exc_n3": sm, "h_max": hm, "max_K_n2": kmx,
                            "argmax_p": best["p"]})
            print(f"{q:>3} {n:>5} {'yes' if n % 3 == 0 else 'no':>4} "
                  f"{len(ps):>4} {mx:>12.4f} {sm:>12.4f} {hm:>6} "
                  f"{n//3 if n%3==0 else 0:>6} {kmx:>10.4f}")
            sys.stdout.flush()

    print()
    print("Verdict on the sharp prediction h_max = n/3 iff 3|n:")
    ok = True
    for r in results:
        div3 = r["n"] % 3 == 0
        if div3 and r["h_max"] != r["n"] // 3:
            print(f"  MISMATCH n={r['n']} (3|n): h_max={r['h_max']}, "
                  f"n/3={r['n']//3}")
            ok = False
        if not div3 and r["h_max"] > 4:
            print(f"  NOTE n={r['n']} (3 does not divide n): h_max={r['h_max']}")
            ok = False
    if ok:
        print("  CONFIRMED at every n tested.")

    print()
    print("Grouped by q — is the window sum bounded, and does q=3 differ?")
    for q in qs:
        rs = [r for r in results if r["q"] == q]
        if not rs:
            continue
        print(f"  q={q} ({'3|n' if q % 3 == 0 else 'coprime to 3'}): "
              f"n = {[r['n'] for r in rs]}")
        print(f"        max Exc/n^3 = "
              f"{[round(r['max_exc_n3'], 4) for r in rs]}")
        print(f"        sum Exc/n^3 = "
              f"{[round(r['sum_exc_n3'], 4) for r in rs]}")
        print(f"        h_max       = {[r['h_max'] for r in rs]}")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--interval", action="store_true")
    ap.add_argument("--ladder", action="store_true")
    ap.add_argument("--both", action="store_true")
    ap.add_argument("--Ns", type=int, nargs="*",
                    default=[20, 40, 80, 160, 320])
    ap.add_argument("--qs", type=int, nargs="*", default=[1, 3, 5, 7])
    ap.add_argument("--vmax", type=int, default=5)
    ap.add_argument("--max-multisets", type=int, default=1_500_000,
                    help="skip an n whose multiset count exceeds this")
    args = ap.parse_args()

    if args.both or (not args.interval and not args.ladder):
        args.interval = args.ladder = True

    if args.interval:
        run_interval(args.Ns)
        print()

    if args.ladder:
        nmax = max(args.qs) * (1 << args.vmax)
        primes = sieve(4 * nmax * nmax + 10)
        run_ladder(args.qs, args.vmax, primes, args.max_multisets)


if __name__ == "__main__":
    main()
