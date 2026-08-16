#!/usr/bin/env python3
"""ROUND 111 part D -- the decisive scaling test for Open 109-A.

Open 109-A asks for  mean_w |E(w)| <= 2^127  at (n,s,p) = (256,130,2^255),
i.e. within a factor 7.2 of the crystal C(128,65) = 2^124.15.

R109 measured mean/crystal <= 1.22 -- but at n=16 and at primes BELOW the
background threshold, and (round 111 part C) five of its eight primes are
exceptional.  This script measures the same ratio in the regime that actually
models the prize:

    p  >>  C(n, n/2) / C(n/2, n/4)          [background << crystal]
    p  not exceptional                       [N(0) = crystal]

and watches how the ratio moves as n doubles, against the antipodal model's
standard deviation sqrt(T(n,s)) / crystal, which grows like 2^{Theta(n)}.

E(w) is estimated by sampling w uniformly from F_p^* (it depends only on the
coset w mu_n, and cosets are equidistributed under uniform w).
"""
import sys
from math import comb, log2, sqrt
import numpy as np

sys.path.insert(0, "experiments")
from prize_round111_selfreciprocal_20260816 import (  # noqa: E402
    is_prime, model_second_moment)


def order_n_element(n, p, rng):
    """alpha of exact order n in F_p^*."""
    while True:
        x = int(rng.integers(2, p - 1))
        a = pow(x, (p - 1) // n, p)
        if pow(a, n // 2, p) != 1 and pow(a, n, p) == 1:
            return a


def find_prime_1_mod(n, target):
    p = target - (target - 1) % n + 1
    while True:
        if is_prime(p):
            return p
        p += n


def sample_E(n, s, p, alpha, W, rng, batch=20000):
    """mean/mean-abs/rms of E(w) = e_s(z(w)) over W uniform samples."""
    half = n // 2
    powers = [pow(alpha, i, p) for i in range(half)]
    tot = tot_abs = tot_sq = 0.0
    neg = 0
    mx = 0.0
    done = 0
    while done < W:
        b = min(batch, W - done)
        ws = rng.integers(1, p, size=b, dtype=np.int64) if p < 2**62 else None
        if ws is None:
            ws = np.array([rng.integers(1, p) for _ in range(b)], dtype=object)
        ang = np.empty((b, half), dtype=np.float64)
        for j in range(b):
            t = int(ws[j])
            for i in range(half):
                ang[j, i] = (t * powers[i]) % p
        c = 2.0 * np.cos(2.0 * np.pi * ang / p)
        P = np.zeros((b, n + 1))
        P[:, 0] = 1.0
        deg = 0
        for i in range(half):
            new = P.copy()
            new[:, 1:deg + 2] += c[:, i:i + 1] * P[:, 0:deg + 1]
            new[:, 2:deg + 3] += P[:, 0:deg + 1]
            P = new
            deg += 2
        E = P[:, s]
        tot += E.sum()
        tot_abs += np.abs(E).sum()
        tot_sq += float((E.astype(np.float64) ** 2).sum())
        neg += int((E < 0).sum())
        mx = max(mx, float(np.abs(E).max()))
        done += b
    return tot / W, tot_abs / W, sqrt(tot_sq / W), neg / W, mx


def main():
    rng = np.random.default_rng(20260816)
    print("=" * 100)
    print("D. mean_w|E(w)| / crystal  IN THE CRYSTAL-DOMINATED REGIME")
    print("=" * 100)
    print(f"{'n':>4} {'p':>16} {'p/thresh':>9} {'W':>8} {'crystal':>14}"
          f" {'meanE/cry':>10} {'mean|E|/cry':>11} {'rms/cry':>10}"
          f" {'sd/cry mdl':>11} {'%neg':>6} {'max/cry':>9}")
    for n in (8, 16, 32, 64):
        s = n // 2
        cry = comb(n // 2, s // 2)
        thresh = comb(n, s) / cry           # background = crystal at this p
        T = model_second_moment(n, s)
        sd_model = sqrt(float(T) - float(cry) ** 2) / cry
        for mult in (1, 10, 100, 1000):
            p = find_prime_1_mod(n, int(thresh * mult))
            if p < 3 * n:
                continue
            alpha = order_n_element(n, p, rng)
            W = 200000 if n <= 32 else 60000
            W = min(W, max(2000, (p - 1) // n))
            m, ma, rms, fneg, mx = sample_E(n, s, p, alpha, W, rng)
            print(f"{n:4d} {p:16d} {p/thresh:9.1f} {W:8d} {cry:14d}"
                  f" {m/cry:10.4f} {ma/cry:11.4f} {rms/cry:10.4f}"
                  f" {sd_model:11.4g} {100*fneg:6.2f} {mx/cry:9.2f}")
        print()
    print("Reference: log2(sd/crystal) in the antipodal model")
    for n, s in ((8, 4), (16, 8), (32, 16), (64, 32), (128, 64), (256, 130)):
        cry = comb(n // 2, s // 2)
        T = model_second_moment(n, s)
        print(f"   n={n:4d}: log2 crystal={log2(cry):7.2f}  "
              f"log2 sd={log2(T)/2:7.2f}  log2(sd/crystal)={log2(T)/2-log2(cry):7.2f}")


if __name__ == "__main__":
    main()
