#!/usr/bin/env python3
"""
NS1003 section 65 -- the spectral gap theorem on a cyclic 2-group (shell closure), machine-checked.

For f : Z/n -> Q, n = 2^m, with fhat(i) = sum_t f(t) zeta^{it} in Z[zeta_n]:
  (shell closure)  fhat(i) = 0  ==>  fhat(b i) = 0 for every odd b,   [Galois: sigma_b fhat(i) = fhat(b i)]
so the zero set of fhat is a union of 2-adic shells {i : v_2(i) = s}.  Consequently
  (gap theorem)  if fhat vanishes on a consecutive of a frequencies anywhere, then f is invariant under
                 translation by n/2^{floor(log2 a)}  (every shell s with 2^{s+1} <= a is hit),
                 and by n/2^{floor(log2 a)+1} if the window contains a multiple of 2^{floor(log2 a)} of exact valuation.
This harness checks shell closure and the gap theorem exhaustively over all 0/1 functions at n = 16
and over samples of ternary functions at n = 16 and 0/1 functions at n = 32, for every window.
Validation only; the proof is Galois (or Lam-Leung plus the fold), five lines in the note.
"""
import itertools, random

def dft_zero_set(f, n):
    h = n//2; zeros = set()
    for i in range(n):
        v = [0]*h
        for t, c in enumerate(f):
            if c:
                e = (i*t) % n
                if e < h: v[e] += c
                else: v[e-h] -= c
        if not any(v): zeros.add(i)
    return zeros

def v2(x): return (x & -x).bit_length() - 1 if x else 10**9

def check(f, n):
    Z = dft_zero_set(f, n)
    # shell closure
    for i in Z:
        if i == 0: continue
        for b in range(1, n, 2):
            assert (b*i) % n in Z, ("shell closure", f, i, b)
    # gap theorem, every window
    for a in range(1, n//2 + 1):
        for j in range(n):
            window = [(j + r) % n for r in range(1, a+1)]
            if 0 in window: continue
            if all(i in Z for i in window):
                s = a.bit_length() - 1                      # floor(log2 a)
                M = 1 << s
                if any(v2(i) == s for i in window): M <<= 1
                period = n // M
                assert all(f[t] == f[(t + period) % n] for t in range(n)), ("gap theorem", f, j, a, M)
    return Z

def main():
    n = 16; nz = 0
    for bits in range(1 << n):
        f = [(bits >> t) & 1 for t in range(n)]
        Z = check(f, n); nz += bool(Z - {0})
    print(f"n = 16: all {1<<n} 0/1 functions -- shell closure and the gap theorem hold on every window; "
          f"{nz} functions have a nonzero spectral zero")
    rng = random.Random(20260908)
    for n, trials, vals, lab in ((16, 20000, (-1, 0, 1), "ternary"), (32, 5000, (0, 1), "0/1")):
        cnt = 0
        for _ in range(trials):
            f = [rng.choice(vals) for _ in range(n)]
            Z = check(f, n); cnt += bool(Z - {0})
        print(f"n = {n}: {trials} random {lab} functions -- shell closure and the gap theorem hold; {cnt} had a nonzero spectral zero")
    print("PASS")

if __name__ == "__main__":
    main()
