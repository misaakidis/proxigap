#!/usr/bin/env python3
"""
Absolute irreducibility of V_{m,w} = {x in A^{m-1} : e_j(1,x)=0, j=1..w} via Lang-Weil.

Cheap count.  Setting y = (x_2..x_m), the conditions e_j(1,y)=0 are equivalent to
e_j(y) = (-1)^j for j = 1..w.  So

    #V_{m,w}(F_p) = sum over monic f of degree m-1 with e_j(f) = (-1)^j (j<=w)
                    of  r(f) := #ordered root-tuples of f
                              = (m-1)! / prod_i k_i!   if f splits completely,  else 0.

There are exactly p^{m-1-w} such f, so the cost is p^{m-1-w} * O(p) -- cheap.

Lang-Weil: if V is absolutely irreducible of dimension d = m-1-w then
    | #V(F_p) - p^d | <= C(deg,d) p^{d-1/2}.
If V has c >= 2 absolutely irreducible components all defined over F_p, the ratio
tends to c; if the components are Galois-conjugate the ratio oscillates.
"""
import itertools, sys
from math import factorial
from sympy import isprime


def roots_with_mult(coeffs, p):
    """coeffs = [c_0..c_{k-1}] of monic X^k + c_{k-1}X^{k-1} + ... + c_0 (ascending)."""
    k = len(coeffs)
    out = []
    tot = 0
    for a in range(p):
        # evaluate and divide out
        v = 0
        # Horner on monic poly
        cs = coeffs[:] + [1]
        # multiplicity by repeated synthetic division
        mult = 0
        cur = cs[:]
        while len(cur) > 1:
            # evaluate cur at a
            acc = 0
            for c in reversed(cur):
                acc = (acc * a + c) % p
            if acc:
                break
            # synthetic division by (X - a)
            new = [0] * (len(cur) - 1)
            carry = 0
            for i in range(len(cur) - 1, 0, -1):
                new[i - 1] = (cur[i] + carry) % p
                carry = new[i - 1] * a % p
            cur = new
            mult += 1
        if mult:
            out.append((a, mult))
            tot += mult
    return out, tot


def count_V(m, w, p):
    k = m - 1                      # degree of f
    d = k - w                      # number of free coefficients = dim V
    # e_j(f) = (-1)^j for j = 1..w;  f = X^k - e_1 X^{k-1} + e_2 X^{k-2} - ...
    # coefficient of X^{k-j} is (-1)^j e_j.  So for j<=w the coefficient is
    # (-1)^j * (-1)^j = +1.  The remaining k-w coefficients are free.
    tot = 0
    for free in itertools.product(range(p), repeat=d):
        # ascending coefficient list c_0..c_{k-1}
        c = [0] * k
        for j in range(1, w + 1):
            c[k - j] = 1 % p
        for i, v in enumerate(free):
            c[d - 1 - i] = v
        rts, s = roots_with_mult(c, p)
        if s != k:
            continue
        r = factorial(k)
        for _, mu in rts:
            r //= factorial(mu)
        tot += r
    return tot


def main():
    print("=" * 96)
    print("Lang-Weil test for absolute irreducibility of V_{m,w}  (d = m-1-w, deg = w!)")
    print("ratio = #V(F_p) / p^d   ->  1  iff absolutely irreducible")
    print("=" * 96)
    # d = 1 only: the cost is p^d * O(p^2), so d >= 2 is out of reach at informative p.
    cases = [(4, 2), (5, 3), (6, 4), (7, 5), (8, 6)]
    primes = [101, 211, 401, 809, 1601]
    print(f"{'m':>3} {'w':>3} {'d':>3} {'deg':>4} | " +
          "  ".join(f"{'p='+str(p):>7}" for p in primes))
    for (m, w) in cases:
        d = m - 1 - w
        row = [f"{count_V(m, w, p)/p**d:.3f}" for p in primes]
        print(f"{m:>3} {w:>3} {d:>3} {factorial(w):>4} | " +
              "  ".join(f"{r:>7}" for r in row))
    print()
    print("WARNING.  A degree-w! curve has genus up to O((w!)^2), so the Weil error")
    print("2g*sqrt(p)/p is ~20/sqrt(p) at w=3 and ~1e4/sqrt(p) at w=5,6.  The rows for")
    print("w >= 4 are therefore INCONCLUSIVE at these primes -- they must not be read as")
    print("evidence for OR against absolute irreducibility.  Only w=2 is settled, and")
    print("that by the rank argument (Gram = (I+J)/2, rank m-1 >= 3), not numerically.")


if __name__ == '__main__':
    main()
