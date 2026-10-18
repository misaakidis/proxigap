"""o026ts -- the binding attack for extension fields of small primes (framework section 393).
[CS25] Theorem 3 ([ABF26] Thm 4.18): for fields B subset F, domain L subset B, f errors (f < n - k), there are u0, u1 such that at least
|F| - |F|^2 |B|^(n-f-k) g(f(n-f)/|B|) / C(n, f) challenges lambda in F are bad, with g(x) = exp(2 sqrt x)/(sqrt(2 pi) floor(sqrt x)) for
x > 3/2.  So the CA (hence MCA) error is close to 1 once n H_2(f/n) - n log2|B| (1 - rho - f/n) exceeds log2|F| + log2 g, i.e. near the
Elias radius of the BASE code.  The coset families of O026 section 115 have certificates (subset sums of roots of unity in the domain) in
the base field B, so they cannot produce more than |B| bad challenges.

Claims ([T] arithmetic on the stated bound; n = 2^20 and 2^21).
  (1) The CS25 threshold delta_CS (where the bound reaches error 1/2) at rate 1/2 / 1/4: KoalaBear^6 (|B| = 2^31 - 2^24 + 1, |F| = |B|^6)
          0.4678 / 0.7225, BabyBear^4 and ^5 0.4677 / 0.7224, Goldilocks^2 and ^3 0.4844 / 0.7370; the term log2 g is below 64 bits, a
          correction below 10^-5 in delta; moving from error 1/2 to error 2^-128 moves delta by less than 10^-5.
  (2) This is below the two-term family's answer point 1 - rho - 32769/n = 0.46875 used for BabyBear^4 in section 387, so section 387's
          small-field rows are superseded: for extension fields of small primes delta*_C <= delta_CS, determined by base-field counting.
  (3) FRI queries at delta_CS (query error (1 - delta)^q <= 2^-lambda): KoalaBear^6 / BabyBear^4 at lambda = 100, rate 1/2: 110;
          rate 1/4: 55.
Runtime: under a second.
"""
import math

LOGP = {"KoalaBear": math.log2(2**31 - 2**24 + 1), "BabyBear": math.log2(2**31 - 2**27 + 1), "Goldilocks": math.log2(2**64 - 2**32 + 1)}


def H2(x):
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)


def log2_comb(n, f):
    return (math.lgamma(n + 1) - math.lgamma(f + 1) - math.lgamma(n - f + 1)) / math.log(2)


def log2_g(x):
    if x <= 1.5:
        return x / math.log(2)
    return (2 * math.sqrt(x) - math.log(math.sqrt(2 * math.pi) * math.floor(math.sqrt(x)))) / math.log(2)


def threshold(logB, e, rho, n, target_log2_err=-1.0):
    """smallest error count f/n at which the CS25 bound gives CA error >= 2^target (bad fraction 1 - |F| B^(n-f-k) g / C(n,f))."""
    k = int(rho * n)
    logF = e * logB

    def bad_log2_deficit(f):  # log2 of |F| |B|^(n-f-k) g / C(n,f): error >= 1 - 2^this
        return logF + logB * (n - f - k) + log2_g(f * (n - f) / 2**logB) - log2_comb(n, f)

    lo, hi = 1, n - k - 1
    # want 1 - 2^deficit >= 2^target  <=>  deficit <= log2(1 - 2^target)
    goal = math.log2(1 - 2**target_log2_err)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if bad_log2_deficit(mid) <= goal:
            hi = mid
        else:
            lo = mid
    return hi / n, log2_g(hi * (n - hi) / 2**logB)


def run():
    out = {}
    for name, base, e in (("KoalaBear^6", "KoalaBear", 6), ("BabyBear^4", "BabyBear", 4), ("BabyBear^5", "BabyBear", 5),
                          ("Goldilocks^2", "Goldilocks", 2), ("Goldilocks^3", "Goldilocks", 3)):
        for rho in (0.5, 0.25):
            vals = []
            for n in (2**20, 2**21):
                d_half, lg = threshold(LOGP[base], e, rho, n, -1.0)
                d_eps, _ = threshold(LOGP[base], e, rho, n, -128.0)
                assert lg < 64 and abs(d_half - d_eps) < 1e-5
                vals.append(d_half)
            out[(name, rho)] = vals
    r = lambda x: round(x, 4)
    assert r(out[("KoalaBear^6", 0.5)][0]) == 0.4678 and r(out[("KoalaBear^6", 0.25)][0]) == 0.7225
    assert r(out[("BabyBear^4", 0.5)][0]) == 0.4677 and r(out[("BabyBear^5", 0.5)][1]) == 0.4677
    assert r(out[("Goldilocks^2", 0.5)][0]) == 0.4844 and r(out[("Goldilocks^3", 0.25)][0]) == 0.7370
    assert all(v[0] < 0.46875 for (nm, rho), v in out.items() if rho == 0.5 and nm.startswith(("Koala", "Baby")))
    q = lambda d, lam: math.ceil(lam / -math.log2(1 - d) - 1e-9)
    assert q(out[("KoalaBear^6", 0.5)][0], 100) == 110 and q(out[("KoalaBear^6", 0.25)][0], 100) == 55
    for (nm, rho), v in out.items():
        print(f"{nm} rate {rho}: CS25 threshold delta = {v[0]:.5f} (n = 2^20), {v[1]:.5f} (n = 2^21)")
    print("The prize is not proved.")


if __name__ == "__main__":
    run()
