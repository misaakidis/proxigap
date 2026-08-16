#!/usr/bin/env python3
"""ROUND 89 -- P-M1's route (ii): the exact duality identity for the bad-gamma count.

THEOREM 89.1.  For linear C over F_q of length n, dimension k, dual C^perp, and any
f1,f2, write A_w(x) = #{c in C : wt(x-c) = w}.  MacWilliams for cosets gives

    A_w(x) = q^{-(n-k)} * sum_{u in C^perp} K_w(wt(u)) chi(<u,x>)

and summing over the LINE x = f1 + gamma f2 kills every u with <u,f2> != 0:

  ** sum_gamma A_w(f1+gamma f2) = q^{1-(n-k)} sum_{u in D} K_w(wt(u)) chi(<u,f1>),
     D := C^perp ∩ f2^perp,  |D| = |C^perp|/q. **

Summing w <= t replaces K_w by the Fourier transform of the Hamming BALL,
Bhat(j) := sum_{w<=t} K_w(j), so

  ** #bad gamma <= q^{1-(n-k)} sum_{u in D} Bhat(wt(u)) chi(<u,f1>) **

with u = 0 contributing exactly the annealed/GV term Vol(t) * q^{1-(n-k)}.

THE DUAL, CORRECTLY.  On mu_n the dual of RS[mu_n,k] is NOT RS[mu_n,n-k].  The GRS
multiplier is v_x = 1/prod_{y!=x}(x-y) = 1/(n x^{n-1}) ∝ x, so

  ** C^perp = { (x * g(x))_{x in mu_n} : deg g < n-k } = degrees 1 .. n-k. **

(<x^a, x^{b+1}> = sum_x x^{a+b+1} = 0 since 1 <= a+b+1 <= n-1.)  Because the dual is
MDS its weight distribution is exactly known -- which is what P-M1's route (ii) asks
for, and what the Delsarte LP (measured dead, 0.9669n bits of overshoot) discards
along with the character phases.

All arithmetic in Z[zeta_p] is exact (integer coefficient vectors mod sum zeta^t = 0).
"""
import itertools
import random
from cmath import exp, pi
from math import comb


def roots_of_unity(p, n):
    g = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) != 1)
    w = pow(g, (p - 1) // n, p)
    return [pow(w, i, p) for i in range(n)]


def rs_shift(L, m, p, off=0):
    """evaluations of polynomials of degrees off .. off+m-1."""
    return [tuple(sum(c[j] * pow(x, j + off, p) for j in range(m)) % p for x in L)
            for c in itertools.product(range(p), repeat=m)]


_KC = {}


def krawtchouk(n, q, w, j):
    key = (n, q, w, j)
    if key not in _KC:
        _KC[key] = sum((-1) ** i * (q - 1) ** (w - i)
                       * comb(j, i) * comb(n - j, w - i)
                       for i in range(w + 1))
    return _KC[key]


def wt(v):
    return sum(1 for a in v if a)


def canon(v):
    m = v[0]
    return tuple(x - m for x in v)


def verify_dual(C, Cp, p, trials=40000):
    bad = 0
    for _ in range(trials):
        a, b = random.choice(C), random.choice(Cp)
        bad += bool(sum(x * y for x, y in zip(a, b)) % p)
    return bad


def main():
    random.seed(89)
    for (p, n, k) in ((17, 8, 4),):
        q = p
        L = roots_of_unity(p, n)
        C = rs_shift(L, k, p, 0)
        Cp = rs_shift(L, n - k, p, 1)        # degrees 1..n-k  <-- the fix
        print("=" * 96)
        print(f"ROUND 89 -- p={p} n={n} k={k} (rho={k/n})  |C|={len(C):,}  "
              f"|C^perp|={len(Cp):,}")
        print("=" * 96)
        print(f"  dual check (degrees 1..{n-k}): "
              f"{verify_dual(C, Cp, p)} violations in 40000 random pairs")

        # ---- (1) MacWilliams per coset, all weights ------------------------
        x = tuple(random.randrange(p) for _ in range(n))
        ok = 0
        for w in range(n + 1):
            lhs = sum(1 for c in C
                      if wt(tuple((a - b) % p for a, b in zip(x, c))) == w)
            v = [0] * p
            for u in Cp:
                v[sum(a * b for a, b in zip(u, x)) % p] += krawtchouk(n, q, w, wt(u))
            t = [0] * p
            t[0] = lhs * q ** (n - k)
            ok += (canon(v) == canon(t))
        print(f"  (1) MacWilliams per coset, exact: {ok}/{n+1} weights")

        # ---- (2) the LINE identity ------------------------------------------
        ok2 = 0
        for _ in range(3):
            f1 = tuple(random.randrange(p) for _ in range(n))
            f2 = tuple(random.randrange(p) for _ in range(n))
            D = [u for u in Cp if sum(a * b for a, b in zip(u, f2)) % p == 0]
            for w in (n - 2, n - 1):
                lhs = 0
                for g in range(p):
                    xx = tuple((a + g * b) % p for a, b in zip(f1, f2))
                    lhs += sum(1 for c in C
                               if wt(tuple((a - b) % p
                                           for a, b in zip(xx, c))) == w)
                v = [0] * p
                for u in D:
                    v[sum(a * b for a, b in zip(u, f1)) % p] += \
                        krawtchouk(n, q, w, wt(u))
                t = [0] * p
                t[0] = lhs * q ** (n - k - 1)
                ok2 += (canon(v) == canon(t))
        print(f"  (2) the line identity: {ok2}/6   (|D| = {len(D):,} "
              f"= |C^perp|/q = {len(Cp)//q:,})")

        # ---- (3) where the mass sits ----------------------------------------
        print(f"\n  (3) the ball transform Bhat(j) = sum_{{w<=t}} K_w(j), and the "
              f"dual mass by weight")
        t_ball = (n - k) // 2
        print(f"      t = {t_ball} (unique decoding);  dual min distance = k+1 "
              f"= {k+1}")
        print(f"      {'f2':>9} {'j':>3} {'A_j(D)':>9} {'Bhat(j)':>14} "
              f"{'|S_j|':>12} {'|Bhat*S_j|':>16}")
        crystal = tuple(1 if i % 2 == 0 else 0 for i in range(n))
        for name, fixed in (("random", None), ("crystal", crystal)):
            f1 = tuple(random.randrange(p) for _ in range(n))
            f2 = fixed or tuple(random.randrange(p) for _ in range(n))
            D = [u for u in Cp if sum(a * b for a, b in zip(u, f2)) % p == 0]
            byj = {}
            for u in D:
                j = wt(u)
                e = sum(a * b for a, b in zip(u, f1)) % p
                d = byj.setdefault(j, [0, [0] * p])
                d[0] += 1
                d[1][e] += 1
            for j in sorted(byj):
                cnt, vec = byj[j]
                S = sum(c * exp(2j * pi * e / p) for e, c in enumerate(vec))
                B = sum(krawtchouk(n, q, w, j) for w in range(t_ball + 1))
                print(f"      {name:>9} {j:>3} {cnt:>9,} {B:>14,} "
                      f"{abs(S):>12.2f} {abs(B*S):>16,.4g}")
        print()


if __name__ == "__main__":
    main()
