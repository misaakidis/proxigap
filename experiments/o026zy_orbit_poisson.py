#!/usr/bin/env python3
"""o026zy -- accident counts of the smooth domain against two controls: normal in the mean, clumped by rotation.

Harness for notes/INDEPENDENT_TWO_KINDS_CENSUS_20261116.md section 8.  Runtime about 1 minute
(numpy, seeded).  For a prime p = 1 mod 32 count the nonzero c in {-1,0,1}^16 with
sum c_b v_b = 0 mod p, for (a) v_b = omega^b, omega of order 32; (b) 16 random residues;
(c) v_b = g^b with g random.  Expected count (3^16 - 1)/p in each case.

Claims encoded by the asserts ([M], 400 primes per range, each range seeded with 5).
Range A, primes from 400033 (expected 97.7 per prime): totals 40640, 38990, 38372 against 39099.9;
   primes with no relation 13, 0, 0.
Range B, primes from 20000033 (expected 2.1 per prime): totals 672, 818, 892 against 858.6;
   primes with no relation 379, 141, 198, against exp(-E/32) = 0.94 and exp(-E/2) = 0.34 of 400
   for relations arriving in bundles of 32 and of 2.

The prize is not proved.
"""
import numpy as np

def isprime(p): return all(p % q for q in range(2, int(p**.5) + 1))
h = 8
grid = np.stack(np.meshgrid(*[np.arange(-1, 2)] * h, indexing="ij"), -1).reshape(-1, h).astype(np.int64)
def count(v, p):
    v = np.array(v, dtype=np.int64)
    L = (grid @ v[:h]) % p; R = (-(grid @ v[h:])) % p
    Rs = np.sort(R)
    return int((np.searchsorted(Rs, L, "right") - np.searchsorted(Rs, L, "left")).sum()) - 1     # minus the zero vector
def root(p):
    for g in range(2, p):
        r = pow(g, (p - 1) // 32, p)
        if pow(r, 16, p) == p - 1: return r


def run(lo, cnt, rng):
    ps = [p for p in range(lo - lo % 32 + 1, lo + 10 ** 7, 32) if isprime(p)][:cnt]
    tot = {"smooth": 0, "random": 0, "geometric": 0}
    zero = {"smooth": 0, "random": 0, "geometric": 0}
    exp = 0.0
    for p in ps:
        w = root(p)
        exp += (3 ** 16 - 1) / p
        c = {"smooth": count([pow(w, b, p) for b in range(16)], p),
             "random": count([int(x) for x in rng.integers(1, p, 16)], p)}
        g = int(rng.integers(2, p))
        c["geometric"] = count([pow(g, b, p) for b in range(16)], p)
        for k in tot:
            tot[k] += c[k]
            zero[k] += c[k] == 0
    return tot, zero, exp


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    tot, zero, exp = run(400000, 400, rng)
    assert (tot["smooth"], tot["random"], tot["geometric"]) == (40640, 38990, 38372), tot
    assert (zero["smooth"], zero["random"], zero["geometric"]) == (13, 0, 0) and abs(exp - 39099.9) < 0.1
    print("A ", tot, zero, round(exp, 1))
    rng = np.random.default_rng(5)          # each range is seeded separately
    tot, zero, exp = run(20000000, 400, rng)
    assert (tot["smooth"], tot["random"], tot["geometric"]) == (672, 818, 892), tot
    assert (zero["smooth"], zero["random"], zero["geometric"]) == (379, 141, 198) and abs(exp - 858.6) < 0.1
    print("B ", tot, zero, round(exp, 1))
    print("PASS")
