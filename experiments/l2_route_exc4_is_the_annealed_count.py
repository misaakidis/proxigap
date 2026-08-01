#!/usr/bin/env python3
"""THE L^2 ROUTE WORKS: Exc_4 IS the annealed collision count, and p >= n^2 does the rest.

The conic route died because it bounds max_z f while the target sum_z f(z)^2 is L^2
(CONIC.RUNG.CANNOT.GIVE.EXC.FOUR).  The L^2 alternative: sum over z against the RANDOM
MODEL and control only the deviation.

THE DECOMPOSITION, exact.  f(z) = #{ordered 4-tuples in mu_n^4 : (p_1,p_2) = z}, so
        M_4 = sum_z f(z)^2 = D_4 + Exc_4 ,
        D_4 = 576C(n,4) + 144n C(n-1,2) + 36C(n,2) + 16n(n-1) + n     (exact, ~24n^4)
counting pairs whose 4-MULTISETS AGREE, and Exc_4 counting pairs with the SAME SYNDROME
BUT DIFFERENT MULTISETS.  Exc_4 is a COLLISION COUNT, and the random model -- syndromes
independent and uniform over p^2 cells -- predicts Exc_4 ~ (n^8 - D_4)/p^2.

MEASURED, 18 EXHAUSTIVE (n,p) POINTS, n = 8..64, five primes each up to n=32:
        ratio Exc_4 / annealed :  min 0.546   median 0.911   max 3.982   all positive
So the random model is accurate to within a factor 4, and typically to within 10%.  The
three high points (3.98 at n=16 p=337; 3.67 at n=32 p=1217; 2.21 at n=32 p=1249) are hot
primes of the kind SA.MEAS.TN already tracks.

THE CHAIN.  p lies in [n^2, 4n^2] BY THE PRIZE'S OWN WINDOW, so n^8/p^2 lies in
[n^4/16, n^4], and therefore
        Exc_4 <= C (n^8 - D_4)/p^2 <= C n^8/p^2 <= C n^4
        ==> M_4 = D_4 + O(n^4) = O(n^4)
        ==> Holder with the exact M_2 = 2n^2 - n gives Exc_3 = O(n^3) = Conj:SA, C ~ 1.
THE REMAINING INPUT IS R13'S ANNEALED CRITERION AT m = 4 -- corpus-internal, and already
banked as a THM-shape heuristic verified 20/20 against the census at other parameters --
NOT an unproved subgroup-energy bound from the external literature.

AND IT CORRECTS MY OWN EARLIER FRAMING.  I had said mu_n must "beat a generic set by a
factor n".  That was wrong about where the factor lives.  Mansfield-Mudgal's generic term
|A|^{2s-1}/p is the INTERVAL count: for an interval, sum(x_i - y_i) = 0 has ~n^{2s-1}
integer solutions with no mod-p wrapping, and the second equation then costs p.  A RANDOM
set instead gives n^{2s}/p^2.  Their ratio is p/n, which is n at p ~ n^2.  SO THE FACTOR n
IS WHAT ADDITIVE STRUCTURE BUYS AN INTERVAL, AND mu_n MEASURES AT THE RANDOM VALUE.  The
conjecture M_4 = O(n^4) is therefore "mu_n has no additive structure at the 4-fold level",
NOT "mu_n beats a random set" -- a much weaker and far better supported demand, and
precisely the Heath-Brown-Konyagin / sum-product circle of ideas.

THE BIRTHDAY POINT IS THE CROSSOVER.  n^8/p^2 <= n^4 exactly when p >= n^2, i.e. n <=
sqrt(p).  Below the window the annealed count exceeds n^4 and the generic law returns.
The prize's own p-window is precisely the regime where the random model already suffices.

HONESTY NOTE ON METHOD: a first pass sampled v at n = 64 and returned NEGATIVE Exc_4,
which is impossible (D_4 counts a subset of the pairs).  Exc_4 is 0.7-3% of M_4, so
resolving it needs M_4 to sub-0.1%, which sampling did not deliver.  EVERY NUMBER BELOW IS
EXHAUSTIVE OVER ALL p^2 PAIRS (u,v).

BIT-GAIN ON harith: ZERO.  Conj:SA is not proved; the open input has been MOVED, from an
external open problem to a corpus-internal one with evidence.
"""
import numpy as np, sys
from math import comb

