#!/usr/bin/env python3
r"""ROBUST delta*(k): many primes, FFT-fast Kloosterman, median (Theil-Sen) slopes.

Fixes the n=5 least-squares artifact of delta_star.py. Two separate measurements,
because |R_k(p)| ~ c_k * p^{1/2 + delta*(k)} factorizes:
  (1) delta*(k) := Theil-Sen p-exponent of |R_k(p)| at FIXED k, minus 1/2.
      dim_k is a p-independent prefactor, so a clean square-root cancellation gives
      p-exponent EXACTLY 1/2 => delta*=0, regardless of how big c_k is. This is the
      decisive self-averaging-in-p test.
  (2) c_k := median_p |R_k(p)|/sqrt(p), the k-growth of the prefactor: ~2^k=sqrt(dim)
      (square-root over the dimension, GOOD) vs ~4^k=dim (trivial/aligned wall).

R_k(p) = sum_t a_t^{2k} - (p-1) C_k,  a_t = Kl_p(t)/sqrt(p) = 2cos theta_t,
       = -tr(Frob|H^1_c(F^{tensor 2k}))/p^k  (F = Kloosterman, rank-2 USp(2)).

FFT Kloosterman: with g a primitive root, Kl(g^s) = (v conv v)[s], v[a]=psi(g^a),
cyclic length p-1 => all Kl(t) in O(p log p). Enables ~30 primes up to ~60000.
"""
import math
import numpy as np


def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True


def primitive_root(p):
    fac, n, q = [], p - 1, 2
    while q * q <= n:
        if n % q == 0:
            fac.append(q)
            while n % q == 0: n //= q
        q += 1
    if n > 1: fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g


def catalan(k):
    return math.comb(2 * k, k) // (k + 1)


def kloosterman_a_fft(p):
    """a_t = Kl_p(t)/sqrt(p) for all t, via Kl(g^s)=(v conv v)[s], v[a]=psi(g^a)."""
    g = primitive_root(p)
    m = p - 1
    ga = np.empty(m, dtype=np.int64)
    x = 1
    for a in range(m):
        ga[a] = x
        x = x * g % p
    v = np.exp(2j * math.pi * ga / p)
    V = np.fft.fft(v)
    conv = np.fft.ifft(V * V)          # cyclic auto-convolution length p-1
    a = conv.real / math.sqrt(p)       # Kl is real
    return np.clip(a, -2.0, 2.0)


def theil_sen(xs, ys):
    """median of pairwise slopes (robust to scatter)."""
    sl = []
    n = len(xs)
    for i in range(n):
        for j in range(i + 1, n):
            if xs[j] != xs[i]:
                sl.append((ys[j] - ys[i]) / (xs[j] - xs[i]))
    sl.sort()
    return sl[len(sl) // 2]


if __name__ == "__main__":
    PRIMES = [p for p in range(1009, 60000) if is_prime(p)][::1]
    # take ~30 spread across the range (log-uniform)
    idx = np.unique(np.geomspace(1, len(PRIMES), 30).astype(int) - 1)
    PRIMES = [PRIMES[i] for i in idx]
    KMAX = 12
    print("=" * 78)
    print(f"ROBUST delta*(k): {len(PRIMES)} primes p in [{PRIMES[0]},{PRIMES[-1]}], "
          f"Theil-Sen slopes")
    print("delta*(k)=0 => sqrt-cancellation in p (self-averaging at that depth).")
    print("=" * 78)
    A = {p: kloosterman_a_fft(p) for p in PRIMES}
    print(f"{'k':>3} {'delta*(k)':>10} {'c_k=med|R|/sqrtp':>16} {'c_k/2^k':>9} "
          f"{'c_k/4^k':>9}  note")
    for k in range(1, KMAX + 1):
        Ck = catalan(k)
        xs, ys, ratios = [], [], []
        for p in PRIMES:
            R = float((A[p] ** (2 * k)).sum()) - (p - 1) * Ck
            xs.append(math.log(p)); ys.append(math.log(abs(R) + 1e-9))
            ratios.append(abs(R) / math.sqrt(p))
        slope = theil_sen(xs, ys)
        dstar = slope - 0.5
        ck = float(np.median(ratios))
        note = ""
        # is k ~ log p for this prime range? critical depth ~ ln(p)
        kcrit = math.log(PRIMES[len(PRIMES)//2])
        if abs(k - kcrit) < 1.0:
            note = "<= CRITICAL DEPTH (k ~ log p)"
        print(f"{k:>3} {dstar:>+10.3f} {ck:>16.2f} {ck/2**k:>9.3f} {ck/4**k:>9.4f}  {note}")
    print(f"\ncritical depth k ~ log p ~ {math.log(PRIMES[len(PRIMES)//2]):.1f} "
          f"(median prime {PRIMES[len(PRIMES)//2]})")
    print("READINGS:")
    print(" * delta*(k) ~ 0 across k (incl. critical depth) => self-averaging in p holds")
    print("   at all measured depths => the p-uniformity of PF4 is empirically supported.")
    print(" * c_k/2^k bounded (not growing) => c_k ~ 2^k = sqrt(dim): square-root over")
    print("   the dimension. c_k/4^k -> 0 confirms FAR below the trivial wall.")
    print(" * If instead c_k/2^k GROWS toward 2^k (c_k ~ 4^k), the pieces ALIGN = wall.")
