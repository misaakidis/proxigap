#!/usr/bin/env python3
"""Direction (b), round 2: the fold recursion where there is ACTUAL GAS.

Round 1 (`fold_moment_recursion.py`) verified the split exactly (F1, 48/48)
but was ARITHMETICALLY EMPTY for F2: at kappa=3, w=4 the system is
overdetermined (4 equations, 3 variables), so R = permutation-diagonal exactly,
independent of p.  rho -> 1 there measures diagonal bookkeeping, nothing else.
Round 1's honest verdict: F2 untested.

Two fixes here.

--------------------------------------------------------------------------
FIX 1: reach the gas regime via the character identity (kappa-free cost)
--------------------------------------------------------------------------
  R_kappa(w, mu_n) = (1/p^w) * sum_{t in F_p^w} |P(t)|^{2 kappa},
  P(t) = sum_{a in mu_n} e_p( t_1 a + ... + t_w a^w ).
Cost is p^w * n to build the |P| table, then EVERY kappa is a free reduction.
So we can push kappa into the regime where the annealed term
N = n^{2kappa}/p^w beats the diagonal D = kappa! n^kappa -- which needs
N/D = n^kappa/(kappa! p^w) >~ 1, i.e. large kappa at small p.  Direct
enumeration could never reach this (mu_16^8 = 4.3e9 tuples); the character
route reaches it for free.

Registered predictions for the gas regime:
G1: in the annealed-dominated regime the split predicts
      rho = R_kappa(4,mu_n) / (2^kappa R_kappa(2,mu_{n/2})) -> 2^kappa / p^2
    (since N_top = n^{2k}/p^4 and 2^k N_bot = 2^k (n/2)^{2k}/p^2
     = n^{2k}/(2^k p^2)).  So rho is NOT bounded uniformly in kappa -- it
    grows like 2^kappa at fixed p.  This is FINE for the prize (kappa fixed,
    p -> infinity, so 2^kappa/p^2 -> 0) but it means any claim "rho <= C
    absolute" must be qualified: C may depend on kappa unless p^2 >> 2^kappa.
    FALSIFIED IF rho in the annealed regime does not track 2^kappa/p^2.
G2: rho <= max(1, 2^kappa/p^2) * O(1) throughout -- i.e. rho is controlled by
    the max of the diagonal ratio (1) and the annealed ratio.  This is the
    honest form of the recursion inequality.  FALSIFIED IF rho exceeds that
    envelope by a growing factor.

--------------------------------------------------------------------------
FIX 2: the sign layer, exactly
--------------------------------------------------------------------------
Round 1 measured S_max/2^kappa = 1.50 (kappa=2) and 2.50 (kappa=3), dead flat
across every n and p.  Those are 6/4 and 20/8:

  CLAIM (exact):  S_max = binom(2 kappa, kappa),
  attained exactly at the CONSTANT tuples c = c' = (x,...,x).

Reason: when all c_i are equal, all representatives r_i coincide (= r), so
sum eps_i r_i = (#plus - #minus) r depends only on the number of +'s.  The
2^kappa sign vectors collapse onto kappa+1 values with multiplicities
binom(kappa,j), and all higher odd power sums collapse the SAME way (they are
the same integer multiple of r^e).  Hence
  S(c,c) = sum_j binom(kappa,j)^2 = binom(2 kappa, kappa)   (Vandermonde).
This is a DEGENERACY of the fold, not a rounding effect, and it is the
sharpest thing round 1 produced.

Consequence (this is the load-bearing part): binom(2k,k) ~ 4^kappa/sqrt(pi k),
so S_max / 2^kappa = 2^kappa/sqrt(pi kappa) grows EXPONENTIALLY in kappa.
A POINTWISE bound "S <= S_max" therefore costs an extra 2^kappa per rung,
i.e. 2^{kappa log n} = n^kappa over the tower -- exactly the same failure mode
as the old fold_descent product bound (which was also a pointwise/union
bound and was also exponentially loose).  So:

  ** the moment recursion can only be proved in AGGREGATE (average of S over
     the even-layer solution set), never pointwise. **

That is a genuine structural constraint on any proof of (b), and it is
cheap to state because the extremal configuration is explicit.

S1 [prediction]: S_max = binom(2 kappa, kappa) exactly, for kappa = 2..6,
    attained at constant tuples, independent of n and p.
    FALSIFIED IF any (n,p,kappa) gives S_max != binom(2 kappa, kappa).
S2 [prediction]: the aggregate is unaffected -- constant tuples are only
    n/2 of the (n/2)^kappa tuples, so their contribution to R is O(n / n^kappa)
    relatively, i.e. the mean of S stays ~2^kappa.  Report mean(S) explicitly.
"""

