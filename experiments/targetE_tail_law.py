"""Target E: the tail law for excess(p,s) as p varies.

NULL MODEL (derivable, not fitted).  The two conditions

    sum a_i = sum b_i,   sum a_i^2 = sum b_i^2   (mod p)

are equivariant under the rotation (A,B) -> (lam A, lam B), lam in mu_s: both
sides scale by lam and lam^2 respectively.  So an entire rotation ORBIT succeeds
or fails together -- the orbit, not the tuple, is the independent trial.  With
~s^6 tuples in orbits of size s and weight 36, and each orbit succeeding with
probability ~1/p^2,

    #orbits(p)  ~  Poisson(lambda_p),      lambda_p = s^5 / (36 p^2),
    excess(p)   =  36 s * #orbits(p).

This is a COMPOUND POISSON law and it makes sharp, falsifiable predictions:
  (i)  Fano factor Var/Mean = 1 for #orbits;
  (ii) chi-square statistic sum (X_p - lambda_p)^2 / lambda_p ~ #primes;
  (iii) max over N primes grows like the Poisson quantile, i.e. VERY slowly
       (roughly log N / log(log N / lambda)).

Prediction (iii) is what a tail law is FOR: it converts "which primes are bad"
into "how big can the worst one be", which is what Target E needs.

The observed maxima (17x baseline at s=96) already look too large for Poisson, so
the expected outcome is that the null model FAILS and the true tail is heavier.
This script measures by how much, and fits the empirical tail.
"""

import math
from collections import Counter

from sympy import isprime

from experiments.targetE_growth import excess_and_types


def primes_mod(s, lo, hi):
    out, p = [], max(lo, s + 1)
    while p <= hi:
        if p % s == 1 and isprime(p):
            out.append(p)
        p += 1
    return out


def sample(s, lo_mult, hi_mult):
    ps = primes_mod(s, int(lo_mult * s * s), int(hi_mult * s * s))
    rows = []
    for p in ps:
        e, _ = excess_and_types(p, s)
        lam = s ** 5 / (36 * p * p)
        x = e / (36 * s)                      # observed orbit count
        rows.append((p, x, lam, e))
    return rows


def report(s, lo_mult, hi_mult):
    rows = sample(s, lo_mult, hi_mult)
    n = len(rows)
    xs = [r[1] for r in rows]
    lams = [r[2] for r in rows]
    print(f"=== s={s},  p in [{lo_mult}s^2, {hi_mult}s^2],  {n} primes ===")
    print(f"    sum X = {sum(xs):.0f}   sum lambda = {sum(lams):.1f}   "
          f"ratio = {sum(xs)/sum(lams):.3f}   <- mean calibration")

    # (i) Fano factor, on a narrow band so lambda is ~constant
    mu = sum(xs) / n
    var = sum((x - mu) ** 2 for x in xs) / (n - 1)
    print(f"    Fano Var/Mean (raw, lambda varies) = {var/mu:.2f}   [Poisson: 1]")

    # (ii) chi-square against the *pointwise* Poisson means
    chi = sum((x - l) ** 2 / l for x, l in zip(xs, lams) if l > 0)
    print(f"    chi^2 = {chi:.0f} on {n} primes  ->  chi^2/n = {chi/n:.1f}   "
          f"[Poisson: ~1]")

    # (iii) empirical tail of the normalised ratio
    rs = sorted((x / l) for x, l in zip(xs, lams) if l > 0)
    qs = [0.5, 0.75, 0.9, 0.95, 0.99, 1.0]
    print("    quantiles of X/lambda: " +
          ", ".join(f"q{int(q*100)}={rs[min(int(q*n), n-1)]:.2f}" for q in qs))
    print(f"    P(X=0) observed = {sum(1 for x in xs if x==0)/n:.2f}   "
          f"Poisson mean exp(-lambda) = {sum(math.exp(-l) for l in lams)/n:.2f}")
    return rows


if __name__ == "__main__":
    for s in [32, 64]:
        report(s, 0.5, 24.0)
        print()
