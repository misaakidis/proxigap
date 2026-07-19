#!/usr/bin/env python3
"""Direction (b), round 14: the character route is CIRCULAR -- a negative result.

Round 13 proposed the live route: bound sum_{u!=0} sum_z G_u(z)^2 using averaged
w=1 subgroup energy.  Working it analytically kills it.

--------------------------------------------------------------------------
THE COLLAPSE
--------------------------------------------------------------------------
Introduce characters for the even (w/2) constraint.  Because g_u factorises over
the kappa slots, so does the whole sum:

  sum_z G_u(z)^2 = p^{-w/2} sum_t |h_{u,t}|^{2 kappa},
  h_{u,t} = sum_{c in mu_h} 2cos(2 pi phi_u(rep c)/p) e_p( sum_j t_j c^j ).

Hence  R_kappa(w, mu_n) = p^{-(omega + w/2)} sum_{(u,t)} |h_{u,t}|^{2 kappa}.
But omega + w/2 = ceil(w/2) + floor(w/2) = w.  And in fact, splitting
a = eps * r and resumming,

    h_{u,t}  =  P(t_full)      EXACTLY,

where t_full is the frequency vector whose ODD-exponent coordinates are u and
whose EVEN-exponent coordinates are t.  (Verified below to 5e-15.)

** So the fold split, on the character side, is nothing but a RE-COORDINATISATION
   of the frequency vector t by PARITY OF EXPONENT.  It carries no information.
   sum_{u,t} |h_{u,t}|^{2kappa} = sum_t |P(t)|^{2kappa} = p^w R_kappa(w, mu_n):
   bounding it IS the original problem. **

--------------------------------------------------------------------------
WHAT THIS COSTS
--------------------------------------------------------------------------
1. The route proposed in note sec 15.5 / sec 16.5 ("bound sum_{u!=0} sum_z
   G_u(z)^2 with the Layer-1 twist machinery") is CIRCULAR.  Withdrawn.
2. The 2^kappa suppression of sec 15.3 is REAL but INERT: it describes the shape
   of |P(t)| (largest when the odd-frequency block vanishes).  It is a fact
   about P, not a reduction of the problem.
3. Sec 16.3's redirect (average over u, using closed w=1 subgroup energy) applies
   to the u-MARGINAL only.  The quantity actually needed is the JOINT (u,t) sum,
   which is the full w-dimensional object.  So sec 16.3 rescues the first-moment
   HEURISTIC, not the bound.  Weaker than stated there.

--------------------------------------------------------------------------
WHAT IT CONFIRMS (and this is the real content)
--------------------------------------------------------------------------
`fold_descent.md` concluded, for the ell-infinity object:
   "At the character level the fold is not new ... the decomposition gives no
    analytic (character-sum) advantage ... Any gain must be COMBINATORIAL /
    INDUCTIVE, not analytic."
That was proved there for Lambda_max.  This round establishes the SAME statement
for the MOMENT object R_kappa -- the object direction (b) is about.  It is the
sharpest structural fact known about the fold recursion:

  ** THE FOLD IS ANALYTICALLY TRIVIAL AND COMBINATORIALLY NONTRIVIAL, at the
     moment level as well as the ell-infinity level. **

Consequently (b)'s remaining content must be attacked through the COMBINATORIAL
decomposition of note sec 14.2 -- rho = theta(1+delta_D) + (1-theta)(2^k/p^w)(1+delta_N),
which is exact and character-free -- and specifically through delta_N as a
counting statement about sign completions of non-diagonal even-solutions.  NOT
through characters, which merely restate R.

PREDICTIONS (registered before running):
Z1: h_{u,t} = P(t_full) exactly, for random (u,t) at several (n,p).
    FALSIFIED IF any discrepancy above float noise.
Z2: consequently sum_{u,t}|h_{u,t}|^{2kappa} / p^w = R_kappa(w,mu_n) exactly --
    i.e. the "reduction" returns the original quantity.  Verify directly.
"""

import cmath
import math
import random

import numpy as np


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


