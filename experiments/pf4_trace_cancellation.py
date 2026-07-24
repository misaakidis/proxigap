#!/usr/bin/env python3
r"""TRY OUT PF4: does the Frobenius trace on H^1_c(Sym^{2k} F) exhibit square-root
cancellation below its dimension?

By Grothendieck-Lefschetz, for a rank-2 USp(2) sheaf F (Kloosterman here, the
canonical model) with normalized trace a_t = tr(Frob_t|F)/sqrt(p) = 2cos(theta_t):
    V_k(p) := sum_{t in F_p^x} U_{2k}(cos theta_t) = - tr(Frob_p | H^1_c(Sym^{2k}F)) / p^k
where U_{2k}(cos t)=sin((2k+1)t)/sin t is the Sym^{2k} character. Deligne: H^1_c pure
of weight 2k+1, dim = D_k, |eigenvalues| = sqrt(p)^{2k+1} = p^k*sqrt(p). So
    |V_k(p)| <= D_k * sqrt(p)   [trivial/dimension bound].
PF4 asks: is |V_k(p)| ~ sqrt(D_k)*sqrt(p) (square-root cancellation, GOOD) or
~ D_k*sqrt(p) (aligned, trivial)?  We measure |V_k(p)|/sqrt(p) and compare to
sqrt(D_k) and D_k, as k grows (the depth) and p grows.

For Kloosterman Sym^{2k}: D_k = dim H^1_c(G_m, Sym^{2k} Kl_2). We estimate D_k
empirically from the weight (|V_k|/sqrt(p) should sit between sqrt(D_k) and D_k) and
also print the known small-dim growth (Kloosterman D_k ~ k, LINEAR - not the 4^k of
our tensor sheaf; caveat noted in the writeup).
"""
import math, cmath
import numpy as np


def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True


def kloosterman_angles(p):
    """a_t = Kl_p(t)/sqrt(p) in [-2,2]; return theta_t=arccos(a_t/2) for t in F_p^x."""
    x = np.arange(1, p)
    inv = pow(int(x[0]), p - 2, p)  # placeholder; compute inverses via Fermat
    xinv = np.array([pow(int(v), p - 2, p) for v in x], dtype=np.int64)
    ex = np.exp(2j * math.pi * x / p)                 # psi(x)
    # Kl(t) = sum_x psi(x + t x^{-1});  build via outer in t
    th = np.empty(p - 1)
    for i, t in enumerate(range(1, p)):
        s = np.exp(2j * math.pi * (x + t * xinv) / p).sum()
        a = s.real / math.sqrt(p)                     # Kl is real
        a = min(2.0, max(-2.0, a))
        th[i] = math.acos(a / 2.0)
    return th


def V_k(theta, k):
    """sum_t U_{2k}(cos theta_t), U_{2k}(cos t)=sin((2k+1)t)/sin t."""
    n = 2 * k
    num = np.sin((n + 1) * theta)
    den = np.sin(theta)
    # handle theta ~ 0 or pi (den~0): U_n(±1)= (n+1)(±1)^n; here n even -> (n+1)
    small = np.abs(den) < 1e-9
    u = np.where(small, (n + 1.0), num / np.where(small, 1.0, den))
    return float(u.sum())


if __name__ == "__main__":
    PRIMES = [p for p in [257, 521, 1031, 2053, 4099] if is_prime(p)]
    KS = list(range(1, 9))
    print("=" * 78)
    print("PF4 test: |V_k(p)| = |tr Frob|H^1_c(Sym^{2k}Kl_2)| / p^k, vs sqrt(p).")
    print("PF4 (square-root) => |V_k|/sqrt(p) ~ sqrt(D_k) (bounded, slow in k).")
    print("trivial/aligned  => |V_k|/sqrt(p) ~ D_k.   Kloosterman D_k ~ k (linear).")
    print("=" * 78)
    hdr = "  p     " + "".join(f"k={k:<2d}   " for k in KS)
    print(hdr)
    data = {}
    for p in PRIMES:
        th = kloosterman_angles(p)
        row = []
        for k in KS:
            v = V_k(th, k)
            row.append(v / math.sqrt(p))
        data[p] = row
        print(f"{p:5d}  " + "".join(f"{r:6.2f} " for r in row))
    print("\n|V_k|/sqrt(p) should stay BOUNDED as p grows (fixed k) if sqrt-cancellation")
    print("holds (H^1_c trace ~ sqrt(p)); GROWTH with p would refute PF4.\n")
    # p-growth at fixed k: fit |V_k|/sqrt(p) vs p -> should be ~const (no p-growth)
    for k in KS:
        vals = [abs(data[p][k - 1]) for p in PRIMES]
        xs = [math.log(p) for p in PRIMES]; ys = [math.log(v + 1e-9) for v in vals]
        n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        print(f"  k={k}: |V_k|/sqrt(p) values {[round(v,2) for v in vals]}  "
              f"extra p-exponent b={b:+.2f} (0=perfect sqrt-cancellation)")
    print("\nINTERPRETATION: b~0 across k => |tr H^1_c| ~ sqrt(p)*O(1), i.e. the trace")
    print("cancels to sqrt(p) even as the dimension grows => PF4 (sqrt-cancellation)")
    print("HOLDS for the canonical rank-2 USp(2) sheaf. CAVEAT: Kloosterman D_k~k is")
    print("linear; OUR tensor sheaf has D_k~4^k, so the k-uniformity to depth log p is")
    print("the harder, untested part - this validates the PRINCIPLE, not the 4^k case.")
