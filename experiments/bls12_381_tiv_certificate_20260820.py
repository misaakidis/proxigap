"""ROUND 417: run the TIV certificate against BLS12-381's actual scalar field, not a
generic/illustrative prime. Two independent checks:
 (1) the Weight-Floor Corollary (404-D) evaluated against the literal modulus: p > (n/4)^(n/4)
     => N_0(p) = 0 unconditionally. Finds the exact 2-power crossover for this field.
 (2) a direct meet-in-the-middle search for a nonzero ternary eps in {0,+-1}^(n/2), weight
     <= n/4, with sum_i eps_i * zeta^i == 0 (mod r), for a genuine primitive n-th root zeta
     of unity mod r -- exhaustive over the ternary weight-<=n/4 space, so a CLEAN result is a
     certificate for that (n, r), not a heuristic. Feasible up to n = 64 in this environment
     (n = 128 already covered unconditionally by (1); half = 3^32 is out of MITM reach).

R1 (LANDING_DIGITAL.md Sec 12): only test n a power of two. The primitive-root order check
below (`z^(n/2) != 1 => ord(z) == n`) is valid ONLY for 2-power n -- see the note's Sec 4 for
the near-miss this produced at n = 48 during development.
"""
import math
import random
import sys
import time

import sympy

r = 52435875175126190479447740508185965837690552500527637822603658699938581184513


def check_field():
    assert sympy.isprime(r), "modulus is not prime"
    assert r.bit_length() == 255
    m = r - 1
    v2 = 0
    while m % 2 == 0:
        m //= 2
        v2 += 1
    assert v2 == 32, f"expected 2-adicity 32, got {v2}"
    return v2


def floor_crossover_table(ks=range(2, 10)):
    log2r = math.log2(r)
    rows = []
    for k in ks:
        n = 2 ** k
        x = n // 4
        thresh = x * math.log2(x) if x > 1 else 0.0
        rows.append((n, x, thresh, thresh < log2r))
    return rows


def find_primitive_root(n, p, tries=200):
    """n MUST be a power of two -- see module docstring / note Sec 4."""
    assert n & (n - 1) == 0, "n must be a power of two (R1)"
    assert (p - 1) % n == 0
    e = (p - 1) // n
    for _ in range(tries):
        a = random.randrange(2, p - 1)
        z = pow(a, e, p)
        if z == 1:
            continue
        if pow(z, n // 2, p) == 1:
            continue
        return z
    raise RuntimeError("no primitive root found")


def half_table(zs, budget, mod):
    states = [(0, 0)]
    for zi in zs:
        new_states = []
        for s, w in states:
            new_states.append((s, w))
            if w + 1 <= budget:
                new_states.append(((s + zi) % mod, w + 1))
                new_states.append(((s - zi) % mod, w + 1))
        states = new_states
    best = {}
    for s, w in states:
        if s not in best or w < best[s]:
            best[s] = w
    return best, states


def tiv_certificate(n, verbose=True):
    d = n // 2
    budget = n // 4
    zeta = find_primitive_root(n, r)
    assert pow(zeta, n, r) == 1 and pow(zeta, n // 2, r) == r - 1
    powers = [pow(zeta, i, r) for i in range(d)]
    half = d // 2
    L, R = powers[:half], powers[half:]
    t0 = time.time()
    left, _ = half_table(L, budget, r)
    t1 = time.time()
    _, right_states = half_table(R, budget, r)
    t2 = time.time()
    hit = None
    for sR, wR in right_states:
        need = (-sR) % r
        wl = left.get(need)
        if wl is not None and 0 < wl + wR <= budget:
            hit = (wl, wR)
            break
    t3 = time.time()
    if verbose:
        print(f"n={n:4d} d={d:4d} budget={budget:4d} left_build={t1-t0:.2f}s "
              f"right_build={t2-t1:.2f}s search={t3-t2:.2f}s -> "
              f"{'VIOLATION ' + str(hit) if hit else 'CLEAN (TIV false, N_0(r)=0)'}")
    return hit is None


if __name__ == "__main__":
    v2 = check_field()
    print(f"r bit_length={r.bit_length()} log2(r)={math.log2(r):.6f} 2-adicity(r-1)={v2} prime=True")
    print("\nfloor crossover (404-D):")
    for n, x, thresh, ok in floor_crossover_table():
        print(f"  n={n:5d} x=n/4={x:4d} threshold={thresh:8.3f} bits  holds? {ok}")
    ns = [int(a) for a in sys.argv[1:]] or [16, 32, 64]
    random.seed(12345)
    print("\ndirect MITM certificates:")
    for n in ns:
        tiv_certificate(n)
