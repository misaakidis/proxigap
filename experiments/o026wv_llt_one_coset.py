"""o026wv: the local limit theorem at one coset -- exact identities and where the pointwise mechanism stops
(notes/CONDITIONAL_THEOREM_20261022.md 9.17).

Odd sector at conductor N = 2d, p = 1 mod N, a of order N, H = {a^e : e < d}, window W of m odd frequencies, directions theta in (Z/p)^m,
f_theta(x) = sum_{k in W} theta_k x^k, direction function phi(theta) = prod_{x in H} (1 + 2 cos(2 pi f_theta(x)/p)) = sum_t e(<theta, E(t)>/p).

Claims (all exact identities [P], checked at N = 16 with m = 1, 2 at p = 17, 97, and m = 1 at N = 32):
  1. phi(theta) is real; phi(c theta) depends on c only through the coset c mu_N (for m = 1); sum_theta phi(theta) = p^m (1 + #{t != 0 : E(t) = 0}).
  2. sum_theta phi(theta)^2 = p^m sum_{s in {0,+-1,+-2}^d} r(s) 1[E(s) = 0], r(s) = prod_e (3 - |s_e|).  In the hard phase for both
     alphabets this is 3^d (p^m - 3^d) over theta != 0: the direction functions have root-mean-square 3^(d/2) and no pointwise bound
     can give #bad < 1.  In the easy phase they are small (measured rms 7.8 against 81 at N = 16, p = 97, m = 1): the LLT holds there.
     Whole group N = p - 1: every nontrivial direction function is +-1 exactly (norm of the unit 1 + zeta + zeta^-1).
  3. Hard-phase form: #{t != 0 bad} = (S + 3^d - 1)/p^m with S = sum_{theta != 0} (phi(theta) - 1); B at the level is S = 1 - 3^d.
  4. Easy-phase LLT, m = 1 [M here, P via Bourgain-Glibichuk-Konyagin in the note]: at N = 32 over the first 14 primes p = 1 mod 32 above
     2^16, the bad configurations come in rotation orbits of size N = 32 (every count is a multiple of 32) and the number of orbits is
     Poisson at the rate 3^16/(32 p) to within 2.2 sigma, except at the Fermat prime 65537 where the count is exactly 0 (section 9.14);
     at 40-bit primes (hard phase) the count is 1, t = 0 only.
  5. The amplification exponent of round note 218 tends to the entropy: with perfect equidistribution the pointwise method reaches
     exactly m log2 p < d log2 3, i.e. kappa < 1.

Runtime: about 20 s.
"""
import itertools, math, cmath
import numpy as np


