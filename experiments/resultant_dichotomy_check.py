"""Numeric validation of the window-zero/resultant dichotomy (heights_and_the_window.md §1),
REFINED VERSION after first-run finding: Phi_1 = X-1 always divides a collision difference
(f_D(1) = |M|-|M'| = 0), so the raw Res(f_D, X^n-1) is always 0; the dichotomy's content is in
the cyclotomic-split form. We test, for random signed k-sparse f in Z[X], deg < n, n = 2^v:

  Split f = prod_{d | n} Phi_d^{a_d} * h  (h cyclotomic-free w.r.t. divisors of X^n - 1).
  J      = {j mod n : f(g^j) ≡ 0 mod p}         (g of order n in F_p)
  J_ex   = {j : f(zeta^j) = 0 in char 0}  = {j : a_{n/gcd(n,j)} > 0}
  J_acc  = J \\ J_ex
  (a) v_p(Res(h, X^n-1)) >= #J_acc
  (b) |Res(h, X^n-1)| <= 2^n * k^(n/2)          (Mahler-based height bound)
  (c) #J_acc <= (n + (n/2)*log2 k)/log2 p        (the delta_p bound, from (a)+(b))
Reports max #J_acc vs bound (c) and any violations of (a)/(b)/(c).
"""
import random
from math import log2, gcd
from sympy import Poly, symbols, div, ZZ, cyclotomic_poly, resultant

X = symbols('X')

def find_gen_mu_n(n, p):
    for a in range(2, p):
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return a
    raise ValueError

def split_cyclotomic(f_dict, n):
    """Return (h, mult) where h = f with all Phi_d (d | n) factors removed, mult[d] = a_d."""
    f = Poly.from_dict({(e,): c for e, c in f_dict.items()}, X, domain=ZZ)
    mult = {}
    d = 1
    while d <= n:
        phi = Poly(cyclotomic_poly(d, X), X, domain=ZZ)
        a = 0
        while True:
            q, r = div(f, phi, domain=ZZ)
            if r.is_zero:
                f, a = q, a + 1
            else:
                break
        mult[d] = a
        d *= 2
    return f, mult

def run_cell(n, p, k, trials, rng):
    g = find_gen_mu_n(n, p)
    pows = [pow(g, j, p) for j in range(n)]
    bound_c = (n + (n / 2) * log2(k)) / log2(p)
    maxJacc, viol_a, viol_b, viol_c, n_deg = 0, 0, 0, 0, 0
    for _ in range(trials):
        exps = rng.sample(range(n), k)
        f = {e: rng.choice([1, -1]) for e in exps}
        h, mult = split_cyclotomic(f, n)
        if h.is_zero:
            n_deg += 1
            continue
        exact = {j for j in range(n) if mult[n // gcd(n, j)] > 0}
        J = {j for j in range(n)
             if sum(c * pow(pows[j], e, p) for e, c in f.items()) % p == 0}
        Jacc = J - exact
        maxJacc = max(maxJacc, len(Jacc))
        R = int(resultant(h, Poly(X**n - 1, X, domain=ZZ)))
        assert R != 0
        if abs(R) > 2**n * k**(n / 2):
            viol_b += 1
        vp = 0
        Rv = abs(R)
        while Rv % p == 0:
            Rv //= p
            vp += 1
        if vp < len(Jacc):
            viol_a += 1
        if len(Jacc) > bound_c:
            viol_c += 1
    return maxJacc, bound_c, viol_a, viol_b, viol_c, n_deg

def main():
    rng = random.Random(680)
    hdr = f"{'n':>4} {'p':>7} {'k':>3} {'maxJacc':>8} {'bound(c)':>9} {'viol_a':>7} {'viol_b':>7} {'viol_c':>7}"
    print(hdr)
    for n, plist in [(16, [17, 97, 449, 12049]), (32, [97, 257, 3137, 12097])]:
        for p in plist:
            assert (p - 1) % n == 0
            for k in [4, 8, 12]:
                mj, b, va, vb, vc, nd = run_cell(n, p, k, trials=200, rng=rng)
                print(f"{n:>4} {p:>7} {k:>3} {mj:>8} {b:>9.2f} {va:>7} {vb:>7} {vc:>7}")

if __name__ == '__main__':
    main()
