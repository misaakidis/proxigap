"""Why is s = 2^v better behaved?  Test: it is the ODD PART of s that hurts.

FRI requires |L| = 2^v because the fold x -> x^2 must stay 2-to-1 down the whole
tower mu_{2^v} > mu_{2^{v-1}} > ... > mu_1, with kernel {+-1} at every level.
The structural consequence: mu_{2^v} has NO subgroup of odd prime order.  By
Lam-Leung (vanishing sums of roots of unity of order dividing N have length in
sum_i N*p_i over the primes p_i | N), a vanishing sum in mu_{2^v} has EVEN length
and decomposes into {x,-x} pairs -- the only relation available is the +-1
involution, which is exactly the FRI fold kernel.

For s with an odd prime factor q, mu_q subset mu_s contributes genuinely new
minimal vanishing sums (of length q), hence new structured collision families.

PREDICTION.  max_p excess / s^2 should be governed by odd(s) := s / 2^{v_2(s)},
and be minimal at odd(s) = 1.  Two controlled sweeps:
  A. comparable s, varying odd part     -> should VARY strongly
  B. fixed odd part, varying 2-adic part -> should be roughly FLAT

If instead the 2-adic valuation is what matters, sweep B varies and A does not.
"""

from experiments.targetE_growth import excess_and_types, primes_window


def odd_part(s):
    while s % 2 == 0:
        s //= 2
    return s


def v2(s):
    v = 0
    while s % 2 == 0:
        s //= 2
        v += 1
    return v


def stats(s, cap=16):
    ps = primes_window(s, 0.5, 2.0)[:cap]
    es = [excess_and_types(p, s)[0] for p in ps]
    return max(es) / s ** 2, sum(es) / len(es) / s ** 2, len(ps)


if __name__ == "__main__":
    print("SWEEP A -- comparable s (56-76), varying odd part")
    print(f"{'s':>5}{'2^v':>6}{'odd(s)':>8}{'max/s^2':>10}{'mean/s^2':>10}{'#p':>4}")
    for s in [64, 56, 60, 68, 72, 76, 66, 70]:
        mx, mn, n = stats(s)
        print(f"{s:>5}{2**v2(s):>6}{odd_part(s):>8}{mx:>10.2f}{mn:>10.2f}{n:>4}")

    print("\nSWEEP B -- fixed odd part, varying 2-adic part")
    for target_odd in [1, 3, 5, 7]:
        print(f"  odd(s) = {target_odd}:")
        for v in range(2, 8):
            s = target_odd * 2 ** v
            if s < 12 or s > 300:
                continue
            mx, mn, n = stats(s)
            print(f"    s={s:>4} = {2**v}*{target_odd:<3} max/s^2={mx:>7.2f}  "
                  f"mean/s^2={mn:>6.2f}  #p={n}")
