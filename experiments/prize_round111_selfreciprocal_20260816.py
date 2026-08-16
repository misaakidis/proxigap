#!/usr/bin/env python3
"""ROUND 111 -- the self-reciprocal real form of the Gauss alphabet.

Facts under test.

  (1) P_w(T) := prod_{v in mu_n} (1 + T z_v(w)),  z_v(w) = exp(2*pi*i*w*v/p)
      factors over the REALS as prod_{i<n/2} (1 + c_i T + T^2),
      c_i = 2 cos(2 pi w alpha^i / p).  Hence E(w) := e_s(z(w)) is REAL,
      e_j = e_{n-j}, and P_w(x) >= 0 for every real x.

  (2) Antipodal random model (c_i i.i.d.):  E[e_s] = C(n/2, s/2) = crystal,
      E[e_s^2] = T(n,s) = sum_{k = s mod 2} C(n/2,k) 2^k C((n-2k)/2,(s-k)/2)^2.

  (3) The decisive scaling test for Open 109-A: does mean_w |E(w)| / crystal
      stay O(1) as n doubles, or does it track the standard deviation
      sqrt(T)/crystal, which grows like 2^{Theta(n)}?

Everything is computed over coset representatives of F_p^* / mu_n, because
E(w) depends only on the coset (e_s is symmetric and z(uw) permutes z(w)).
"""
import sys
from math import comb, gcd, cos, pi
import numpy as np


# ---------------------------------------------------------------- arithmetic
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


def primes_1_mod(n, lo, hi, want):
    out = []
    p = lo + ((n - (lo - 1) % n) % n)
    if (p - 1) % n:
        p = lo - (lo - 1) % n + n + 1
    while p <= hi and len(out) < want:
        if is_prime(p):
            out.append(p)
        p += n
    return out


def primitive_root(p):
    fac, m = [], p - 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise RuntimeError


