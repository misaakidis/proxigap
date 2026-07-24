#!/usr/bin/env python3
r"""THE FINAL delta*: the self-averaging discrepancy exponent.

By Grothendieck-Lefschetz, for the rank-2 USp(2) (Kloosterman) sheaf F with
a_t = tr(Frob_t|F)/sqrt(p) = 2 cos theta_t, the multiplicity-weighted sum over the
Sym pieces IS the raw tensor moment:
    tr H^1_c(F^{tensor 2k}) / p^k  =  -( sum_t a_t^{2k}  -  (p-1) C_k )  =:  -R_k(p),
where C_k = Catalan = the Sato-Tate mean of a^{2k}. R_k(p) is the fluctuation whose
cancellation is PF4. Define
    delta*(k) := limsup_p  ( log|R_k(p)| - (1/2) log p ) / log p ,
so |R_k(p)| ~ p^{1/2 + delta*}. delta*=0 <=> square-root cancellation <=> FULL
self-averaging (worst-case = typical up to logs = capacity); delta*>0 = poly gap;
the trivial/wall bound is |R_k| <= dim*p ~ 4^k * p, i.e. delta* <= 1/2 with a 4^k
constant. We MEASURE delta*(k) for k up to ~log p.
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


def catalan(k):
    return math.comb(2 * k, k) // (k + 1)


def kloosterman_a(p):
    """a_t = Kl_p(t)/sqrt(p) in [-2,2], for t in F_p^x (real)."""
    x = np.arange(1, p, dtype=np.int64)
    xinv = np.array([pow(int(v), p - 2, p) for v in x], dtype=np.int64)
    a = np.empty(p - 1)
    twpi = 2 * math.pi / p
    for i, t in enumerate(range(1, p)):
        ph = (x + t * xinv) % p
        a[i] = np.cos(twpi * ph).sum() * 2.0 / math.sqrt(p)  # Kl real; *? see note
    # NOTE: sum cos(2pi ph/p) over x already = Re(Kl); Kl=sum exp, real part = full.
    return a


def kloosterman_a_fast(p):
    x = np.arange(1, p, dtype=np.int64)
    xinv = np.array([pow(int(v), p - 2, p) for v in x], dtype=np.int64)
    twpi = 2 * math.pi / p
    # matrix of phases (x + t*xinv) mod p ; sum over x of exp
    a = np.empty(p - 1)
    for i, t in enumerate(range(1, p)):
        ph = (x + t * xinv) % p
        a[i] = np.exp(1j * twpi * ph).sum().real / math.sqrt(p)
    return a


if __name__ == "__main__":
    PRIMES = [p for p in [521, 1031, 2053, 4099, 8209] if is_prime(p)]
    KMAX = 9
    print("=" * 76)
    print("delta*: |R_k(p)| = |sum_t a_t^{2k} - (p-1)C_k| ~ p^{1/2+delta*}")
    print("delta*=0 <=> sqrt-cancellation <=> full self-averaging (capacity).")
    print("=" * 76)
    A = {p: kloosterman_a_fast(p) for p in PRIMES}
    Rows = {}
    print(f"{'k':>2} " + "".join(f"{'p='+str(p):>11}" for p in PRIMES) +
          f"  {'delta*(k)':>9}")
    for k in range(1, KMAX + 1):
        Ck = catalan(k)
        rk = {}
        for p in PRIMES:
            a2k = (A[p] ** (2 * k)).sum()
            R = a2k - (p - 1) * Ck
            rk[p] = abs(R)
        # fit log|R| = (1/2+delta*) log p + c  -> delta* = slope - 1/2
        xs = [math.log(p) for p in PRIMES]
        ys = [math.log(rk[p] + 1e-9) for p in PRIMES]
        n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        dstar = slope - 0.5
        Rows[k] = dstar
        print(f"{k:>2} " + "".join(f"{rk[p]/math.sqrt(p):>11.2f}" for p in PRIMES) +
              f"  {dstar:>+9.3f}")
    print("\n(columns = |R_k(p)|/sqrt(p); bounded across p => delta*~0 at that k)")
    print("\ndelta*(k) summary:")
    for k, d in Rows.items():
        tag = "  <- sqrt-cancellation (self-averaging)" if abs(d) < 0.12 else \
              "  <- poly gap (delta*>0)" if d > 0.12 else ""
        print(f"  k={k}: delta* = {d:+.3f}{tag}")
    worst = max(Rows.values())
    print(f"\nFINAL delta* = max_k delta*(k) = {worst:+.3f}")
    if worst < 0.12:
        print("=> delta* ~ 0: square-root cancellation holds up to k={},".format(KMAX))
        print("   i.e. FULL self-averaging (worst-case = typical up to logs) on the")
        print("   canonical USp(2) sheaf, uniformly in k => C1 mechanism at capacity.")
    else:
        print("=> delta* > 0 at some k: a polynomial gap survives at that depth.")
    print("\nCAVEAT: Kloosterman model (dim~k). The k<=log p UNIFORMITY with the 4^k")
    print("multiplicities is the OUR-sheaf question; here delta* is measured directly")
    print("via the raw moment R_k (which already includes all multiplicities).")
