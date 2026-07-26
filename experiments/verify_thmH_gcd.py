#!/usr/bin/env python3
"""Verify the deg-gcd characterisations of Theorem H_dist.

For distinct-element (e1,e2)-buckets of mu_n:
  deg gcd(Q, R) should be in {0,3,6} with value 3*h when the bucket is
  a pure distinct fibre (no extra doubleton u-contribution), and in any case
  deg gcd(Q,R) <= 6 on tested window primes.

Also checks unordered h_max <= 2 for all multisets.

Usage:
  python3 experiments/verify_thmH_gcd.py
  python3 experiments/verify_thmH_gcd.py 64
"""
from __future__ import annotations

import sys
from collections import defaultdict
from itertools import combinations, combinations_with_replacement

from excess_measure_fit import primes_in, subgroup


def poly_ops(p: int):
    def norm(a):
        a = [int(x) % p for x in a]
        while a and a[-1] == 0:
            a = a[:-1]
        return a

    def sub(a, b):
        m = max(len(a), len(b))
        r = [0] * m
        for i in range(m):
            r[i] = ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p
        return norm(r)

    def mul(a, b):
        if not a or not b:
            return []
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
        return norm(r)

    def scale(a, s):
        return norm([(x * s) % p for x in a])

    def deg(a):
        a = norm(a)
        return len(a) - 1 if a else -1

    def mod(f, g):
        f, g = norm(f), norm(g)
        if not g:
            return f
        while deg(f) >= deg(g):
            d = deg(f) - deg(g)
            coef = (f[-1] * pow(int(g[-1]), p - 2, p)) % p
            f = sub(f, scale(mul(g, [0] * d + [1]), coef))
        return norm(f)

    def gcd(a, b):
        a, b = norm(a), norm(b)
        while b:
            a, b = b, mod(a, b)
        a = norm(a)
        if a:
            inv = pow(int(a[-1]), p - 2, p)
            a = [(x * inv) % p for x in a]
        return a

    def pow_p(base, exp):
        result = [1]
        while exp:
            if exp & 1:
                result = mul(result, base)
            base = mul(base, base)
            exp >>= 1
        return result

    return locals()


def gcd_QR_deg(n: int, e1: int, e2: int, p: int) -> int:
    ops = poly_ops(p)
    v = [e2 % p, (-e1) % p, 1]
    a, b = [2 % p], [0, 1]
    for _ in range(2, n + 1):
        a, b = b, ops["sub"](ops["mul"]([0, 1], b), ops["mul"](v, a))
    Q = ops["sub"](b, [2 % p])
    w = [e1 % p, (-1) % p]
    R = ops["sub"](ops["pow_p"](w, n), [1])
    return ops["deg"](ops["gcd"](Q, R))


def check(n: int, p: int) -> tuple[bool, str]:
    mu = [int(x) for x in subgroup(n, p)]
    # unordered multiset h_max
    mb: dict[tuple[int, int], set] = defaultdict(set)
    for i, j, k in combinations_with_replacement(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        mb[(e1, e2)].add(tuple(sorted([x, y, z])))
    hmax = max((len(v) for v in mb.values()), default=0)
    if hmax > 2:
        return False, f"h_max={hmax} > 2"

    # distinct-only: gcd bound on all hot + a sample of cold
    db: dict[tuple[int, int], set] = defaultdict(set)
    for i, j, k in combinations(range(n), 3):
        x, y, z = mu[i], mu[j], mu[k]
        e1 = (x + y + z) % p
        e2 = (x * y + y * z + z * x) % p
        db[(e1, e2)].add((x * y * z) % p)

    gmax = 0
    for (e1, e2), e3s in db.items():
        h = len(e3s)
        if h >= 2 or (h == 1 and (e1 + 3 * e2) % 19 == 0):
            g = gcd_QR_deg(n, e1, e2, p)
            gmax = max(gmax, g)
            if g > 6:
                return False, f"deg gcd(Q,R)={g} > 6 at e1={e1}"
            if h >= 2 and g < 3 * h:
                # may be ok if extras absent; require g == 3h for pure distinct hot
                if g != 3 * h:
                    # allow only if somehow; empirically == 3h for hot distinct
                    return False, f"hot h={h} but gcd deg={g} (want {3*h})"
    return True, f"hmax={hmax} gmax={gmax}"


def main():
    ns = [int(sys.argv[1])] if len(sys.argv) > 1 else [16, 32, 64]
    print(f"{'n':>4} {'p':>8} {'ok':>4} detail")
    all_ok = True
    for n in ns:
        for p in primes_in(n, 10):
            ok, detail = check(n, p)
            all_ok &= ok
            print(f"{n:4d} {p:8d} {str(ok):>4} {detail}")
            if not ok:
                sys.exit(1)
    print("ALL OK" if all_ok else "FAIL")


if __name__ == "__main__":
    main()