def setup(n, p):
    """alpha of order n, and coset representatives of F_p^*/mu_n."""
    g = primitive_root(p)
    alpha = pow(g, (p - 1) // n, p)
    reps = [pow(g, j, p) for j in range((p - 1) // n)]
    return alpha, np.array(reps, dtype=np.int64)


# ------------------------------------------------------- coefficients of P_w
def coeffs(n, p, alpha, reps, dtype=np.float64):
    """Return array (len(reps), n+1) of the real coefficients of P_w."""
    half = n // 2
    powers = np.array([pow(alpha, i, p) for i in range(half)], dtype=np.int64)
    # c[w,i] = 2 cos(2 pi reps[w] powers[i] / p)
    prod = (reps[:, None] * powers[None, :]) % p
    c = 2.0 * np.cos(2.0 * np.pi * prod.astype(np.float64) / p)
    c = c.astype(dtype)
    P = np.zeros((len(reps), n + 1), dtype=dtype)
    P[:, 0] = 1.0
    deg = 0
    for i in range(half):
        new = P.copy()
        new[:, 1:deg + 2] += c[:, i:i + 1] * P[:, 0:deg + 1]
        new[:, 2:deg + 3] += P[:, 0:deg + 1]
        P = new
        deg += 2
    return P


def coeffs_fixed(n, p, alpha, reps, B=160):
    """Exact fixed-point integer version (for large n where float64 dies)."""
    half = n // 2
    S = 1 << B
    powers = [pow(alpha, i, p) for i in range(half)]
    out = np.zeros((len(reps), n + 1), dtype=object)
    for r_idx, w in enumerate(reps):
        C = [int(round(2.0 * np.cos(2.0 * np.pi * ((int(w) * t) % p) / p) * S))
             for t in powers]
        P = [S] + [0] * n           # value = P[j] / S^k after k factors
        deg = 0
        for i in range(half):
            new = [0] * (n + 1)
            for j in range(deg + 1):
                v = P[j]
                if v:
                    new[j] += v * S
                    new[j + 1] += v * C[i]
                    new[j + 2] += v * S
            P = new
            deg += 2
        den = S ** (half + 1)
        out[r_idx] = np.array([P[j] / den for j in range(n + 1)], dtype=object)
    return out.astype(np.float64)


# ---------------------------------------------------------------- exact DP
def class_counts(n, s, p, alpha):
    """N(lambda) for all lambda: #{S subset mu_n, |S|=s, sum S = lambda}."""
    elts = [pow(alpha, i, p) for i in range(n)]
    dp = np.zeros((s + 1, p), dtype=np.int64)
    dp[0, 0] = 1
    for v in elts:
        for k in range(min(s, n) - 1, -1, -1):
            if dp[k].any():
                dp[k + 1] += np.roll(dp[k], v)
    return dp[s]


def model_second_moment(n, s):
    return sum(comb(n // 2, k) * 2**k * comb((n - 2 * k) // 2, (s - k) // 2)**2
               for k in range(s % 2, s + 1, 2)
               if (n - 2 * k) // 2 >= (s - k) // 2 >= 0)


# ==================================================================== part A
def part_A():
    print("=" * 78)
    print("A. THE SELF-RECIPROCAL REAL FORM  -- structure checks")
    print("=" * 78)
    bad_real = bad_pal = bad_pos = 0
    tot = 0
    for n, p in ((8, 41), (16, 257), (16, 401), (32, 353), (32, 577)):
        alpha, reps = setup(n, p)
        half = n // 2
        powers = [pow(alpha, i, p) for i in range(n)]
        for w in reps[:40]:
            z = np.exp(2j * np.pi * (np.array(powers) * int(w) % p) / p)
            # direct complex product
            Pc = np.array([1.0 + 0j])
            for zz in z:
                Pc = np.convolve(Pc, np.array([1.0, zz]))
            # real quadratic product
            Pr = np.array([1.0])
            for i in range(half):
                c = 2 * cos(2 * pi * ((int(w) * powers[i]) % p) / p)
                Pr = np.convolve(Pr, np.array([1.0, c, 1.0]))
            tot += 1
            if np.max(np.abs(Pc - Pr)) > 1e-6 * max(1, np.max(np.abs(Pr))):
                bad_real += 1
            if np.max(np.abs(Pr - Pr[::-1])) > 1e-6 * max(1, np.max(np.abs(Pr))):
                bad_pal += 1
            xs = np.linspace(-4, 4, 401)
            if np.polyval(Pr[::-1], xs).min() < -1e-9 * max(1, np.max(np.abs(Pr))):
                bad_pos += 1
    print(f"  configurations tested                       : {tot}")
    print(f"  complex product != real quadratic product   : {bad_real}")
    print(f"  non-palindromic coefficient vectors         : {bad_pal}")
    print(f"  P_w(x) < 0 somewhere on the real line       : {bad_pos}")
    print("  => E(w) is REAL, e_j = e_{n-j}, and P_w >= 0 on R.")


# ==================================================================== part B
def part_B():
    print()
    print("=" * 78)
    print("B. THE ANTIPODAL MODEL: crystal = mean, T(n,s) = second moment")
    print("=" * 78)
    print(f"{'n':>5} {'s':>4} {'crystal':>14} {'sqrt T':>16} {'sd/crystal':>12}"
          f" {'log2 T/cry^2':>13}")
    for n in (8, 16, 32, 64, 128, 256):
        s = n // 2 + (1 if n == 256 else 0)
        s = 130 if n == 256 else n // 2
        cry = comb(n // 2, s // 2) if s % 2 == 0 else 0
        if n == 256:
            cry = comb(128, 65)
        T = model_second_moment(n, s)
        import math as _m
        print(f"{n:5d} {s:4d} {cry:14d} {_m.sqrt(float(T)) if T < 1e300 else float('inf'):16.4g}"
              f" {(T / cry**2)**0.5 if T < 1e300 else 0:12.4g}"
              f" {(T.bit_length() - 2 * cry.bit_length()):13d}"
              if T < 10**300 else "")
    # big ones by bit length
    print()
    for n, s in ((16, 8), (32, 16), (64, 32), (128, 64), (256, 130)):
        cry = comb(n // 2, s // 2)
        T = model_second_moment(n, s)
        import math as _m
        lt = _m.log2(T) if T < 10**300 else T.bit_length() - 0.5
        lc = _m.log2(cry) if cry < 10**300 else cry.bit_length() - 0.5
        print(f"  n={n:4d} s={s:4d}  log2 crystal={lc:8.2f}  log2 sd={lt/2:8.2f}"
              f"  log2(sd/crystal)={lt/2 - lc:8.2f}")


# ==================================================================== part C
def part_C():
    print()
    print("=" * 78)
    print("C. EXACT CROSS-CHECK  N(0) = C(n,s)/p + ((p-1)/p) mean_{w!=0} E(w)")
    print("=" * 78)
    print(f"{'n':>4} {'p':>7} {'N(0)':>10} {'crystal':>9} {'predicted':>14}"
          f" {'sum_l N^2':>13} {'T(n,s)':>10} {'excess':>9}")
    for n, p in ((8, 41), (8, 73), (16, 257), (16, 401), (16, 433), (16, 577),
                 (16, 97), (32, 353), (32, 577)):
        s = n // 2
        alpha, reps = setup(n, p)
        N = class_counts(n, s, p, alpha)
        P = coeffs(n, p, alpha, reps)
        E = P[:, s]
        pred = comb(n, s) / p + (p - 1) / p * E.mean()
        sq = int((N.astype(object) ** 2).sum())
        T = model_second_moment(n, s)
        print(f"{n:4d} {p:7d} {N[0]:10d} {comb(n//2,s//2):9d} {pred:14.6f}"
              f" {sq:13d} {T:10d} {sq - T:9d}")


# ==================================================================== part D
def part_D():
    print()
    print("=" * 78)
    print("D. THE DECISIVE SCALING TEST for Open 109-A")
    print("   ratio = mean_w |E(w)| / crystal, against sd/crystal")
    print("=" * 78)
    import math as _m
    print(f"{'n':>4} {'p':>9} {'#cosets':>8} {'crystal':>12} {'mean E':>13}"
          f" {'mean|E|':>13} {'ratio':>8} {'rms/cry':>10} {'sd/cry(mdl)':>12}"
          f" {'%neg':>6}")
    for n in (8, 16, 32, 64):
        s = n // 2
        cry = comb(n // 2, s // 2)
        T = model_second_moment(n, s)
        sd_model = _m.sqrt(float(T) - float(cry) ** 2) / cry
        lo = 2000
        for hi, want in ((60000, 2), (400000, 2), (3000000, 2)):
            for p in primes_1_mod(n, lo, hi, want):
                alpha, reps = setup(n, p)
                if len(reps) > 400000:
                    reps = reps[:400000]
                P = coeffs(n, p, alpha, reps)
                E = P[:, s].astype(np.float64)
                rms = _m.sqrt(float((E ** 2).mean()))
                print(f"{n:4d} {p:9d} {len(reps):8d} {cry:12d} {E.mean():13.3f}"
                      f" {np.abs(E).mean():13.3f} {np.abs(E).mean()/cry:8.4f}"
                      f" {rms/cry:10.4f} {sd_model:12.4f}"
                      f" {100*np.mean(E < 0):6.2f}")
            lo = hi
        print()


# ==================================================================== part E
def part_E():
    print("=" * 78)
    print("E. THE MOMENT PROFILE  M(kappa) = mean_w |E(w)|^kappa")
    print("   (log-convex in kappa; integer kappa are lattice counts)")
    print("=" * 78)
    import math as _m
    for n, p in ((16, 65537), (16, 160001), (32, 65537), (32, 160001)):
        s = n // 2
        cry = comb(n // 2, s // 2)
        alpha, reps = setup(n, p)
        P = coeffs(n, p, alpha, reps)
        E = np.abs(P[:, s].astype(np.float64))
        row = []
        for k in (0.5, 1.0, 2.0, 3.0, 4.0):
            row.append(_m.log2((E ** k).mean()) / k - _m.log2(cry))
        print(f"  n={n:3d} p={p:7d}  log2( M(k)^(1/k) / crystal ) at "
              f"k=1/2,1,2,3,4 : " + " ".join(f"{x:7.3f}" for x in row))
    print()
    print("  (Cauchy-Schwarz bounds the k=1 column by the k=2 column;")
    print("   the gap between those two columns is the loss at this n.)")


# ==================================================================== part F
def part_F():
    print()
    print("=" * 78)
    print("F. PRECISION CONTROL: float64 vs exact fixed point at n=64")
    print("=" * 78)
    n, s, p = 64, 32, 1153
    alpha, reps = setup(n, p)
    r = reps[:12]
    a = coeffs(n, p, alpha, r)[:, s]
    b = coeffs_fixed(n, p, alpha, r, B=200)[:, s]
    rel = np.max(np.abs(a - b) / np.maximum(np.abs(b), 1.0))
    print(f"  max relative difference over 12 cosets : {rel:.3e}")
    print(f"  float64 is {'ADEQUATE' if rel < 1e-4 else 'NOT adequate'} at n=64")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "ABCDEF"
    if "A" in which:
        part_A()
    if "B" in which:
        part_B()
    if "C" in which:
        part_C()
    if "D" in which:
        part_D()
    if "E" in which:
        part_E()
    if "F" in which:
        part_F()
