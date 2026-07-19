#!/usr/bin/env python3
"""Partial-coincidence strata on V: isolate permutation-diagonal vs remainder.

For non-paired: |S_perm|/p^{3/2}=O(1), |S_match - S_perm|/p^{5/2}=O(1).
For paired: |S_perm|/p^3 = O(1) dominates.
See notes/M4_betti_stability.md
"""
import cmath
import itertools
import math


def powmod(b, e, m):
    r = 1
    b %= m
    while e:
        if e & 1:
            r = r * b % m
        b = b * b % m
        e >>= 1
    return r


def find_gen(p):
    n = p - 1
    f, x, q = [], n, 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f):
            return g
    return 2


def run(p, d, J, Jp):
    assert (p - 1) % d == 0 and sum(J) % d == sum(Jp) % d
    prim = find_gen(p)
    tw = [cmath.exp(2j * math.pi * t / p) for t in range(p)]
    dlog = [0] * p
    pk = 1
    for m in range(p - 1):
        dlog[pk] = m
        pk = (pk * prim) % p

    def rho(j, x):
        return cmath.exp(2j * math.pi * j * dlog[x] / d)

    xs = list(range(1, p))
    # S_match and stratum sums via one pass over (F^x)^3 x (F^x)^3 with filter
    S_match = 0j
    S_perm = 0j          # b = σ(a) for some σ
    S_signed = 0j        # b_i = ε_i a_{σ(i)}, not pure perm
    S_single = 0j        # exactly one value-coincidence a_i = b_j, not on perm/signed
    S_double_force = 0j  # two coincidences (should collapse to signed)

    perms = list(itertools.permutations(range(3)))
    signs = list(itertools.product([-1, 1], repeat=3))

    for a in itertools.product(xs, repeat=3):
        qa = (a[0] * a[0] + a[1] * a[1] + a[2] * a[2]) % p
        ca = rho(J[0], a[0]) * rho(J[1], a[1]) * rho(J[2], a[2])
        for b in itertools.product(xs, repeat=3):
            if qa != (b[0] * b[0] + b[1] * b[1] + b[2] * b[2]) % p:
                continue
            chi = ca * (rho(Jp[0], b[0]) * rho(Jp[1], b[1]) * rho(Jp[2], b[2])).conjugate()
            term = chi * tw[(a[0] + a[1] + a[2] - b[0] - b[1] - b[2]) % p]
            S_match += term

            # classify
            is_perm = False
            is_signed = False
            for sigma in perms:
                if b[0] == a[sigma[0]] and b[1] == a[sigma[1]] and b[2] == a[sigma[2]]:
                    is_perm = True
                    break
            if not is_perm:
                for sigma in perms:
                    for eps in signs:
                        if eps == (1, 1, 1):
                            continue
                        ok = True
                        for i in range(3):
                            bi = (eps[i] * a[sigma[i]]) % p
                            if bi == 0 or b[i] != bi:
                                ok = False
                                break
                        if ok:
                            is_signed = True
                            break
                    if is_signed:
                        break

            # value coincidences count (unordered matching of values)
            a_vals = list(a)
            b_vals = list(b)
            n_coin = 0
            used = [False] * 3
            for i in range(3):
                for j in range(3):
                    if not used[j] and a_vals[i] == b_vals[j]:
                        used[j] = True
                        n_coin += 1
                        break

            if is_perm:
                S_perm += term
            elif is_signed:
                S_signed += term
            elif n_coin >= 2:
                S_double_force += term
            elif n_coin == 1:
                S_single += term

    S_rest = S_match - S_perm - S_signed - S_single - S_double_force
    paired = sorted(J) == sorted(Jp)
    print(f"p={p} d={d} J={J} Jp={Jp} paired={paired}")
    print(f"  |S_match|/p^2.5={abs(S_match)/p**2.5:.4f}")
    print(f"  |S_perm|/p^1.5={abs(S_perm)/p**1.5:.4f}  |S_perm|/p^3={abs(S_perm)/p**3:.4e}")
    print(f"  |S_signed|/p^1.5={abs(S_signed)/p**1.5:.4f}")
    print(f"  |S_single|/p^2={abs(S_single)/p**2:.4f}  (dim-4 Deligne)")
    print(f"  |S_double|/p^1.5={abs(S_double_force)/p**1.5:.4f}")
    print(f"  |S_generic|/p^2.5={abs(S_rest)/p**2.5:.4f}")
    print(flush=True)


if __name__ == "__main__":
    run(13, 4, (0, 0, 0), (0, 2, 2))
    run(13, 4, (0, 0, 0), (0, 0, 0))
    run(13, 3, (0, 0, 0), (0, 1, 2))
    run(17, 4, (0, 0, 0), (0, 2, 2))
    run(17, 4, (0, 1, 1), (0, 0, 2))
