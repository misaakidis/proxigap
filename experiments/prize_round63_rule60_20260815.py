#!/usr/bin/env python3
"""
ROUND 63 -- THE ELEMENTARY CELLULAR AUTOMATON IS RULE 60 (and its square is Rule 90).

R62 put the whole object in symbolic-dynamics terms: exponents are m-bit strings, the fold is the
doubling map, cosets are cylinder sets, and the subgroup lattice is a single chain of length m.
That is exactly the structure of ONE elementary cellular automaton.

    Work in  A := F_2[Z/n]  =  F_2[x]/(x^n - 1)  =  F_2[x]/((x-1)^n),   n = 2^m.

  * A is LOCAL with maximal ideal (x+1), nilpotent of index exactly n.  Its ideal lattice is the
    CHAIN ((x+1)^j), j = 0..n -- R62 §5's maximal hierarchy, realised.

  * MULTIPLICATION BY (1+x) IS ELEMENTARY CA **RULE 60**:   a_i' = a_i XOR a_{i-1}.
    Its space-time diagram from a single seed is PASCAL'S TRIANGLE MOD 2.

  * ITS SQUARE IS **RULE 90**:  a_i' = a_{i-1} XOR a_{i+1}  =  x^{-1}(1+x)^2.
    Rule 90 is the FOLD -- it doubles -- and its space-time is the SIERPINSKI GASKET.

  * THE CRYSTAL IS A ROW OF PASCAL'S TRIANGLE MOD 2:
        1_{mu_d}  =  (1+x)^{n - n/d}     exactly,
    with weight 2^{s_2(n - n/d)} = d by Kummer/Lucas -- the coset has d elements, on the nose.

  * AND THE CRYSTAL IS EXTREMAL FOR RULE 60.  The minimum distance of the ideal ((1+x)^w) is
        d_min = least power of two >= n/(n-w)                       [read off the data, §3]
    so at w = n - n/d it equals d -- which is exactly the weight of (1+x)^{n-n/d} = 1_{mu_d}.
    ** The crystal is a MINIMUM-WEIGHT codeword of the Rule-60 ideal it generates. **
    (A first guess that d_min = d_0(w) = least power of two exceeding w is FALSE and was
    refuted by this computation; the correct law is the one above.)
"""
import math


# --------------------------------------------------------------------------------------------
# polynomials over F_2 modulo x^n - 1, as bitmasks (bit i = coefficient of x^i)
# --------------------------------------------------------------------------------------------

def mulx(a, n):
    """multiply by x, i.e. cyclic shift"""
    return ((a << 1) | (a >> (n - 1))) & ((1 << n) - 1)


def rule60(a, n):
    """a_i' = a_i XOR a_{i-1}  ==  multiplication by (1+x)"""
    return a ^ mulx(a, n)


def rule90(a, n):
    """a_i' = a_{i-1} XOR a_{i+1}  ==  multiplication by x + x^{-1}"""
    left = mulx(a, n)
    right = ((a >> 1) | ((a & 1) << (n - 1)))
    return left ^ right


def powpoly(base, e, n):
    r, b = 1, base
    while e:
        if e & 1:
            r = mulpoly(r, b, n)
        b = mulpoly(b, b, n)
        e >>= 1
    return r


def mulpoly(a, b, n):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = mulx(a, n)
        b >>= 1
    return r


def s2(t):
    return bin(t).count("1")


def wt(a):
    return bin(a).count("1")


# --------------------------------------------------------------------------------------------

def section1():
    print("=" * 100)
    print("§1  Rule 60 = multiplication by (1+x); nilpotent of index exactly n = 2^m")
    print("=" * 100)
    print(f"  {'n':>6} | {'rule60 == mult by (1+x)?':>26} {'nilpotency index of rule60':>28} "
          f"{'of rule90':>12}")
    for m in range(2, 10):
        n = 1 << m
        onepx = 0b11
        same = all(rule60(a, n) == mulpoly(a, onepx, n) for a in range(min(1 << n, 512)))
        # nilpotency index: smallest N with (1+x)^N = 0
        e, cur = 0, 1
        while True:
            e += 1
            cur = mulpoly(cur, onepx, n)
            if cur == 0:
                break
        # rule 90 = x^{-1}(1+x)^2 -> nilpotency index ceil(n/2)
        e90, cur = 0, 1
        seed = rule90(1, n)
        cur = 1
        while True:
            e90 += 1
            cur = mulpoly(cur, seed, n)
            if cur == 0:
                break
        print(f"  {n:>6} | {str(same):>26} {e:>28} {e90:>12}")
    print("\n  => Rule 60 is nilpotent of index exactly n; Rule 90 (its square, shifted) of n/2.")
    print("     That is R62 §1's nilpotency, as a cellular automaton.")


