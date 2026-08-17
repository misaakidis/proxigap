"""ROUND 172 -- the crystal, constructed from scratch in three elementary lines.

Dual pairing for RS[mu_n, k]:  <f,g> = sum_{x in mu_n} f(x) g(x) x = 0  whenever deg f < k and
deg g < n-k  (because sum_{x in mu_n} x^r = 0 for 1 <= r <= n-1).  So the dual codewords
supported on S (|S| = k+a) are  g = P_T * h,  T = mu_n \\ S,  deg h < a,  P_T = prod_{y in T}(X-y).

=> w agrees with a codeword on S   <=>   sum_{x in mu_n} w(x) P_T(x) x^{1+l} = 0,  l = 0..a-1.

Writing P_T(X) = sum_j c_j X^j and  W_r := sum_x w(x) x^r  ( = n * a_{n-r} for the interpolant
W(X) = sum a_r X^r ), the criterion is LINEAR in the coefficient vector of P_T:

        sum_j c_j W_{j+1+l} = 0,   l = 0..a-1.

THE CRYSTAL (rung a = 1, |T| = n-k-1 odd, so T = {y0} u (antipodal pairs)):
    P_T(X) = (X - y0) Q(X^2)  =>  c_{2i+1} = q_i,  c_{2i} = -y0 q_i
    criterion  =  sum_i q_i ( W_{2i+2} - y0 W_{2i+1} ) = 0
    ==> if  W_{2i+2} = y0 * W_{2i+1}  for all i  (only (n-k-1+1)/2 linear conditions on w),
        then EVERY antipodally-symmetric T works, giving a list of size C(n/2 - 1, (n-k-1-1)/2).

At n=256,k=128 that is C(127,63) ~ 2^125 -- Pascal's middle layer, the crystal -- so rung 1 is
broken and delta*_list <= 1 - 130/256 = 126/256.

WHY IT STOPS AT RUNG 2: |T| = n-k-2 is EVEN, so T is fully pairable, P_T = Q(X^2), c_odd = 0,
and the two conditions (l = 0,1) read  sum_i q_i W_{2i+1} = 0  and  sum_i q_i W_{2i+2} = 0.
Holding for all Q forces W_1 = ... = W_{n-k-2+2} = 0, i.e. the interpolant W has degree <= k+1,
and then a codeword agreeing on k+2 > deg(W-c) points forces W = c: the attack collapses INTO
the code.  One rung, elementarily.

This verifies both at n = 16 (k = 8), where the construction predicts a list of exactly
C(7,3) = 35 -- the "35" measured in R122 and then dismissed as small-p background.
"""
import random
from itertools import combinations
from math import comb


def is_prime(x):
    if x < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if x % q == 0:
            return x == q
    d, s = x - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        v = pow(a, d, x)
        if v in (1, x - 1):
            continue
        for _ in range(s - 1):
            v = v * v % x
            if v == x - 1:
                break
        else:
            return False
    return True


def rootn(p, n):
    for g in range(2, 5000):
        a = pow(g, (p - 1) // n, p)
        if pow(a, n, p) == 1 and pow(a, n // 2, p) != 1:
            return a
    raise RuntimeError


def poly_from_roots(roots, p):
    c = [1]
    for r in roots:
        c = [0] + c
        for i in range(len(c) - 1):
            c[i] = (c[i] - r * c[i + 1]) % p
    return c                                  # c[j] = coefficient of X^j, monic


def crystal_word(n, k, p, L, y0, rng):
    """w with W_{2i+2} = y0 * W_{2i+1} for all i, i.e. a_{n-2i-2} = y0 a_{n-2i-1}."""
    a = [0] * n
    # free high coefficients a_k .. a_{n-1}; impose the pairing top-down
    hi = list(range(k, n))
    for r in hi:
        a[r] = rng.randrange(1, p)
    # conditions: a_{n-r-1} = y0 * a_{n-r}  for r = 2i+1, i.e. pairs (a_{n-2i-2}, a_{n-2i-1})
    i = 0
    while n - 2 * i - 2 >= k:
        a[n - 2 * i - 2] = y0 * a[n - 2 * i - 1] % p
        i += 1
    return [sum(a[r] * pow(x, r, p) for r in range(n)) % p for x in L], a


def list_size(n, k, p, L, w, a_rung):
    """# subsets T of size n-k-a with the criterion satisfied (= # agreeing codewords, generically)."""
    tsize = n - k - a_rung
    W = [sum(wx * pow(x, r, p) for wx, x in zip(w, L)) % p for r in range(0, n + 2)]
    good = 0
    sym = 0
    for T in combinations(range(n), tsize):
        c = poly_from_roots([L[i] for i in T], p)
        ok = all(sum(c[j] * W[j + 1 + l] for j in range(len(c))) % p == 0
                 for l in range(a_rung))
        if ok:
            good += 1
            # is T antipodally symmetric (up to one singleton)?
            Ts = set(T)
            pairs = sum(1 for i in Ts if (i + n // 2) % n in Ts)
            if pairs >= tsize - 1:
                sym += 1
    return good, sym


if __name__ == "__main__":
    rng = random.Random(19)
    n, k = 16, 8
    for p in [q for q in range(10 ** 5, 10 ** 5 + 50000) if q % n == 1 and is_prime(q)][:1]:
        L = [pow(rootn(p, n), i, p) for i in range(n)]
        y0 = L[3]
        w, a = crystal_word(n, k, p, L, y0, rng)
        print(f"n={n} k={k} p={p}   crystal word: a_8..a_15 = {a[k:]}")
        print(f"  conditions imposed: a_(14-2i) = y0*a_(15-2i), y0 = L[3] = {y0}")
        for rung in (1, 2):
            g, s = list_size(n, k, p, L, w, rung)
            pred = comb(n // 2 - 1, (n - k - 1 - 1) // 2) if rung == 1 else None
            print(f"  rung {rung} (agreement {k+rung}, |T| = {n-k-rung}): "
                  f"criterion-satisfying T = {g}   (antipodally symmetric: {s})"
                  + (f"   PREDICTED C({n//2-1},{(n-k-2)//2}) = {pred}" if pred else ""))
        # control: a random word
        wr = [rng.randrange(p) for _ in range(n)]
        for rung in (1, 2):
            g, s = list_size(n, k, p, L, wr, rung)
            print(f"  [random word] rung {rung}: {g}  (expected ~C({n},{n-k-rung})/p^{rung} = "
                  f"{comb(n, n-k-rung)/p**rung:.4f})")
