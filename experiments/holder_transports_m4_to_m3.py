#!/usr/bin/env python3
"""HOLDER TRANSPORTS m=4 DOWN TO m=3: Conj:SA follows from M_4 = O(n^4).

THE_RESIDUE records that there is NO TRANSPORT THEOREM IN m anywhere in the corpus and
calls m-uniformity THE BINDING DIFFICULTY.  The moment ladder supplies one, in the
downward direction, for free.

    M_k := (1/p^2) sum_{u,v in F_p} |S(u,v)|^{2k},   S(u,v) = sum_{x in mu_n} e_p(ux+vx^2)

k |-> log M_k is CONVEX (Holder), so   M_3 <= sqrt(M_2 * M_4)   and M_2 = 2n^2 - n is EXACT
(two power sums determine a 2-multiset: 2(n^2-n) + n orderings).  Hence

        Exc = M_3 - D_3  <=  sqrt((2n^2 - n) * M_4)  -  D_3,      D_3 = 6n^3 - 9n^2 + 4n

and asymptotically sqrt(2n^2 * 24n^4) = 6.93 n^3 against D_3 ~ 6n^3, so

        *** M_4 = O(n^4)  ==>  Conj:SA WITH C ~ 1 ***

not a tight constant -- only GAUSSIAN ORDER at k=4.  And k=4 is where the corpus's ONLY
closed rung lives (N_sp(n,4,p) <= (n-3)/12 by the conic method).  That is the point: the
transport moves the difficulty to the one place something is already proved.

THE COMPUTATION, exact and fast.  Naively M_k costs p^2 * n.  But for fixed v,
S(u,v) = sum_x e_p(v x^2) e_p(u x) is the DISCRETE FOURIER TRANSFORM of
f_v(x) = e_p(v x^2) * 1_{mu_n}(x), so ALL p values of u come from ONE length-p FFT.  Cost
drops to p^2 log p, which is what makes n = 64 and beyond reachable.

WHAT WOULD KILL IT.  If M_4 / (24 n^4) grows with n rather than staying bounded, the
transport still holds but its input is false and the route dies.  Measured ratios so far
were 0.695, 0.872, 0.940 at n = 8, 16, 32 -- RISING toward 1, which is exactly the
ambiguous case, so larger n is the whole test.

BIT-GAIN ON harith: ZERO unless M_4 = O(n^4) is proved.  This is a conditional reduction.
"""
import numpy as np
from math import sqrt, factorial

def pf(x):
    f, d = [], 2
    while d * d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f

def legal(n, k=2):
    out, p = [], n * n
    while len(out) < k and p <= 4 * n * n:
        if p > 2 and p % n == 1 and all(p % d for d in range(2, int(p**0.5) + 1)):
            out.append(p)
        p += 1
    return out

def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p-1)//q, p) != 1 for q in set(pf(p-1))):
            z = pow(c, (p-1)//n, p)
            xs = np.array([pow(z, j, p) for j in range(n)], dtype=np.int64)
            assert len(set(xs.tolist())) == n
            return xs
    raise RuntimeError

def moments(n, p, kmax=4):
    """M_k for k=1..kmax, exactly, via one length-p FFT per v."""
    xs = mun(n, p)
    x2 = (xs * xs) % p
    E = np.exp(2j * np.pi * np.arange(p) / p)      # e_p(t) table
    acc = np.zeros(kmax + 1)
    f = np.empty(p, dtype=np.complex128)
    for v in range(p):
        f[:] = 0
        np.add.at(f, xs, E[(v * x2) % p])          # f_v(x) = e_p(v x^2) on mu_n
        A2 = np.abs(np.fft.fft(f)) ** 2            # |S(u,v)|^2 for every u
        t = np.ones_like(A2)
        for k in range(1, kmax + 1):
            t = t * A2
            acc[k] += t.sum()
    return [acc[k] / p**2 for k in range(1, kmax + 1)]

print("=" * 96)
print("HOLDER: Exc <= sqrt(M_2 * M_4) - D_3, with M_2 = 2n^2 - n exact.  Does M_4 stay O(n^4)?")
print("=" * 96)
print(f"{'n':>5} {'p':>7} {'M2':>12} {'2n^2-n':>10} {'M3':>16} {'D3':>12} {'Exc':>10}"
      f" {'M4':>18} {'M4/24n^4':>9} {'Holder Exc<=':>13} {'/n^3':>7} {'holds?':>7}")
rows = []
for n in (8, 16, 32, 64):
    for p in legal(n, 2):
        M1, M2, M3, M4 = moments(n, p, 4)
        D3 = 6*n**3 - 9*n**2 + 4*n
        exc = M3 - D3
        hb = sqrt(M2 * M4) - D3
        ok = exc <= hb + 1e-6
        assert abs(M1 - n) < 1e-6 * n, f"Parseval failed: {M1} vs {n}"
        assert abs(M2 - (2*n*n - n)) < 1e-4 * n*n, f"M2 failed: {M2} vs {2*n*n-n}"
        print(f"{n:>5} {p:>7} {M2:>12.1f} {2*n*n-n:>10} {M3:>16.1f} {D3:>12} {exc:>10.1f}"
              f" {M4:>18.1f} {M4/(24*n**4):>9.5f} {hb:>13.1f} {hb/n**3:>7.4f} {str(ok):>7}")
        rows.append((n, p, M4/(24*n**4), hb/n**3, exc/n**3))

print("\nSCALING OF THE TWO NUMBERS THAT DECIDE IT")
print(f"{'n':>5} {'M4/(24 n^4)':>13} {'Holder bound / n^3':>20} {'measured Exc / n^3':>20}")
for n in (8, 16, 32, 64):
    sel = [r for r in rows if r[0] == n]
    if sel:
        print(f"{n:>5} {max(s[2] for s in sel):>13.5f} {max(s[3] for s in sel):>20.4f}"
              f" {max(s[4] for s in sel):>20.5f}")
print("\nGaussian reference: M_4 = 4! n^4 = 24 n^4, and sqrt(2n^2 * 24n^4) = 6.93 n^3 vs D_3 ~ 6n^3,")
print("so the asymptotic Holder bound is Exc <= 0.93 n^3 PROVIDED M_4 stays at Gaussian order.")