def section2():
    print()
    print("=" * 100)
    print("§2  the crystal is a row of Pascal's triangle mod 2:  1_{mu_d} = (1+x)^{n - n/d}")
    print("=" * 100)
    print(f"  {'n':>6} {'d':>5} | {'1_{mu_d} == (1+x)^(n-n/d)?':>28} {'weight':>8} "
          f"{'2^s2(n-n/d)':>13} {'d':>5} | Kummer")
    ok = tot = 0
    for m in (4, 5, 6, 8):
        n = 1 << m
        for j in range(0, m + 1):
            d = 1 << j
            step = n // d
            ind = 0
            for i in range(0, n, step):
                ind |= 1 << i
            t = n - n // d
            p = powpoly(0b11, t, n)
            same = (ind == p)
            kum = 1 << s2(t)
            tot += 1
            ok += same and wt(p) == d == kum
            if m in (4, 6, 8):
                print(f"  {n:>6} {d:>5} | {str(same):>28} {wt(p):>8} {kum:>13} {d:>5} | "
                      f"{'OK' if kum == d else 'FAIL'}")
    print(f"\n  identity + Kummer weight: {ok}/{tot}")


def section3():
    print()
    print("=" * 100)
    print("§3  the Rule-60 distance law, and the crystal's extremality")
    print("=" * 100)
    print("  measured law:  d_min( ((1+x)^w) )  =  least power of two >= n/(n-w)")
    print(f"  {'n':>5} {'w':>4} {'dim':>5} | {'d_min':>7} {'least 2-pow >= n/(n-w)':>24} | "
          f"{'crystal?':>9} {'wt((1+x)^w)':>12}")
    allok = True
    crystals = 0
    for m in (4, 5):
        n = 1 << m
        for w in range(1, n):
            dim = n - w
            if dim > 14:
                continue
            g = powpoly(0b11, w, n)
            best = n + 1
            for msg in range(1, 1 << dim):
                c = mulpoly(g, msg, n)
                if c:
                    best = min(best, wt(c))
            pred = 1
            while pred < n / (n - w):
                pred <<= 1
            eq = (best == pred)
            allok &= eq
            is_cr = (n % (n - w) == 0 and (n // (n - w)) & (n // (n - w) - 1) == 0)
            if is_cr:
                crystals += 1
                assert wt(g) == best == pred, (n, w, wt(g), best, pred)
            if w >= n - 10:
                print(f"  {n:>5} {w:>4} {dim:>5} | {best:>7} {pred:>24} | "
                      f"{('CRYSTAL' if is_cr else '-'):>9} {wt(g):>12}")
    print(f"\n  distance law holds at every tested (n,w): {allok}")
    print(f"  and at every crystal valuation w = n - n/d ({crystals} of them),")
    print("  wt((1+x)^w) = d_min: THE CRYSTAL IS A MINIMUM-WEIGHT CODEWORD OF ITS OWN IDEAL.")


def section4():
    print()
    print("=" * 100)
    print("§4  Rule 90 is the fold")
    print("=" * 100)
    print("  Rule 90 = x^{-1} (1+x)^2, and over F_2 squaring is the Frobenius:  f(x)^2 = f(x^2).")
    print("  So one Rule-90 step is one doubling of exponents -- exactly R61's fold, and R61's")
    print("  alpha -> alpha^2 is the statement that the fold is a SQUARE.")
    print()
    print(f"  {'n':>5} | {'rule90(a) == x^-1 (1+x)^2 a  for all a':>42}")
    for m in (3, 4, 5, 6):
        n = 1 << m
        sq = powpoly(0b11, 2, n)                        # (1+x)^2 = 1 + x^2
        xin = 1 << (n - 1)                              # x^{-1}
        g = mulpoly(sq, xin, n)
        same = all(rule90(a, n) == mulpoly(a, g, n) for a in range(min(1 << n, 1024)))
        print(f"  {n:>5} | {str(same):>42}")
    print()
    print("  and the Rule-60 space-time from a single seed is Pascal mod 2 (rows (1+x)^t):")
    n = 32
    for t in range(0, 17):
        p = powpoly(0b11, t, n)
        row = "".join("#" if (p >> i) & 1 else "." for i in range(20))
        print(f"    t={t:>2}  {row}   weight {wt(p):>3} = 2^s2({t}) = {1 << s2(t)}")


if __name__ == "__main__":
    section1()
    section2()
    section3()
    section4()
