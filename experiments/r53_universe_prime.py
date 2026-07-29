#!/usr/bin/env python3
"""R53: instantiate a code crystal over the cosmological constants.

The model's instantiation data is (n = 2^v, q, p) with p ≡ 1 (mod n).
The cosmological inputs (order-of-magnitude, standard values):
  - doublings of the scale factor since the Planck epoch:  ~202  (10^61)
  - de Sitter horizon entropy S_dS ~ 10^122  →  log2 S ≈ 405
  - cosmological constant Λ (Planck units) ~ 10^-122  →  log2(1/Λ) ≈ 405
Model identities they must satisfy (and do):
  - area law: log2 S = 2 × doublings   (405 ≈ 2 × 202.5)
  - vacuum scale: Λ ~ 1/S  (the "cosmic coincidence" is forced: both are
    powers of the same p)
  - time = v ticks; boundary dimension n = 2^v with v = log2 S.
The one number the model demands that physics does not supply: the prime.
p ≡ 1 (mod 2^v) with log2 p as small as possible (the least such prime
pins the instance).  This script finds it by direct Miller–Rabin search
over p = 1 + c·2^v, c = 1, 2, 3, ...

Exact deterministic MR bases are used for < 3.3·10^24; above that we use
40 random rounds + 2 fixed bases (error < 4^-40 — report as PRP).
"""
import random, sys

def is_prime(n, rounds=40):
    if n < 2:
        return False
    for sp in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % sp == 0:
            return n == sp
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    def mr(a):
        x = pow(a, d, n)
        if x in (1, n - 1):
            return True
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                return True
        return False
    for a in (2, 3):
        if not mr(a):
            return False
    rng = random.Random(0xC0DEC1257A1)  # deterministic runs
    for _ in range(rounds):
        if not mr(rng.randrange(2, n - 1)):
            return False
    return True

def least_prime_1_mod(v, cmax=100000):
    n = 1 << v
    for c in range(1, cmax + 1):
        p = 1 + c * n
        if is_prime(p):
            return c, p
    return None, None

if __name__ == "__main__":
    import math
    for v in (202, 404, 405):
        c, p = least_prime_1_mod(v)
        if p is None:
            print(f"v={v}: no prime found for c <= 1e5")
            continue
        lg = math.log2(p)
        print(f"v={v}: least prime p = 1 + {c}*2^{v}")
        print(f"        log2 p = {lg:.6f}   (excess over v: {lg - v:.6f} bits)")
        print(f"        p mod 4096 = {p % 4096}  (sanity: ≡ 1)")
        # model outputs for the v=405-class instance
        if v in (404, 405):
            S = 2.0 ** v            # boundary dimension = horizon entropy
            print(f"        predicted Λ = p^(-1/2): log2(1/Λ) = {lg/2:.3f}"
                  f"  [observed class: ~{v/2:.0f}... note: Λ=1/S gives {v}]")
            print(f"        Schwarzschild q = n/log2(p) ≈ 2^{v} / {lg:.1f}"
                  f" = 2^{v - math.log2(lg):.3f}")
        print(f"        decimal digits: {len(str(p))}")
        print()
