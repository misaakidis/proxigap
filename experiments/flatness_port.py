#!/usr/bin/env python3
"""The flatness port to the dual ideal M -- what goes through and what does not.

THREE CLAIMS TO CHECK.

(A) PRECISION CORRECTION to notes/ORCH_the_diophantine_generic.md. That note said
    (DG)  <=>  E(x) > 0.2748  for all 0 != x in M.
    That is an OVERSTATEMENT. Since ||x|| = e^{E/2}|N(x)|^{1/m} and |N(x)| >= p^{m-1},
    the energy gap is SUFFICIENT for (DG) but not necessary: a vector with |N| well
    above p^{m-1} can satisfy (DG) with small E. The measured criterion (the ratio
    ||x||/p^{(m-1)/m} > 1.1473) is the real one and is what was measured exactly, so
    NO CONCLUSION CHANGES -- only the "<=>" becomes "<=".

(B) THE AUTOCORRELATION DICHOTOMY (new). For x in M, x*conj(x) = 0 in R/pR:
    its component at the root w^b is X(w^b) X(w^{-b}), which needs b = -1 AND -b = -1
    simultaneously, impossible for m >= 2. Hence p divides EVERY negacyclic
    autocorrelation A(d) of x, including A(0) = ||x||^2. Therefore
         either A(d) = 0 for all d != 0 (x perfectly flat), or sigma^2 >= p^2.

(C) FLAT ELEMENTS OF M ARE LONG (new). If x is perfectly flat then x*conj(x) = c in Z,
    so x^2/c has all conjugates of modulus 1 and is an algebraic integer, hence by
    Kronecker a root of unity: x^2 = c*zeta^j, i.e. x is a monomial d*zeta^i (up to the
    square-root case). A monomial lies in M only if p^{m-1} | d^m, i.e. v_p(d) >= 1-1/m,
    i.e. p | d. So ||x|| = d >= p, giving ratio >= p^{1/m} = 3.9175 -- FAR above 1.1473.

    => No violator of (DG) is perfectly flat. The extremal case is KILLED.
    But (B) then only gives sigma^2 >= p^2, while a violator has mean ||x||^2 ~ p^2,
    so the RELATIVE variance is only >= p^{-2}: the bound on E is ~p^{-2+4/m}, useless.
    The flatness port therefore kills the extremal case and leaves NEAR-flat open.
"""
import numpy as np
from math import log, sqrt, pi, gcd


def isprime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def gen_order(p, u):
    for a in range(2, p):
        w = pow(a, (p - 1) // u, p)
        if pow(w, u // 2, p) != 1:
            return w
    raise RuntimeError


def negacyc_autocorr(x, m):
    """A(d) = coefficient of X^d in x * conj(x) in Z[X]/(X^m+1)."""
    xb = [x[0]] + [-x[m - i] for i in range(1, m)]      # conjugate: X -> X^{-1}
    out = [0] * m
    for i in range(m):
        for j in range(m):
            k = i + j
            s = 1
            if k >= m:
                k -= m
                s = -1
            out[k] += s * x[i] * xb[j]
    return out


def main():
    print("(B) DOES p DIVIDE EVERY AUTOCORRELATION OF EVERY x IN M?")
    print(f"  {'m':>3} {'p':>6} {'cosets tested':>14} {'all A(d) = 0 mod p':>20}")
    for m, ps in ((4, [17, 41, 73]), (8, [17, 97, 113]), (16, [97, 193])):
        for p in ps:
            if not isprime(p) or (p - 1) % (2 * m):
                continue
            w = gen_order(p, 2 * m)
            om = [pow(w, i, p) for i in range(m)]
            ok, tested = True, 0
            for j in range(1, min(p, 400)):
                x = [(j * o) % p for o in om]
                x = [c - p if c > p // 2 else c for c in x]
                A = negacyc_autocorr(x, m)
                tested += 1
                if any(a % p for a in A):
                    ok = False
                    break
            print(f"  {m:>3} {p:>6} {tested:>14} {str(ok):>20}")

    print("\n(C) ARE THERE SHORT FLAT VECTORS IN M?  (flat := A(d)=0 for all d != 0)")
    print(f"  {'m':>3} {'p':>6} {'#flat found':>12} {'min ||x|| flat':>15} "
          f"{'p':>8} {'ratio vs floor':>15} {'threshold':>10}")
    for m, ps in ((4, [17, 41, 73]), (8, [17, 97, 113])):
        for p in ps:
            if not isprime(p) or (p - 1) % (2 * m):
                continue
            w = gen_order(p, 2 * m)
            om = [pow(w, i, p) for i in range(m)]
            flats, best = 0, None
            for j in range(1, p):
                x = [(j * o) % p for o in om]
                x = [c - p if c > p // 2 else c for c in x]
                A = negacyc_autocorr(x, m)
                if all(a == 0 for a in A[1:]):
                    flats += 1
                    n2 = sum(c * c for c in x)
                    if best is None or n2 < best:
                        best = n2
            floor = p ** ((m - 1) / m)
            if best is None:
                print(f"  {m:>3} {p:>6} {0:>12} {'--':>15} {p:>8} {'--':>15} "
                      f"{1.1473:>10.4f}")
            else:
                print(f"  {m:>3} {p:>6} {flats:>12} {sqrt(best):>15.2f} {p:>8} "
                      f"{sqrt(best)/floor:>15.4f} {1.1473:>10.4f}")

    print("\n(B) CONSEQUENCE, PRICED AT THE PRIZE RUNG")
    m, l2p = 128, 252.15
    print(f"  a non-flat x in M has sigma^2 >= p^2 (autocorrelations are multiples of p)")
    print(f"  a (DG) VIOLATOR would have ||x||^2 <= 1.1473^2 p^{{2(m-1)/m}} ~ p^2")
    print(f"  so its RELATIVE variance is only sigma^2/mean^2 >= p^-2 = 2^{-2*l2p:.0f}")
    print(f"  Cartwright-Field then gives E >~ p^{{-2+4/m}}/(2m) = 2^{-2*l2p+4*l2p/m:.0f}"
          f" -- against the needed 0.2748.")
    print(f"  VERDICT: the dichotomy KILLS the extremal (perfectly flat) case outright,")
    print(f"  and is ~{2*l2p:.0f} bits too weak to reach the near-flat case.")


if __name__ == "__main__":
    main()
