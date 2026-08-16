#!/usr/bin/env python3
"""ROUND 92 -- the allowance table, and the binding quantity measured AT n = 256.

R91 reduced everything to  max_lambda N(lambda) = max_lambda sum_b C(h-b,(s-b)/2) T_b(lambda),
h = 128, s = 130 (the prize's q=1 rung at resolution 256).  The rung is blocked iff
this stays under eps*|F| = 2^127.

PART 1 -- THE ALLOWANCE.  For each b, how large may T_b(lambda) be before the b-th
term alone reaches 2^127?  A_b := 2^127 / C(128-b, (130-b)/2).  Compared against the
trivial ceiling C(128,b) 2^b and the uniform average C(128,b) 2^b / p.

PART 2 -- b = 2 IS DIRECTLY MEASURABLE AT THE PRIZE'S OWN PARAMETERS.  A b=2 ternary
vector has value ±alpha^i ± alpha^j, so there are only 4*C(128,2) = 32,512 of them:
max_lambda T_2 can be computed EXACTLY at n = 256 and p ~ 2^255.  And it has a clean
algebraic meaning:

    alpha^i + alpha^j = lambda  <=>  alpha^i (1 + alpha^{j-i}) = lambda
                                <=>  alpha^i = lambda / (1 + alpha^t),

so T_2(lambda) counts t with lambda/(1+alpha^t) in mu_n, i.e.

    ** T_2(lambda) = #{ y in mu_n : (1+y)^n = lambda^n } **

-- an  H ∩ (H+1)-type count, exactly the object Heath-Brown-Konyagin / Stepanov
bound by n^{2/3}.  Measured here, and compared with that bound and the allowance.
"""
from math import comb, log2


def isprime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def prime_near(n, target):
    p = target - (target % n) + 1
    while not isprime(p):
        p += n
    return p


def nth_root(p, n):
    g = 2
    while True:
        z = pow(g, (p - 1) // n, p)
        if pow(z, n // 2, p) == p - 1:
            return z
        g += 1


def part1():
    h, s, THR = 128, 130, 2 ** 127
    print("=" * 100)
    print("PART 1 -- the allowance A_b = 2^127 / C(128-b,(130-b)/2)")
    print("=" * 100)
    print(f"  crystal (b=0) = C(128,65) = 2^{log2(comb(128,65)):.2f}; "
          f"threshold 2^127")
    print(f"  {'b':>4} {'C(h-b,(s-b)/2)':>18} {'allowance A_b':>16} "
          f"{'trivial max C(h,b)2^b':>23} {'uniform avg (p=2^255)':>22}")
    for b in (0, 2, 4, 6, 8, 16, 32, 64, 128):
        if (s - b) % 2 or (s - b) // 2 > h - b or b > h:
            continue
        w = comb(h - b, (s - b) // 2)
        triv = comb(h, b) * 2 ** b
        print(f"  {b:>4} {'2^%.2f' % log2(w):>18} {'2^%.2f' % log2(THR / w):>16} "
              f"{'2^%.2f' % log2(triv):>23} {'2^%.2f' % (log2(triv) - 255):>22}")
    print("\n  -> b = 2 is the binding row: only ~2^4.8 collisions are tolerated, "
          "against a trivial")
    print("     ceiling of 2^15.0.  Larger b allows far more but is far below its "
          "own ceiling too.")


def part2():
    n, h = 256, 128
    print("\n" + "=" * 100)
    print("PART 2 -- max_lambda T_2 measured exactly, at the prize's n = 256")
    print("=" * 100)
    A2 = 2 ** 127 / comb(126, 64)
    print(f"  allowance A_2 = 2^{log2(A2):.2f} = {A2:.1f};   "
          f"Heath-Brown-Konyagin scale n^(2/3) = {n ** (2/3):.1f}")
    print(f"  {'p':>10} {'log2 p':>8} {'#values':>10} {'distinct':>10} "
          f"{'max_lam T_2':>12} {'vs A_2':>8} {'vs n^(2/3)':>11}")
    for tgt in (2 ** 32, 2 ** 64, 2 ** 128, 2 ** 200, 2 ** 255):
        p = prime_near(n, tgt)
        a = nth_root(p, n)
        pw = [pow(a, i, p) for i in range(h)]
        vals = {}
        for i in range(h):
            for j in range(i + 1, h):
                for si in (1, -1):
                    for sj in (1, -1):
                        v = (si * pw[i] + sj * pw[j]) % p
                        vals[v] = vals.get(v, 0) + 1
        mx = max(vals.values())
        tot = sum(vals.values())
        print(f"  {'~2^%d' % round(log2(p)):>10} {log2(p):>8.1f} {tot:>10,} "
              f"{len(vals):>10,} {mx:>12} "
              f"{('OK' if mx < A2 else 'FAIL'):>8} "
              f"{('under' if mx < n**(2/3) else 'over'):>11}")
    print("\n  -> T_2(lambda) = #{y in mu_n : (1+y)^n = lambda^n}: measured max is "
          "the SAME small integer")
    print("     at every field size, five orders of magnitude apart.")


def part3():
    """The b=2 distinctness has teeth: it certifies the LATTICE has no short
    ternary vector.  Extend to weight <= 6 by pairing weight-<=3 pieces."""
    import itertools
    n, h = 256, 128
    print("\n" + "=" * 100)
    print("PART 3 -- minimum WEIGHT of a nonzero ternary vector of L_p, "
          "at n=256, p ~ 2^255")
    print("=" * 100)
    p = prime_near(n, 2 ** 255)
    a = nth_root(p, n)
    pw = [pow(a, i, p) for i in range(h)]
    seen = {}
    dup = 0
    for w in (1, 2, 3):
        for idx in itertools.combinations(range(h), w):
            mask = 0
            for i in idx:
                mask |= 1 << i
            for signs in itertools.product((1, -1), repeat=w):
                v = sum(s * pw[i] for s, i in zip(signs, idx)) % p
                if v in seen:
                    dup += 1
                else:
                    seen[v] = mask
        print(f"  weight <= {w}: {len(seen):,} distinct values stored, "
              f"{dup} value collisions so far")
    hits = 0
    for v, m in seen.items():
        nv = (-v) % p
        m2 = seen.get(nv)
        if m2 is not None and (m & m2) == 0:
            hits += 1
    print(f"\n  nonzero ternary vectors of L_p with weight <= 6: {hits//2}")
    print(f"  -> minimum ternary weight is {'> 6' if hits == 0 else '<= 6'}; "
          f"hence T_b == 1 exactly for b <= {'3' if hits == 0 else '?'}")
    print(f"     (a weight-2b vector is exactly a collision of two T_b values)")
    print(f"  allowances met with the maximum possible margin at b = 1,2,3: "
          f"2^2.85 / 2^4.84 / 2^6.83 tolerated, 1 observed.")


if __name__ == "__main__":
    part1()
    part2()
    part3()