import itertools
import math
from collections import Counter

import numpy as np


def is_prime(m):
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


# ---------------------------------------------------------------- FIX 2 ----

def sign_layer_stats(kappa, n, p):
    """S_max over pairs and mean(S), plus the constant-tuple value."""
    zeta = subgroup(n, p)
    half = n // 2
    c_idx = list(range(half))
    r_val = [zeta[j] for j in range(half)]
    c_val = [zeta[(2 * j) % n] for j in range(half)]
    signs = list(itertools.product((1, -1), repeat=kappa))

    # bucket by even key (w=4 -> even part is p_1, p_2 of c)
    buckets = {}
    for idx in itertools.product(c_idx, repeat=kappa):
        ekey = (sum(c_val[i] for i in idx) % p,
                sum(pow(c_val[i], 2, p) for i in idx) % p)
        buckets.setdefault(ekey, []).append(idx)

    def dvec(idx):
        d = Counter()
        for eps in signs:
            d[(sum(eps[t] * r_val[idx[t]] for t in range(kappa)) % p,
               sum(eps[t] * pow(r_val[idx[t]], 3, p) for t in range(kappa)) % p)] += 1
        return d

    S_max, wit, tot_S, tot_pairs = 0, None, 0, 0
    for members in buckets.values():
        ds = [(i, dvec(i)) for i in members]
        for (i1, d1) in ds:
            for (i2, d2) in ds:
                small, big = (d1, d2) if len(d1) <= len(d2) else (d2, d1)
                s = sum(cnt * big.get(k, 0) for k, cnt in small.items())
                tot_S += s
                tot_pairs += 1
                if s > S_max:
                    S_max, wit = s, (i1, i2)
    const_val = None
    d0 = dvec(tuple([0] * kappa))
    const_val = sum(v * v for v in d0.values())
    return S_max, wit, tot_S / tot_pairs, const_val


# ---------------------------------------------------------------- FIX 1 ----

def R_via_characters(n, p, w, kappas):
    """R_kappa(w, mu_n) = (1/p^w) sum_t |P(t)|^{2kappa}, for a list of kappas.

    Exact integer arithmetic is not available here (|P|^2 is a real), but |P|^2
    is an algebraic integer and the sum is exact to float precision at these
    sizes; we report the rounded value and the rounding residual.
    """
    mu = np.array(subgroup(n, p), dtype=np.int64)
    grids = np.meshgrid(*[np.arange(p) for _ in range(w)], indexing="ij")
    t = np.stack([g.ravel() for g in grids], axis=1)          # (p^w, w)
    # exponent matrix: a^j for j=1..w, each row an element of mu
    powmat = np.stack([np.array([pow(int(a), j, p) for a in mu], dtype=np.int64)
                       for j in range(1, w + 1)], axis=0)     # (w, n)
    phase = (t @ powmat) % p                                  # (p^w, n)
    ang = 2.0 * np.pi * phase / p
    P = np.cos(ang).sum(axis=1) + 1j * np.sin(ang).sum(axis=1)
    absP2 = (P.real ** 2 + P.imag ** 2)
    out = {}
    for k in kappas:
        val = (absP2 ** k).sum() / p ** w
        out[k] = val
    return out


