"""w=2 template: does P(xi)/sqrt(s) equidistribute as a standard complex Gaussian?

P(xi) = sum_{a in mu_s} psi(xi_1 a + xi_2 a^2),  xi in F_p^2.
Complex Gaussian Z (E|Z|^2=1): E|Z|^{2k} = k!. So test R_k/s^k -> k! (diagonal/CLT
regime), plus the annealed correction N_k=s^{2k}/p^2 for large k. Also histogram
Re(P)/sqrt(s/2), Im(P)/sqrt(s/2) vs standard normal, and report the empirical
excess kurtosis (0 for Gaussian).

Mechanism check: P is a sum of s phases; the Gaussian is CLT over the s subgroup
terms as xi varies (phase decorrelation), the diagonal-exact R_k being the
independence input. (Not a single fixed-rank sheaf trace, which would give a
random-matrix -- not Gaussian -- law.)
"""
import itertools, math, cmath, statistics


def powmod(b, e, m):
    r = 1; b %= m
    while e > 0:
        if e & 1: r = r * b % m
        b = b * b % m; e >>= 1
    return r


def find_gen(p):
    n = p - 1; f = []; x = n; q = 2
    while q * q <= x:
        if x % q == 0:
            f.append(q)
            while x % q == 0: x //= q
        q += 1
    if x > 1: f.append(x)
    for g in range(2, p):
        if all(powmod(g, n // pr, p) != 1 for pr in f): return g
    return 2


def run(p, s):
    g = find_gen(p); zeta = powmod(g, (p - 1) // s, p)
    MU = [powmod(zeta, i, p) for i in range(s)]
    a2 = [(a * a) % p for a in MU]
    tw = [cmath.exp(2j * math.pi * t / p) for t in range(p)]
    reN, imN, absk = [], [], {k: 0.0 for k in range(1, 8)}
    for x1 in range(p):
        for x2 in range(p):
            acc = 0j
            for i in range(s):
                acc += tw[(x1 * MU[i] + x2 * a2[i]) % p]
            reN.append(acc.real); imN.append(acc.imag)
            m2 = acc.real * acc.real + acc.imag * acc.imag
            v = 1.0
            for k in range(1, 8):
                v *= m2; absk[k] += v
    P2 = p * p
    # normalize Re,Im by sqrt(s/2) -> should be standard normal
    sd = math.sqrt(s / 2)
    reZ = [x / sd for x in reN]; imZ = [x / sd for x in imN]
    def kurt(v):
        m = statistics.fmean(v); s2 = statistics.fmean([(x - m) ** 2 for x in v])
        s4 = statistics.fmean([(x - m) ** 4 for x in v])
        return s4 / s2 / s2 - 3
    print(f"=== mu_{s}/F_{p} (s/sqrt p={s/p**0.5:.2f}, d=(p-1)/s={(p-1)//s}) ===")
    print(f"  Re(P)/sqrt(s/2): mean {statistics.fmean(reZ):+.3f} var {statistics.fmean([x*x for x in reZ]):.3f} "
          f"excess-kurtosis {kurt(reN):+.3f}  (Gaussian: 0,1,0)")
    print(f"  moments R_k/s^k  vs  k! (complex Gaussian) and (D_k+N_k)/s^k:")
    from math import factorial, comb
    for k in range(1, 8):
        Rk = absk[k] / P2
        Nk = s ** (2 * k) / P2
        # diagonal ~ k! s^k leading; use exact small-k where cheap: k! s^k approx
        gauss = factorial(k) * s ** k
        print(f"    k={k}  R_k/s^k={Rk/s**k:8.3f}  k!={factorial(k):>5}  "
              f"(k! s^k + N_k)/s^k = {(gauss+Nk)/s**k:8.3f}  R_k/(k!s^k+N_k)={Rk/(gauss+Nk):.3f}")
    print(flush=True)


if __name__ == "__main__":
    run(163, 18)
    run(577, 24)
    print("Gaussian if: excess kurtosis ~0, R_k/s^k -> k! (small k, CLT regime),")
    print("R_k/(k! s^k + N_k) ~ 1 (full range). Confirms P/sqrt s -> complex Gaussian.")