def is_prime(n):
    if n < 4:
        return n in (2, 3)
    dd, s = n - 1, 0
    while dd % 2 == 0:
        dd //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, dd, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def root_of_unity(p, N):
    for g in range(2, p):
        a = pow(g, (p - 1) // N, p)
        if pow(a, N // 2, p) == p - 1:
            return a


def identities(N, p, m):
    d = N // 2
    a = root_of_unity(p, N)
    H = [pow(a, e, p) for e in range(d)]
    W = list(range(1, 2 * m, 2))
    T = np.array(list(itertools.product((-1, 0, 1), repeat=d)), dtype=np.int64)
    Wm = np.array([[pow(x, k, p) for k in W] for x in H], dtype=np.int64)      # d x m
    E = (T @ Wm) % p                                                           # energies
    nbad = int(np.sum(np.all(E == 0, axis=1))) - 1
    # direction functions
    phis = []
    for theta in itertools.product(range(p), repeat=m):
        th = np.array(theta, dtype=np.int64)
        f = (Wm @ th) % p
        phi = np.prod(1 + 2 * np.cos(2 * math.pi * f / p))
        phis.append(phi)
    phis = np.array(phis)
    assert abs(phis.sum() - p ** m * (1 + nbad)) < 1e-6 * p ** m, (phis.sum(), p ** m * (1 + nbad))
    # second moment via difference configurations
    S2 = np.array(list(itertools.product((-2, -1, 0, 1, 2), repeat=d)), dtype=np.int64)
    r = np.prod(3 - np.abs(S2), axis=1)
    Es = (S2 @ Wm) % p
    second = p ** m * int(np.sum(r[np.all(Es == 0, axis=1)]))
    assert abs(np.sum(phis ** 2) - second) < 1e-6 * second, (np.sum(phis ** 2), second)
    rms_nonzero = math.sqrt((np.sum(phis ** 2) - 3 ** (2 * d)) / (p ** m - 1))
    # coset invariance for m = 1
    if m == 1:
        for c in range(1, p):
            for u in H[:3]:
                assert abs(phis[c] - phis[c * u % p]) < 1e-6
    # hard-phase form
    S = phis.sum() - 3 ** d - (p ** m - 1)
    assert abs((S + 3 ** d - 1) / p ** m - nbad) < 1e-6
    return nbad, rms_nonzero, 3 ** (d / 2)


def llt_m1(N, bits, nprimes):
    """#{t in {0,+-1}^d : sum t_e a^e = 0 mod p} by meet-in-the-middle over the two half-cubes (3^(d/2) sums each)."""
    d = N // 2
    half = np.array(list(itertools.product((-1, 0, 1), repeat=d // 2)), dtype=np.int64)
    out = []
    p = (1 << bits) + 1
    while len(out) < nprimes:
        if p % N == 1 and is_prime(p):
            a = root_of_unity(p, N)
            lo = (half @ np.array([pow(a, e, p) for e in range(d // 2)], dtype=np.int64)) % p
            hi = (half @ np.array([pow(a, e, p) for e in range(d // 2, d)], dtype=np.int64)) % p
            vals, counts = np.unique((-hi) % p, return_counts=True)
            idx = np.searchsorted(vals, lo)
            idx[idx >= len(vals)] = 0
            cnt = int(np.sum(np.where(vals[idx] == lo, counts[idx], 0)))     # includes t = 0
            out.append((p, cnt, 3 ** d / p))
        p += 2
    return out


def main():
    # whole-group case N = p - 1: every nontrivial direction function is the norm of the unit 1 + zeta + zeta^-1, i.e. +-1 exactly
    nbad, rms, root = identities(16, 17, 1)
    assert abs(rms - 1.0) < 1e-6, rms
    print(f"N=16 p=17 (whole group) m=1: nonzero bad {nbad}, every nontrivial direction function is +-1 (rms {rms:.3f}); identities exact")
    # easy phase (p^m << 3^d = 6561): the direction functions are small and the count is 3^d/p^m up to Poisson noise
    for (N, p, m) in ((16, 97, 1), (16, 113, 1), (16, 193, 1)):
        nbad, rms, root = identities(N, p, m)
        mean = 3 ** 8 / p
        print(f"N={N} p={p} m={m} (easy): nonzero bad {nbad} (3^d/p = {mean:.1f}), rms|phi| over theta!=0 = {rms:.1f} (3^(d/2) = {root:.0f})")
        assert rms < 0.3 * root and abs(nbad - mean) < 4 * math.sqrt(mean) + 2, (rms, nbad, mean)
    # hard phase for B (p^2 = 9409 > 3^8), easy for the difference alphabet: the second moment is the i.i.d. value minus the part
    # excluded by heights: a difference configuration s lies in a_W only if (sum s_e^2)^(d/2) >= p^m, i.e. sum s_e^2 >= 10 here.
    nbad, rms, root = identities(16, 97, 2)
    poly = np.array([3, 4, 0, 0, 2], dtype=object)            # sum_s r(s) y^(sum s_e^2) per coordinate: 3 + 4y + 2y^4
    gen = np.array([1], dtype=object)
    for _ in range(8):
        gen = np.convolve(gen, poly)
    allowed = int(sum(gen[k] for k in range(10, len(gen))))     # r-weight of s with sum s_e^2 >= 10
    nbad_pred = allowed / 97 ** 2
    rms_pred = math.sqrt((97 ** 2 * (3 ** 8 + nbad_pred) - 3 ** 16) / (97 ** 2 - 1))
    print(f"N=16 p=97 m=2 (hard for B): nonzero bad {nbad}, rms|phi| = {rms:.1f}; i.i.d. 3^(d/2) = {root:.0f}, heights-corrected prediction {rms_pred:.1f} "
          f"(r-weight below the heights floor: {1 - allowed / 9 ** 8:.3f})")
    assert nbad <= 4 and abs(rms - rms_pred) < 0.2 * rms_pred, (rms, rms_pred)
    easy = llt_m1(32, 16, 14)
    fermat = [cnt for (p, cnt, _) in easy if p == 65537]
    assert fermat == [1], fermat                              # the Fermat prime: no bad configuration at all (9.14)
    rest = [(p, cnt, mean) for (p, cnt, mean) in easy if p != 65537]
    assert all((cnt - 1) % 32 == 0 for (_, cnt, _) in rest)   # rotation orbits of size N
    z = [((cnt - 1) / 32 - mean / 32) / math.sqrt(mean / 32) for (_, cnt, mean) in rest]
    assert all(abs(x) < 3 for x in z), z                       # Poisson at the orbit level
    hard = llt_m1(32, 40, 4)
    assert all(cnt == 1 for (_, cnt, _) in hard), hard         # only t = 0 (hard phase 3^16 << 2^40)
    # amplification exponent: kappa(tau, eta) -> H_e(tau) as eta -> 0 (round note 218(c))
    tau = 0.5
    kap = lambda eta: -tau * math.log(tau) - (1 - tau) * math.log(1 - tau) - tau * math.log(1 + eta / tau) - eta * math.log(1 + tau / eta)
    assert abs(kap(1e-9) - math.log(2)) < 1e-6 and kap(0.49) > 0 > kap(0.51)
    print("N=32 m=1 easy phase (16-bit primes): orbit-level Poisson z-scores:", [round(x, 2) for x in z], "; Fermat prime 65537: count 1")
    print("N=32 m=1 hard phase (40-bit primes): counts", [c for (_, c, _) in hard], "(t = 0 only)")
    print("o026wv: one-coset LLT identities verified; pointwise reach = easy phase; hard phase = cross-direction cancellation")


if __name__ == "__main__":
    main()