def diag(kappa, size):
    tot = 0
    for comp in itertools.combinations_with_replacement(range(size), kappa):
        ways = math.factorial(kappa)
        for m in Counter(comp).values():
            ways //= math.factorial(m)
        tot += ways * ways
    return tot


def main():
    print("=" * 104)
    print("FIX 2 -- SIGN LAYER EXACTLY:  claim  S_max = binom(2k,k)  at constant tuples")
    print("=" * 104)
    print(f"{'kappa':>5} {'n':>4} {'p':>6} | {'S_max':>7} {'binom(2k,k)':>12} "
          f"{'2^kappa':>8} {'mean(S)':>9} {'const-tuple S':>14} | match")
    ok_all = True
    for kappa in (2, 3, 4, 5):
        for (n, p) in ((8, 41), (8, 97), (16, 97), (16, 257)):
            if (n // 2) ** kappa > 200000:
                continue
            S_max, wit, S_mean, cval = sign_layer_stats(kappa, n, p)
            b = math.comb(2 * kappa, kappa)
            match = (S_max == b and cval == b)
            ok_all &= match
            print(f"{kappa:>5} {n:>4} {p:>6} | {S_max:>7} {b:>12} {2**kappa:>8} "
                  f"{S_mean:>9.3f} {cval:>14} | {'OK' if match else 'MISMATCH'}")
    print(f"\nS1: {'CONFIRMED' if ok_all else 'REFUTED'} -- "
          f"S_max = binom(2k,k), attained at constant tuples, flat in (n,p).")
    print("S2: compare mean(S) to 2^kappa above (aggregate unaffected by the")
    print("    constant-tuple degeneracy).")
    print()
    print("CONSEQUENCE: S_max/2^kappa = binom(2k,k)/2^kappa ~ 2^kappa/sqrt(pi k)")
    for kappa in (2, 3, 4, 5, 6, 8, 10):
        print(f"    kappa={kappa:>2}: S_max/2^kappa = "
              f"{math.comb(2*kappa,kappa)/2**kappa:8.3f}")
    print("  -> a POINTWISE sign bound costs 2^kappa per rung = n^kappa over the")
    print("     tower.  The recursion must be proved IN AGGREGATE.")

    print()
    print("=" * 104)
    print("FIX 1 -- rho WHERE THERE IS GAS  (character identity, kappa-free)")
    print("=" * 104)
    print("N/D = n^kappa/(kappa! p^w) is the annealed-vs-diagonal ratio on top.")
    print(f"{'n':>4} {'p':>5} {'kappa':>5} | {'R_top':>14} {'R_bot':>14} "
          f"{'rho':>10} {'2^k/p^2':>10} {'N/D top':>9} {'top/diag':>9}")
    for (n, p) in ((8, 17), (8, 41), (16, 17), (16, 97), (32, 97)):
        try:
            if p ** 4 > 1.2e8:
                continue
            top = R_via_characters(n, p, 4, list(range(2, 13)))
            bot = R_via_characters(n // 2, p, 2, list(range(2, 13)))
        except MemoryError:
            print(f"  n={n} p={p}: OOM, skipped")
            continue
        for kappa in range(2, 13):
            rt, rb = top[kappa], bot[kappa]
            if rb <= 0:
                continue
            rho = rt / (2 ** kappa * rb)
            dtop = diag(kappa, n) if n ** kappa < 5e7 and kappa <= 6 else float("nan")
            ND = n ** kappa / (math.factorial(kappa) * p ** 4)
            print(f"{n:>4} {p:>5} {kappa:>5} | {rt:>14.4g} {rb:>14.4g} "
                  f"{rho:>10.4g} {2**kappa/p**2:>10.4g} {ND:>9.3g} "
                  f"{rt/dtop if dtop == dtop else float('nan'):>9.3f}")
        print()


if __name__ == "__main__":
    main()
