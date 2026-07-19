"""Target E': decompose the excess into (first condition) x (conditional second).

The two conditions are

    x := sum a_i - sum b_i = 0   in F_p     [lives in Z[zeta_s]]
    y := sum a_i^2 - sum b_i^2 = 0 in F_p   [lives in Z[zeta_{s/2}], since a^2 in mu_{s/2}
                                             -- this is the FRI fold, one level down]

Write
    E_p := #{(A,B) in mu_s^3 x mu_s^3 : x = 0 mod p}          (first condition alone)
    R_p := #{(A,B) : x = 0 and y = 0 mod p}  = R_3(F_p)
    E_C, R_C := the corresponding characteristic-zero counts,
so that
    excess_1 := E_p - E_C     (excess for the FIRST condition alone)
    excess   := R_p - R_C     (the quantity Target E is about)

The birthday model says excess_1 ~ s^6/p and excess ~ excess_1/p.  So the spike
at a bad prime must come from ONE of two places:

  (a) an inflated excess_1 -- unusually many pairs already match on the 1st
      condition;  or
  (b) an inflated CONDITIONAL rate P(y=0 | x=0) -- the two conditions are
      correlated at that prime.

This distinguishes them.  E_p costs only O(s^3) (collision-count on sum a),
far cheaper than R_p, so wide scans are affordable.

THEOREM (proved in notes/targetEprime.md Sec 2), which is what makes the question
well-posed: for s = 2^v, every orbit contributing to `excess` has BOTH x != 0 and
y != 0 in characteristic zero.  So no C-degenerate family can supply a "free"
condition; the two conditions are genuinely independent constraints.
"""

from collections import defaultdict

from sympy import isprime


def find_gen(p):
    x, fac, q = p - 1, [], 2
    while q * q <= x:
        if x % q == 0:
            fac.append(q)
            while x % q == 0:
                x //= q
        q += 1
    if x > 1:
        fac.append(x)
    for g in range(2, p):
        if all(pow(g, (p - 1) // pr, p) != 1 for pr in fac):
            return g
    raise ValueError


def mu(p, s):
    g = find_gen(p)
    z = pow(g, (p - 1) // s, p)
    return [pow(z, i, p) for i in range(s)]


def E_first(p, s):
    """#{(A,B) : sum a = sum b mod p}, via collision counting on sum a."""
    m = mu(p, s)
    c = defaultdict(int)
    for a in m:
        for b in m:
            ab = (a + b) % p
            for d in m:
                c[(ab + d) % p] += 1
    return sum(v * v for v in c.values())


def R_full(p, s):
    m = mu(p, s)
    c = defaultdict(int)
    for a in m:
        for b in m:
            s2 = (a + b) % p
            q2 = (a * a + b * b) % p
            for d in m:
                c[((s2 + d) % p, (q2 + d * d) % p)] += 1
    return sum(v * v for v in c.values())


def primes_mod(s, lo, hi, cap=None):
    out, p = [], max(lo, s + 1)
    while p <= hi and (cap is None or len(out) < cap):
        if p % s == 1 and isprime(p):
            out.append(p)
        p += 1
    return out


if __name__ == "__main__":
    for s in [64, 96]:
        # characteristic-zero values = min over large p
        big = primes_mod(s, 60 * s * s, 200 * s * s, cap=6)
        E_C = min(E_first(p, s) for p in big)
        R_C = min(R_full(p, s) for p in big)
        print(f"=== s={s}:  E_C={E_C}  R_C={R_C} ===")
        print(f"{'p':>7}{'p/s^2':>7}{'excess_1':>10}{'s^6/p':>10}{'r1':>7}"
              f"{'excess':>9}{'excess_1/p':>12}{'r2':>7}")
        ps = primes_mod(s, int(0.5 * s * s), int(3 * s * s))
        rows = []
        for p in ps:
            e1 = E_first(p, s) - E_C
            ex = R_full(p, s) - R_C
            rows.append((ex, p, e1))
        rows.sort(reverse=True)
        for ex, p, e1 in rows[:8]:
            b1 = s ** 6 / p
            b2 = e1 / p if e1 else 0
            print(f"{p:>7}{p/s**2:>7.2f}{e1:>10}{b1:>10.0f}"
                  f"{e1/b1:>7.2f}{ex:>9}{b2:>12.1f}"
                  f"{(ex/b2 if b2 else 0):>7.2f}")
        print()
