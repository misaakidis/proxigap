"""Target E: the growth law of excess(p,s) at the prize point p ~ s^2.

Now that R_3(C) is known in closed form (route1a_char0_theorem.md),

    excess(p,s) = R_3(F_p) - D_3(s) - [3|s](4s^2 - 12s)

is computable directly from an s^3 collision count.  Single diagonal points are
very noisy (route1_character_attack.md sec.4), so this AVERAGES over a window of
primes p in [lo*s^2, hi*s^2] and fits the exponent.

Target E asks for excess = o(s^3).  The two natural competing laws:
  * birthday heuristic: ~s^3/6 multisets thrown into p^2 ~ s^4 boxes, 2 matching
    conditions => O(s^2) collisions, weighted by ord^2 <= 36 => excess = O(s^2).
    That WOULD satisfy Target E with room to spare.
  * measured single points suggested something closer to s^3 or worse.

Also decomposes the excess by the ORDER TYPE of the colliding multisets
(all-distinct / one repeated pair / triple), since targetE_structure.py showed
collisions preferentially involve repeats.
"""

import math
from collections import defaultdict

from sympy import isprime


def find_gen(p):
    x, fac, q = p - 1, [], 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    raise ValueError


def D3(s):
    return 6 * s * (s - 1) * (s - 2) + 9 * s * (s - 1) + s


def R3_char0(s):
    return D3(s) + (4 * s * s - 12 * s if s % 3 == 0 else 0)


def excess_and_types(p, s):
    g = find_gen(p)
    zeta = pow(g, (p - 1) // s, p)
    mu = [pow(zeta, i, p) for i in range(s)]
    groups = defaultdict(list)
    for i in range(s):
        for j in range(i, s):
            for k in range(j, s):
                a, b, c = mu[i], mu[j], mu[k]
                key = ((a + b + c) % p, (a * b + a * c + b * c) % p)
                nd = len({i, j, k})
                ordr = 6 if nd == 3 else (3 if nd == 2 else 1)
                groups[key].append(ordr)
    R = 0
    types = defaultdict(int)
    for key, ords in groups.items():
        tot = sum(ords)
        R += tot * tot
        if len(ords) > 1:
            for x in range(len(ords)):
                for y in range(len(ords)):
                    if x != y:
                        types[tuple(sorted((ords[x], ords[y])))] += ords[x] * ords[y]
    return R - R3_char0(s), types


def primes_window(s, lo, hi):
    out = []
    p = int(lo * s * s)
    top = int(hi * s * s)
    while p <= top:
        if p % s == 1 and isprime(p):
            out.append(p)
        p += 1
    return out


if __name__ == "__main__":
    print("mean excess over primes p in [0.5 s^2, 2 s^2]  (the prize window)")
    print(f"{'s':>4}{'#p':>5}{'mean exc':>11}{'exc/s^2':>9}{'exc/s^3':>9}"
          f"{'  type breakdown (ord pair -> share)'}")
    data = []
    for s in [12, 16, 20, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60]:
        ps = primes_window(s, 0.5, 2.0)
        if not ps:
            continue
        tot, agg = 0, defaultdict(int)
        for p in ps:
            e, ty = excess_and_types(p, s)
            tot += e
            for k, v in ty.items():
                agg[k] += v
        m = tot / len(ps)
        data.append((s, m))
        share = {k: round(v / max(1, sum(agg.values())), 2) for k, v in sorted(agg.items())}
        print(f"{s:>4}{len(ps):>5}{m:>11.1f}{m/s**2:>9.3f}{m/s**3:>9.4f}   {share}")

    print("\nlog-log fit of mean excess vs s:")
    for i in range(1, len(data)):
        s0, m0 = data[i - 1]
        s1, m1 = data[i]
        if m0 > 0 and m1 > 0:
            print(f"  s={s0:>3}->{s1:<3}  slope = {math.log(m1/m0)/math.log(s1/s0):.2f}")
    if len(data) >= 2 and data[0][1] > 0 and data[-1][1] > 0:
        s0, m0 = data[0]
        s1, m1 = data[-1]
        print(f"  OVERALL s={s0}->{s1}: slope = {math.log(m1/m0)/math.log(s1/s0):.2f}")
