"""
Ensemble verification of the AVERAGE-CASE V_4 rate.

Claim (to be turned into a theorem): averaging over primes p = 1 mod s in a
dyadic window,
        E_p[ V_4(mu_s, p) ]  =  s^3 / (24 p) * (1 + o(1)).

V_4 = # projective, antipodal-free vanishing 4-sums of mu_s (up to mu_s scaling).
We extract V_4 from the exact additive energy via the identity
        E^+(mu_s) = 3 s^2 - 3 s + 24 s * V_4        (report sec 15.2)
so V_4 = (E^+ - (3 s^2 - 3 s)) / (24 s).

Pure Python/NumPy, no network. O(s^2) per prime via pair-sum multiplicities.
"""
import numpy as np


def is_prime(n):
    if n < 2:
        return False
    for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        if n % a == 0:
            return n == a
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def subgroup(p, s):
    """A generator of the order-s subgroup mu_s <= F_p^*, requires s | p-1."""
    # find any generator g of F_p^*, then w = g^((p-1)/s) has order s
    m = p - 1
    fac = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    g = None
    for cand in range(2, 500):
        if all(pow(cand, (p - 1) // q, p) != 1 for q in fac):
            g = cand
            break
    w = pow(g, (p - 1) // s, p)
    out = np.empty(s, dtype=np.uint64)
    x = 1
    for i in range(s):
        out[i] = x
        x = x * w % p
    return out


def energy(G, p):
    """Exact additive energy E^+(G) = sum_v mult_v^2 over ordered pair sums a+b.
    Uses object dtype to stay exact; fine for the small ensemble primes here."""
    arr = G.astype(object)
    a = (arr[:, None] + arr[None, :]) % p
    a = a.ravel().tolist()
    a.sort()
    tot = 0
    i = 0
    n = len(a)
    while i < n:
        j = i
        while j < n and a[j] == a[i]:
            j += 1
        c = j - i
        tot += c * c
        i = j
    return tot


def T_acc(G, p, s):
    """Accidental additive-energy excess = E^+ - (3 s^2 - 3 s). Always a
    non-negative integer; equals 24 s * V_4 whenever every accident has the
    generic orbit (trivial stabilizer)."""
    return energy(G, p) - (3 * s * s - 3 * s)


def run(s, lo, hi):
    primes = [p for p in range(lo - lo % s + 1, hi, s) if is_prime(p)]
    tot = 0
    rate_s3 = 0.0     # sum of s^3/p
    rate_s4 = 0.0     # sum of s^4/p
    nz = 0
    for p in primes:
        G = subgroup(p, s)
        t = T_acc(G, p, s)
        tot += t
        rate_s3 += s ** 3 / p
        rate_s4 += s ** 4 / p
        if t:
            nz += 1
    print(f"s={s:4d}  window=[{lo:,},{hi:,}]  #primes(=1 mod s)={len(primes):4d}")
    print(f"        sum T_acc        = {tot}")
    print(f"        sum s^3/p        = {rate_s3:10.2f}   ratio obs/pred = {tot/rate_s3 if rate_s3 else float('nan'):.3f}")
    print(f"        sum s^4/p        = {rate_s4:10.2f}   ratio obs/pred = {tot/rate_s4 if rate_s4 else float('nan'):.3f}")
    print(f"        primes with excess>0: {nz}/{len(primes)}")
    print()
    return tot, rate_s3, rate_s4


# ---------------------------------------------------------------------------
# Weight-6 generalization: E_3^+ = #{a1+a2+a3 = b1+b2+b3}, T_acc^(6) = E_3^+ - F_6(s).
# General claim (submission section A.7): E_p[T_acc^(m)] = s^m/p*(1+o(1)),
# unconditional upper bound O_m(s^{m+1}/p). Here m=6.
# ---------------------------------------------------------------------------

def energy3(G, p):
    """Exact 3rd-order additive energy E_3^+ = sum_v mult_v^2 over 3-fold sums.
    p is small (ensemble range), 3-fold sums fit in int64."""
    arr = G.astype(np.int64)
    ss = (arr[:, None, None] + arr[None, :, None] + arr[None, None, :]) % p
    ss = np.sort(ss.ravel())
    bounds = np.flatnonzero(np.concatenate(([True], ss[1:] != ss[:-1], [True])))
    counts = np.diff(bounds).astype(np.int64)
    return int((counts * counts).sum())


def forced6(s, refs):
    """Forced (condensate) weight-6 floor F_6(s): E_3^+ evaluated at large primes
    with NO accidents (p >> s^5/720, so onset s_6(p) > s). Accidents only ADD to
    E_3^+, so the common/min value over accident-free reference primes is F_6(s)."""
    vals = [energy3(subgroup(P, s), P) for P in refs]
    return min(vals), vals


def run6(s, lo, hi, F6):
    primes = [p for p in range(lo - lo % s + 1, hi, s) if is_prime(p)]
    tot = 0
    r5 = 0.0     # sum s^5/p
    r6 = 0.0     # sum s^6/p
    nz = 0
    for p in primes:
        t = energy3(subgroup(p, s), p) - F6
        tot += t
        r5 += s ** 5 / p
        r6 += s ** 6 / p
        if t:
            nz += 1
    print(f"s={s:4d}  window=[{lo:,},{hi:,}]  #primes(=1 mod s)={len(primes):4d}   F_6(s)={F6}")
    print(f"        sum T_acc^(6)    = {tot}")
    print(f"        sum s^5/p        = {r5:12.2f}   ratio obs/pred = {tot/r5 if r5 else float('nan'):.3f}")
    print(f"        sum s^6/p        = {r6:12.2f}   ratio obs/pred = {tot/r6 if r6 else float('nan'):.3f}")
    print(f"        primes with excess>0: {nz}/{len(primes)}")
    print()
    return tot, r5, r6


if __name__ == "__main__":
    print("=== average-case accidental energy T_acc = E^+ - (3s^2-3s) ===")
    print("    compare ensemble sum to sum of s^3/p and s^4/p\n")
    run(64,  1_000_000, 5_000_000)
    run(128, 1_000_000, 5_000_000)
    run(128, 5_000_000, 9_000_000)
    run(256, 1_000_000, 3_000_000)

    print("=== weight-6: T_acc^(6) = E_3^+ - F_6(s); compare to s^5/p and s^6/p ===")
    print("    (sharp claim: E_p[T_acc^(6)] ~ s^6/p; unconditional bound O(s^7/p))\n")
    # large accident-free reference primes = 1 mod 128 (so also = 1 mod 64):
    refs = [2013265921, 1811939329]   # BabyBear, 27*2^26+1
    for s in [64, 128]:
        F6, vals = forced6(s, refs)
        if len(set(vals)) != 1:
            print(f"    [note] s={s}: reference E_3^+ disagree {vals} (ref has accidents); using min")
        # accidents present when p < s^5/720:
        hi = int(s ** 5 / 720)
        run6(s, 1_000_000, min(hi, 1_000_000 + 800_000), F6)