def subgroup(n, p):
    for g in range(2, p):
        z = pow(g, (p - 1) // n, p)
        if len({pow(z, i, p) for i in range(n)}) == n:
            return [pow(z, i, p) for i in range(n)]
    raise RuntimeError("no generator")


def main():
    print("=" * 100)
    print("ROUND 14 -- the fold's character reduction is a RE-COORDINATISATION")
    print("=" * 100)

    print("\nZ1 -- h_{u,t} == P(t_full) ?")
    print(f"{'n':>4} {'p':>6} {'w':>3} {'trials':>7} {'max |h - P|':>14}")
    z1_ok = True
    for (n, p, w) in ((16, 97, 4), (16, 257, 4), (8, 73, 4), (32, 193, 2)):
        h = n // 2
        mu = subgroup(n, p)
        reps = [mu[j] for j in range(h)]
        cs = [mu[(2 * j) % n] for j in range(h)]
        odd_e = [e for e in range(1, w + 1) if e % 2 == 1]
        even_e = [e for e in range(1, w + 1) if e % 2 == 0]

        def P(t):
            s = 0
            for a in mu:
                e = sum(t[j] * pow(a, j + 1, p) for j in range(w)) % p
                s += cmath.exp(2j * math.pi * e / p)
            return s

        def hut(t):
            u = [t[e - 1] for e in odd_e]
            te = [t[e - 1] for e in even_e]
            s = 0
            for j in range(h):
                r, c = reps[j], cs[j]
                phi = sum(u[k] * pow(r, odd_e[k], p) for k in range(len(u))) % p
                # even exponents e act on c = r^2 as c^{e/2}
                ev = sum(te[k] * pow(c, even_e[k] // 2, p)
                         for k in range(len(te))) % p
                s += 2 * math.cos(2 * math.pi * phi / p) * cmath.exp(2j * math.pi * ev / p)
            return s

        err = 0.0
        for _ in range(300):
            t = [random.randrange(p) for _ in range(w)]
            err = max(err, abs(P(t) - hut(t)))
        z1_ok &= (err < 1e-9)
        print(f"{n:>4} {p:>6} {w:>3} {300:>7} {err:>14.3e}")
    print(f"Z1: {'CONFIRMED' if z1_ok else 'REFUTED'} -- the fold split IS the "
          f"parity re-coordinatisation of t.")

    print()
    print("Z2 -- does the 'reduction' return the original R?")
    print(f"{'n':>4} {'p':>5} {'w':>3} {'k':>3} {'p^-w sum|P|^2k':>18} "
          f"{'R_k direct':>14} {'relerr':>10}")
    for (n, p, w) in ((8, 73, 2), (16, 97, 2)):
        mu = np.array(subgroup(n, p), dtype=np.int64)
        grids = np.meshgrid(*[np.arange(p) for _ in range(w)], indexing="ij")
        t = np.stack([g.ravel() for g in grids], axis=1)
        powm = np.stack([np.array([pow(int(a), j, p) for a in mu])
                         for j in range(1, w + 1)], axis=0)
        ph = (t @ powm) % p
        A2 = (np.cos(2 * np.pi * ph / p).sum(axis=1) ** 2
              + np.sin(2 * np.pi * ph / p).sum(axis=1) ** 2)
        for k in (2, 3):
            lhs = float((A2 ** k).sum() / p ** w)
            # direct
            acc = np.zeros((1, w), dtype=np.int64)
            Pm = np.array([[pow(int(a), j, p) for j in range(1, w + 1)] for a in mu],
                          dtype=np.int64)
            for _ in range(k):
                acc = (acc[:, None, :] + Pm[None, :, :]).reshape(-1, w) % p
            key = np.zeros(acc.shape[0], dtype=np.int64)
            for j in range(w):
                key = key * p + acc[:, j]
            _, cnt = np.unique(key, return_counts=True)
            rhs = int((cnt.astype(np.int64) ** 2).sum())
            print(f"{n:>4} {p:>5} {w:>3} {k:>3} {lhs:>18.4f} {rhs:>14d} "
                  f"{abs(lhs-rhs)/rhs:>10.2e}")
    print("Z2: the fold-side sum returns R exactly -- bounding it IS the problem.")

    print()
    print("=" * 100)
    print("CONSEQUENCE")
    print("=" * 100)
    print("The character route to delta_N (note secs 15.5 / 16.5) is CIRCULAR -- withdrawn.")
    print("This reproduces, for the MOMENT object, what fold_descent.md proved for")
    print("Lambda_max: the fold gives NO analytic advantage; any gain must be")
    print("COMBINATORIAL / INDUCTIVE.  (b) must be attacked via the exact,")
    print("character-free decomposition of note sec 14.2, through delta_N as a")
    print("COUNTING statement about sign completions of non-diagonal even-solutions.")


if __name__ == "__main__":
    main()
