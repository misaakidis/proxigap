#!/usr/bin/env python3
"""What makes a prime HOT?  The full spectrum of the quadratic Weyl sum over mu_n.

Full-window censuses with the rotation-normalised evaluator show that Conj:SA's constant is set by
RARE primes, not typical ones:

      n     sup_p Sum_z C(h,2)   hot p        typical (orbit-Poisson n^2/72)
      32     64                  1217          14
      64   1088                  7937          57
     128   1216                 33409         228
     256   7680                 65537 = n^2+1  910

5-65x above the typical prime, with h_max = 2 at every hot prime -- so the excess is entirely in the
NUMBER of colliding pairs.  Conj:SA is a sup-over-p statement, so this is the part that matters.

WHERE TO LOOK.  With  S(u,v) = sum_{x in mu_n} e_p(ux + v x^2),

      R_3  =  Sum_z G(z)^2  =  (1/p^2) Sum_{u,v} |S(u,v)|^6 ,       Exc = R_3 - D_3 ,

and Sum_z C(h,2) = Exc/72 up to the degenerate-multiset correction.  So a prime is hot exactly when
the SIXTH moment of |S| is large -- i.e. when the quadratic Weyl sum over mu_n has unusually large
values.  A single near-complete resonance |S| ~ n contributes n^6/p^2 ~ n^2 to R_3 all by itself,
which is the observed scale.  This script computes the whole spectrum and tests that.

The sum is computed by p FFTs of length p: for fixed v the array a_v[x] = e_p(v x^2) supported on
mu_n has DFT equal to S(.,v).  O(p^2 log p) total.

Usage: python3 experiments/hot_prime_weyl_spectrum.py n p [p ...]
"""
import sys, os
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from window_sum_numpy import isprime
from hmax_window_and_omega import mu_general as mu


BINS = [0, 1, 2, 3, 4, 5, 6, 99]     # in units of sqrt(n)


def spectrum(n, p):
    """returns (R3, max|S|, top |S| per v, and the |S|^6 mass split by |S|/sqrt(n) band)"""
    U = np.asarray(mu(n, p), dtype=np.int64)
    U2 = (U * U) % p
    w = np.exp(2j * np.pi * np.arange(p) / p)          # e_p(k)
    m2 = m4 = m6 = 0.0
    mx = 0.0
    top = []
    band = np.zeros(len(BINS) - 1)
    cnt = np.zeros(len(BINS) - 1)
    LAM = np.array([1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5])
    N = np.zeros(len(LAM))
    edges = np.array(BINS, dtype=float) * n ** 0.5
    for v in range(p):
        a = np.zeros(p, dtype=complex)
        np.add.at(a, U, w[(v * U2) % p])
        S = np.fft.fft(a)                               # S[u] = sum_x a[x] e^{2 pi i u x / p}
        A = np.abs(S)
        A2 = A * A
        A6 = A2 * A2 * A2
        m2 += float(A2.sum()); m4 += float((A2 * A2).sum())
        m6 += float(A6.sum())
        N += (A[None, :] >= (LAM[:, None] * n ** 0.5)).sum(axis=1)
        k = np.clip(np.searchsorted(edges, A, side='right') - 1, 0, len(BINS) - 2)
        band += np.bincount(k, weights=A6, minlength=len(BINS) - 1)
        cnt += np.bincount(k, minlength=len(BINS) - 1)
        j = int(A.argmax())
        if A[j] > mx:
            mx = float(A[j])
        top.append((float(A[j]), v, j))
    top.sort(reverse=True)
    return m6 / p ** 2, mx, top[:3], band / p ** 2, cnt, m2 / p ** 2, m4 / p ** 2, (LAM, N)


def main(n, ps):
    D3 = 6 * n ** 3 - 9 * n ** 2 + 4 * n
    print(f"n = {n}   D_3 = {D3}   sqrt(n) = {n**0.5:.1f}   "
          f"Gaussian max ~ sqrt(2 n ln p) = {(2*n*np.log(4*n*n))**0.5:.1f}")
    print("mass of R_3 = p^-2 Sum |S|^6, split by |S|/sqrt(n) band -- 'bulk or tail?'")
    hdr = "  ".join(f"[{BINS[i]},{BINS[i+1]})" for i in range(len(BINS) - 1))
    print(f"{'p':>8} {'Exc':>10} {'Exc/n^2':>8} {'max|S|/sqrt n':>13} | {hdr}")
    base = None
    for p in ps:
        R3, mx, top, band, cnt, m2, m4, (LAM, N) = spectrum(n, p)
        Exc = R3 - D3
        prof = "  ".join(f"{b:9.0f}" for b in band)
        print(f"{p:8d} {Exc:10.0f} {Exc/n**2:8.2f} {mx/n**0.5:13.2f} | {prof}")
        # the moment ladder: 2nd is trivial, 4th is EXACTLY 2-universality (R_2), 6th is Conj:SA
        print(f"{'':8} moments: p^-2 Sum|S|^2 = {m2:.1f} (=n={n}) ;  p^-2 Sum|S|^4 = {m4:.1f} "
              f"(= R_2 = 2n^2-n = {2*n*n-n}) ;  p^-2 Sum|S|^6 = {R3:.1f} (= R_3)")
        # the large-values profile N(lambda) = #{|S| >= lambda sqrt n}, against the free Chebyshev
        # bound 2 p^2 lambda^-4, the interval profile p^2 lambda^-6, and the Gaussian p^2 e^-lambda^2
        print(f"{'':8} {'lambda':>7} {'N(lam)':>10} {'N/p^2':>10} {'lam^-4 (free)':>13} "
              f"{'lam^-6 (interval)':>17} {'e^-lam^2 (truth)':>16} {'fitted delta':>12}")
        for i, lam in enumerate(LAM):
            r = N[i] / p ** 2
            dl = (-np.log(r) / np.log(lam) - 4) if r > 0 else float('nan')
            print(f"{'':8} {lam:7.1f} {N[i]:10.0f} {r:10.2e} {2*lam**-4.:13.2e} "
                  f"{lam**-6.:17.2e} {np.exp(-lam*lam):16.2e} {dl:12.2f}")
        if base is None:
            base = band
        else:
            print(f"{'':8} {'delta vs first':>29} | " + "  ".join(f"{b:9.0f}" for b in band - base))
        sys.stdout.flush()


if __name__ == "__main__":
    n = int(sys.argv[1])
    main(n, [int(a) for a in sys.argv[2:]])
