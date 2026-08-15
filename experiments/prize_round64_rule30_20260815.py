#!/usr/bin/env python3
"""
ROUND 64 -- IS IT RULE 30?  A decisive check over all 256 elementary cellular automata.

R63 identified Rule 60 (= multiplication by 1+x) as the automaton of the crystal.  Rule 30 is the
opposite kind of object: NONLINEAR (a_i' = a_{i-1} XOR (a_i OR a_{i+1})), left-permutive, class 3,
Wolfram's random-number generator and the subject of his Rule 30 Prize.

The question is whether Rule 30 is anywhere in this problem.  This script settles it by brute force
over all 256 rules, on three tests:

  §1  ADDITIVITY.  Our indicator functions live in a RING and the fold is a RING MAP, so whatever
      automaton describes them must be F_2-linear.  Which of the 256 are?

  §2  DOES IT PRESERVE THE CRYSTAL?  Which rules map every coset indicator 1_{mu_d} to another
      coset indicator (or fix it)?  The crystal family is the object; a rule that destroys it is
      not describing our dynamics.

  §3  ENTROPY / SCRAMBLING.  Measure what each rule does to structure: the linear complexity of the
      centre column, and whether a single seed's orbit is nilpotent or persistent.  This is the
      quantity R62 §1 says the domain fails to supply.
"""
import itertools


def step(rule, a, n):
    """one synchronous ECA step on a cyclic lattice of n cells, a as a bitmask"""
    out = 0
    for i in range(n):
        l = (a >> ((i - 1) % n)) & 1
        c = (a >> i) & 1
        r = (a >> ((i + 1) % n)) & 1
        if (rule >> ((l << 2) | (c << 1) | r)) & 1:
            out |= 1 << i
    return out


def is_additive(rule, n=8, trials=64):
    """F(a XOR b) == F(a) XOR F(b) and F(0) == 0"""
    if step(rule, 0, n) != 0:
        return False
    import random
    rng = random.Random(0)
    for _ in range(trials):
        a = rng.randrange(1 << n)
        b = rng.randrange(1 << n)
        if step(rule, a ^ b, n) != (step(rule, a, n) ^ step(rule, b, n)):
            return False
    return True


def cosets(n):
    out = {}
    d = 1
    while d <= n:
        step_ = n // d
        m = 0
        for i in range(0, n, step_):
            m |= 1 << i
        out[d] = m
        d *= 2
    return out


def preserves_crystal(rule, n):
    """does the rule send every coset indicator to a coset indicator (incl. 0)?"""
    cs = set(cosets(n).values()) | {0}
    # allow cyclic shifts of a coset, i.e. any coset of any subgroup
    allc = {0}
    d = 1
    while d <= n:
        stp = n // d
        base = 0
        for i in range(0, n, stp):
            base |= 1 << i
        for sh in range(stp):
            allc.add(((base << sh) | (base >> (n - sh))) & ((1 << n) - 1) if sh else base)
        d *= 2
    for c in cs:
        if step(rule, c, n) not in allc:
            return False
    return True


def orbit_fate(rule, n, seed=1, cap=4096):
    """from a single seed: does the orbit die (nilpotent), or cycle, and how long?"""
    seen = {}
    a, t = seed, 0
    while t < cap:
        if a == 0:
            return ("dies", t)
        if a in seen:
            return ("cycle", t - seen[a])
        seen[a] = t
        a = step(rule, a, n)
        t += 1
    return ("long", cap)


def centre_column(rule, n, steps):
    a = 1 << (n // 2)
    bits = []
    for _ in range(steps):
        bits.append((a >> (n // 2)) & 1)
        a = step(rule, a, n)
    return bits


def linear_complexity(bits):
    """Berlekamp-Massey over F_2 -- the length of the shortest LFSR generating the sequence."""
    n = len(bits)
    C = [0] * n
    B = [0] * n
    C[0] = B[0] = 1
    L, m, b = 0, -1, 1
    for N in range(n):
        d = bits[N]
        for i in range(1, L + 1):
            d ^= C[i] & bits[N - i]
        if d:
            T = C[:]
            for i in range(0, n - (N - m)):
                C[i + N - m] ^= B[i]
            if L <= N // 2:
                L, m, B = N + 1 - L, N, T
    return L


def main():
    n = 16
    print("=" * 100)
    print("§1  which of the 256 elementary CAs are F_2-LINEAR (additive)?")
    print("=" * 100)
    add = [r for r in range(256) if is_additive(r, n=8)]
    print(f"  additive rules: {add}")
    print(f"  Rule 60 additive?  {60 in add}      Rule 90 additive?  {90 in add}")
    print(f"  Rule 30 additive?  {30 in add}      Rule 110 additive? {110 in add}")
    print()
    print("  Our indicator functions live in the ring F_2[Z/n] and the fold is a RING MAP")
    print("  (Frobenius).  So the automaton describing them MUST be additive.")
    print("  ** Rule 30 is not additive, so it cannot be our automaton. **")

    print()
    print("=" * 100)
    print("§2  which rules preserve the crystal family (cosets -> cosets)?")
    print("=" * 100)
    keep = [r for r in range(256) if preserves_crystal(r, n)]
    print(f"  rules preserving the coset family at n = {n}: {keep}")
    print(f"  Rule 60 in?  {60 in keep}      Rule 90 in?  {90 in keep}      "
          f"Rule 30 in?  {30 in keep}")

    print()
    print("=" * 100)
    print("§3  scrambling: orbit fate and the linear complexity of the centre column")
    print("=" * 100)
    print(f"  {'rule':>6} {'additive':>9} {'keeps crystal':>14} {'orbit from a single seed':>26} "
          f"{'lin. complexity of centre col (64 bits)':>40}")
    for r in (60, 90, 150, 102, 170, 204, 30, 45, 110, 105):
        n2 = 129                                    # odd, to avoid the 2-power nilpotency
        fate, val = orbit_fate(r, n2, seed=1 << 64, cap=2000)
        lc = linear_complexity(centre_column(r, n2, 64))
        print(f"  {r:>6} {str(r in add):>9} {str(r in keep):>14} "
              f"{(fate + ' ' + str(val)):>26} {lc:>40}")
    print()
    print("  A linear complexity near n/2 = 32 means the sequence looks random to an LFSR;")
    print("  a small one means it is generated by a short linear recurrence.")


if __name__ == "__main__":
    main()
