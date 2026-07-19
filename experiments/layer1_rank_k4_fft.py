"""Settle the rank at k = 4 -- using the FFT kernel, not my O(p^2) one.

`layer1_rank_confirmation_limit.md` left (1,4) unresolved to p = 16381 and said
it "needs p ~ 1.5e5, reachable only with a roots-of-unity lookup table".  The
remedy named there was wrong: binning w(a) by a^k makes the t-sum a DFT, so the
whole trace vector costs O(p log p).  `experiments/ik_monodromy_23.py` (parallel
track) already did this.  Reusing their kernel rather than my chunked O(p^2) one.

DISCRIMINATOR.  Exact targets (Rains/Gessel, #{sigma in S_m : LIS <= N}):

    m8 :  23 [rank 3]   24 [rank >=4]      -- 4.35% apart, too tight
    m10: 103 [rank 3]  119 [rank 4]        -- 15.5% apart, this is the one

MANDATORY CALIBRATION.  Every run carries (1,2) and (1,3) rows whose answers are
known.  The parallel track's calibration caught a composite prime (64753) that
slipped a `(p-1)%4` filter; primality is asserted here, not assumed.
"""

import numpy as np


def pow_arr(a, e, p):
    r = np.ones_like(a)
    b = a.copy()
    while e:
        if e & 1:
            r = (r * b) % p
        b = (b * b) % p
        e >>= 1
    return r


def proot(p):
    def pf(n):
        f, d = set(), 2
        while d * d <= n:
            while n % d == 0:
                f.add(d)
                n //= d
            d += 1
        if n > 1:
            f.add(n)
        return f
    return next(g for g in range(2, p)
                if all(pow(g, (p - 1) // q, p) != 1 for q in pf(p - 1)))


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def traces_fft(p, d, j, i, k):
    g = proot(p)
    log = np.zeros(p, dtype=np.int64)
    x = 1
    for e in range(p - 1):
        log[x] = e
        x = x * g % p
    a = np.arange(1, p, dtype=np.int64)
    rho = np.exp(2j * np.pi * ((j * log[a]) % d) / d)
    vec = rho * np.exp(2j * np.pi * pow_arr(a, i, p) / p)
    w = np.zeros(p, dtype=complex)
    np.add.at(w, pow_arr(a, k, p), vec)
    return np.abs(np.fft.fft(w)) / np.sqrt(p)


def report(p, i, k, tag, reps=200):
    assert is_prime(p), f"{p} is not prime"
    K = traces_fft(p, 4, 1, i, k)
    m = [np.mean(K ** (2 * r)) for r in (1, 2, 3, 4, 5)]
    r8, r10 = m[3] / m[0] ** 4, m[4] / m[0] ** 5
    rng = np.random.default_rng(0)
    bs = []
    for _ in range(reps):
        s = K[rng.integers(0, len(K), len(K))]
        mm = [np.mean(s ** (2 * r)) for r in (1, 5)]
        bs.append(mm[1] / mm[0] ** 5)
    lo, hi = np.percentile(bs, [2.5, 97.5])
    print(f"{tag:>18}{p:>9}{m[0]:>8.4f}{r8:>9.2f}{r10:>9.1f}   [{lo:.0f}, {hi:.0f}]",
          flush=True)


if __name__ == "__main__":
    print("targets:  m8/m2^4 = 23 [r3] / 24 [r>=4]    m10/m2^5 = 103 [r3] / 119 [r4] / 120 [r>=5]\n")
    print(f"{'case':>18}{'p':>9}{'m2':>8}{'m8/m2^4':>9}{'m10/m2^5':>9}   95% CI on m10/m2^5")
    PR = [16381, 65537, 262147, 1048583]
    PR = [p for p in PR if is_prime(p) and p % 4 == 1]
    for p in PR:
        report(p, 1, 2, "(1,2) CALIB r2")
    print()
    for p in PR:
        report(p, 1, 3, "(1,3) CALIB r3")
    print()
    for p in PR:
        report(p, 1, 4, "(1,4) OPEN ITEM")
    print()
    for p in PR:
        report(p, 1, 5, "(1,5)")