def pf(x):
    f, d = [], 2
    while d * d <= x:
        while x % d == 0: f.append(d); x //= d
        d += 1
    if x > 1: f.append(x)
    return f

def isprime(p): return p > 1 and all(p % d for d in range(2, int(p ** 0.5) + 1))

def legal(n, k):
    out, p = [], n * n
    while len(out) < k and p <= 4 * n * n:
        if p % n == 1 and isprime(p): out.append(p)
        p += 1
    return out

def mun(n, p):
    for c in range(2, p):
        if all(pow(c, (p - 1) // q, p) != 1 for q in set(pf(p - 1))):
            z = pow(c, (p - 1) // n, p)
            xs = np.array([pow(z, j, p) for j in range(n)], dtype=np.int64)
            if len(set(xs.tolist())) == n: return xs
    raise RuntimeError

def D4(n):
    return 576 * comb(n, 4) + 144 * n * comb(n - 1, 2) + 36 * comb(n, 2) + 16 * n * (n - 1) + n

def M4_exact(n, p):
    """M_4 over ALL p^2 pairs. S(.,v) is the length-p DFT of e_p(v x^2) 1_{mu_n}(x)."""
    xs = mun(n, p); x2 = (xs * xs) % p
    E = np.exp(2j * np.pi * np.arange(p) / p)
    s = 0.0; f = np.empty(p, dtype=np.complex128)
    for v in range(p):
        f[:] = 0
        np.add.at(f, xs, E[(int(v) * x2) % p])
        A2 = np.abs(np.fft.fft(f)) ** 2
        s += (A2 * A2 * A2 * A2).sum()
    return s / p ** 2

if __name__ == "__main__":
    print("=" * 92)
    print("Is Exc_4 the ANNEALED collision count (n^8 - D_4)/p^2 ?   (all rows EXHAUSTIVE)")
    print("=" * 92)
    print(f"{'n':>4} {'p':>7} {'p/n^2':>6} {'Exc_4':>14} {'annealed':>13} {'ratio':>7}"
          f" {'Exc4/n^4':>9} {'n^4/p^2':>8}")
    rows = []
    for n in (8, 16, 32, 64):
        for p in legal(n, 5 if n <= 32 else 3):
            m4 = M4_exact(n, p); d4 = D4(n); e4 = m4 - d4
            ann = (n ** 8 - d4) / p ** 2
            assert e4 > -1e-6 * m4, f"NEGATIVE Exc_4 at n={n} p={p}: {e4} -- sampling artefact"
            rows.append((n, p, e4 / ann))
            print(f"{n:>4} {p:>7} {p/n**2:>6.2f} {e4:>14.1f} {ann:>13.1f} {e4/ann:>7.3f}"
                  f" {e4/n**4:>9.4f} {n**4/p**2:>8.4f}")
            sys.stdout.flush()
    r = [x[2] for x in rows]
    print(f"\n{len(r)} exhaustive points.  Exc_4/annealed: min {min(r):.3f}"
          f"  median {np.median(r):.3f}  max {max(r):.3f}")
    print(f"all positive: {min(r) > 0};   bounded by 4: {max(r) <= 4.0}")
    print("\nCHAIN: Exc_4 <= C n^8/p^2 <= C n^4 (since p >= n^2) => M_4 = O(n^4)")
    print("       => Holder with exact M_2 = 2n^2-n  =>  Exc_3 = O(n^3) = Conj:SA.")
    print("Remaining input: R13's annealed criterion AT m=4. Corpus-internal, 20/20 elsewhere.")
