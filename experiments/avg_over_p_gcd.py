#!/usr/bin/env python3
"""
Brainstorm G (average over p) with Theorem L: the two-form GCD.

V = {sum a_i = sum b_i, sum a_i^2 = sum b_i^2} subset G_m^6, forms
  F1(zeta) = sum a_i - sum b_i          (deg 1) in Z[zeta_n]
  F2(zeta) = sum a_i^2 - sum b_i^2      (deg 2) in Z[zeta_n]  (= Z[zeta_{n/2}] since squares)
For zeta = (a,b) in mu_n^6 with a_i = zeta_n^{alpha_i}, b_i = zeta_n^{beta_i}.

Average bound (Job 1):
  sum_{p in [P,2P], p=1(n)} excess(p,n) <= sum_{zeta nondeg} omega_{[P,2P]}(gcd(N(F1),N(F2)))
where N(.) = Norm_{Q(zeta_n)/Q}.  omega_{[P,2P]} counts prime divisors in [P,2P].

We compute N(F1), N(F2) EXACTLY (CRT over primes q=1 mod n; N = Res(x^{n/2}+1, g)),
then gcd, log gcd, largest prime factor, and the tail statistics that decide whether
  sum_zeta log gcd  <<  C n^4     (the tail the average theorem needs at P~n^2).
"""
import math, random
from sympy import primerange, factorint, gcd as sgcd


def crt(mods, res):
    from functools import reduce
    M = 1
    for m in mods:
        M *= m
    x = 0
    for m, r in zip(mods, res):
        Mi = M // m
        x += r * Mi * pow(Mi, -1, m)
    return x % M, M


def norm_exact(cvec, n, qprimes):
    """N = Res(x^{n/2}+1, g), g = sum_t cvec[t] x^t (t<n/2), via CRT over qprimes (q=1 mod n)."""
    m = n // 2
    # bound |N| <= 6^m  (each of the m conjugate factors has modulus <= 6)
    bound = 2 * 6**m
    mods, res, prod = [], [], 1
    for q, w in qprimes:               # w = primitive n-th root mod q
        val = 1
        # powers wk = w^k for odd k
        for k in range(1, n, 2):
            wk = pow(w, k, q)
            # g(wk) = sum_t cvec[t] wk^t
            acc = 0; wp = 1
            for t in range(m):
                if cvec[t]:
                    acc = (acc + cvec[t]*pow(wk, t, q)) % q
            val = (val * (acc % q)) % q
        mods.append(q); res.append(val); prod *= q
        if prod > bound:
            break
    x, M = crt(mods, res)
    return x - M if x > M // 2 else x


def make_qprimes(n, want):
    out = []
    q = 10**9
    while len(out) < want:
        q += 1
        if q % n != 1:
            continue
        from sympy import isprime, primitive_root
        if isprime(q):
            g0 = primitive_root(q)
            out.append((q, pow(g0, (q-1)//n, q)))
    return out


def forms_cvec(alpha, beta, n, square):
    """coefficient vector (len n/2) of F = sum zeta^{e a} - sum zeta^{e b}, e=2 if square else 1."""
    m = n // 2
    c = [0]*n
    mul = 2 if square else 1
    for a in alpha:
        c[(mul*a) % n] += 1
    for b in beta:
        c[(mul*b) % n] -= 1
    return [c[t] - c[t+m] for t in range(m)]     # reduce mod x^{m}+1


def gcd_distribution(n, samples, seed=0):
    rng = random.Random(seed)
    qp = make_qprimes(n, 14)
    logN_sum = 0.0; loggcd_sum = 0.0
    n_gcd1 = 0; n_nondeg = 0
    maxlargeprime = 1; n_largeprime = 0
    Pthr = n*n                       # p ~ n^2 (critical); "large" = prime >= P/2
    loggcd_over_logN = []
    for _ in range(samples):
        alpha = [rng.randrange(n) for _ in range(3)]
        beta = [rng.randrange(n) for _ in range(3)]
        N1 = norm_exact(forms_cvec(alpha, beta, n, False), n, qp)
        N2 = norm_exact(forms_cvec(alpha, beta, n, True), n, qp)
        if N1 == 0 or N2 == 0:
            continue                 # degenerate (on V) -- not excess
        n_nondeg += 1
        g = math.gcd(N1, N2)
        lg = math.log(g) if g > 1 else 0.0
        lN = math.log(min(abs(N1), abs(N2)))
        logN_sum += lN; loggcd_sum += lg
        if g == 1:
            n_gcd1 += 1
        else:
            loggcd_over_logN.append(lg/lN if lN > 0 else 0.0)
            # largest prime factor of the gcd
            fac = factorint(g)
            lp = max(fac)
            if lp > maxlargeprime:
                maxlargeprime = lp
            if lp >= Pthr//2:
                n_largeprime += 1
    mean_loggcd = loggcd_sum/n_nondeg
    mean_logN = logN_sum/n_nondeg
    return dict(n=n, nondeg=n_nondeg, frac_gcd1=n_gcd1/n_nondeg,
                mean_loggcd=mean_loggcd, mean_logN=mean_logN,
                ratio=mean_loggcd/mean_logN if mean_logN > 0 else 0.0,
                maxlargeprime=maxlargeprime, n_largeprime=n_largeprime,
                Pthr=Pthr,
                # extrapolated sum over all n^6 zeta:
                sum_loggcd_est=mean_loggcd*(n**6),
                target_n4=float(n**4))


def main():
    print("="*100)
    print("GCD DISTRIBUTION of (N(F1), N(F2)) over sampled zeta in mu_n^6")
    print("  tail the average theorem needs (P~n^2):  sum_zeta log gcd  <=  C n^4")
    print("="*100)
    print(f"  {'n':>4} {'samples':>8} {'frac gcd=1':>10} {'mean log gcd':>13} "
          f"{'mean log|N|':>12} {'ratio':>8} {'#large-p':>9} {'max prime':>12} "
          f"{'n^6*mean':>12} {'n^4':>10}")
    for n, samp in [(16, 3000), (32, 3000), (64, 2000), (128, 1000), (256, 600)]:
        d = gcd_distribution(n, samp)
        print(f"  {n:>4} {d['nondeg']:>8} {d['frac_gcd1']:>10.4f} "
              f"{d['mean_loggcd']:>13.4f} {d['mean_logN']:>12.2f} {d['ratio']:>8.4f} "
              f"{d['n_largeprime']:>9} {d['maxlargeprime']:>12} "
              f"{d['sum_loggcd_est']:>12.2e} {d['target_n4']:>10.2e}")
    print()
    print("  ratio = mean log gcd / mean log|N|   (CZ/Levin predict -> 0, 'log gcd << eps log N')")
    print("  #large-p = #sampled zeta whose gcd has a prime factor >= P/2 ~ n^2/2")
    print("  n^6*mean = extrapolated sum_zeta log gcd ; compare to target n^4")


if __name__ == "__main__":
    main()
