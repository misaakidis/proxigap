"""ROUND 185 -- the Li-Wan sieve in the mean-one regime: what its key quantity actually is here.

For a domain D and prescribed sum b, the k-subset count is EXACTLY

    N(k,b) = (1/p) * sum_a e_p(-ab) * S_a(k),     S_a(k) = e_k( e_p(a x) : x in D ),

the k-th elementary symmetric function of the character values.  Two regimes:

  DENSE (Li-Wan's setting, D = F_p^*):  prod_{x != 0}(1 + T e_p(ax)) = (1+T^p)/(1+T), so
        S_a(k) = (-1)^k exactly -- full cancellation for free, and N(k,b) is closed-form.
  SPARSE (ours, D = mu_256, |D| = 256 << p):  the product is a generic degree-|D| polynomial
        with no telescoping, and the trivial bound is |S_a(k)| <= C(|D|,k).

Since max_b N(k,b) <= (1/p)[C(|D|,k) + (p-1) max_a |S_a(k)|], the whole question is the
CANCELLATION in S_a(k).  This measures it, and checks the exact identity.
"""
import numpy as np
from math import comb
from itertools import combinations


def is_prime(x):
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


def rootn(p, n):
    for g in range(2, 5000):
        a = pow(g, (p - 1) // n, p)
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return a
    raise RuntimeError


def ek_of_characters(p, L, k):
    """S_a(k) = e_k( e_p(a x) : x in L ) for every a, by polynomial product. Returns array."""
    n = len(L)
    A = np.arange(p, dtype=np.int64)
    # zeta[a, i] = exp(2 pi i a L_i / p)
    ang = 2.0 * np.pi * (np.outer(A, np.array(L, dtype=np.int64)) % p) / p
    Z = np.exp(1j * ang)                       # (p, n)
    coef = np.zeros((p, n + 1), dtype=complex)
    coef[:, 0] = 1.0
    for i in range(n):
        z = Z[:, i][:, None]
        coef[:, 1:] = coef[:, 1:] + coef[:, :-1] * z
    return coef[:, k]


if __name__ == "__main__":
    n, k = 16, 8
    p = next(q for q in range(10 ** 4, 10 ** 4 + 40000) if q % n == 1 and is_prime(q))
    L = [pow(rootn(p, n), i, p) for i in range(n)]
    print(f"D = mu_{n} inside F_p, p = {p};  k = {k};  C(n,k) = {comb(n,k)};  "
          f"mean = C(n,k)/p = {comb(n,k)/p:.4f}\n")

    # exact fiber distribution by enumeration
    sums = np.array([sum(L[i] for i in S) % p for S in combinations(range(n), k)],
                    dtype=np.int64)
    cnt = np.bincount(sums, minlength=p)
    print(f"measured: max_b N(k,b) = {cnt.max()},  mean = {cnt.mean():.4f},  "
          f"max/mean = {cnt.max()/cnt.mean():.1f}")

    S = ek_of_characters(p, L, k)
    print(f"\nS_a(k) = e_k(character values):")
    print(f"  |S_0(k)| = C(n,k) = {abs(S[0]):.1f}   (trivial character)")
    nz = np.abs(S[1:])
    print(f"  a != 0:  max |S_a| = {nz.max():.2f}   mean = {nz.mean():.2f}   "
          f"median = {np.median(nz):.2f}")
    print(f"  trivial bound C(n,k) = {comb(n,k)};  sqrt(C(n,k)) = {comb(n,k)**0.5:.1f}")
    print(f"  DENSE case would give |S_a| = 1 exactly (Li-Wan telescoping)")

    # the exact identity, checked at a few b
    print(f"\nidentity check  N(k,b) = (1/p) sum_a e_p(-ab) S_a(k):")
    for b in (0, 1, int(L[3]), int(sums[7])):
        val = (np.exp(-2j * np.pi * (np.arange(p) * b % p) / p) * S).sum().real / p
        print(f"  b={b:>6}: formula {val:>10.4f}   enumerated {cnt[b]:>6}   "
              f"err {abs(val-cnt[b]):.2e}")

    need = cnt.max()
    print(f"\nwhat a bound needs:  max_b N <= (1/p)[C(n,k) + (p-1) max_a|S_a|]")
    print(f"  with the measured max|S_a| = {nz.max():.2f} that is "
          f"{(comb(n,k) + (p-1)*nz.max())/p:.1f}  vs true {need}")
    print(f"  so the character bound is loose by {((comb(n,k)+(p-1)*nz.max())/p)/need:.1f}x")
    print(f"  and the DENSE (Li-Wan) input |S_a| = 1 would give "
          f"{(comb(n,k) + (p-1)*1.0)/p:.2f} -- i.e. O(1), the mean-one answer.")
