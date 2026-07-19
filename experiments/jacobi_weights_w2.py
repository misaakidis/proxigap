#!/usr/bin/env python3
"""A2 door probe: same-k Gauss-factor counts for assembly monomials vs d.

RESULT (2026-07-19): maxN=12 for BOTH paired and non-paired, all tested d.
Digit-sum / per-term Stickelberger does NOT see the weight-5 gap.
See notes/a2_door_digit_weights.md.
"""
import itertools
import numpy as np


def digit_sum(e, p):
    e = e % (p - 1)
    return 0 if e == 0 else e


def run(p, d):
    assert (p - 1) % d == 0
    n, e_rho = p - 1, (p - 1) // d
    jset = list(range(min(d, 4)))
    tuples = list(itertools.product(jset, repeat=3))

    def M_exps(j, k):
        return (j * e_rho + 2 * k) % n, (-k) % n

    def N_at(J, Jp, k):
        N = 0
        for j in list(J) + list(Jp):
            e1, e2 = M_exps(j, k)
            N += (e1 != 0) + (e2 != 0)
        return N

    paired_max, non_max = [], []
    for J, Jp in itertools.product(tuples, repeat=2):
        if sum(J) % d != sum(Jp) % d:
            continue
        mx = max(N_at(J, Jp, k) for k in range(n))
        if sorted(J) == sorted(Jp):
            paired_max.append(mx)
        else:
            non_max.append(mx)
    print(f"p={p} d={d}: paired maxN={max(paired_max)}  "
          f"nonpaired maxN={max(non_max)}  gap={max(paired_max)-max(non_max)}")


if __name__ == "__main__":
    for d in (2, 3, 4, 5, 6, 10, 12, 15, 20, 30):
        if 60 % d == 0:
            run(61, d)
    for p, d in ((73, 8), (73, 9), (101, 10), (257, 16)):
        if (p - 1) % d == 0:
            run(p, d)
