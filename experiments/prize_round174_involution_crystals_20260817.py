"""ROUND 174 -- are there OTHER crystals?  One per fixed-point-free involution of mu_n.

R172: T <-> a monic degree-d divisor of X^n - 1, and the rung-1 criterion is the single linear
condition  sum_j c_j(T) W_{j+1} = 0.  The crystal works because antipodal T have
P_T = (X - y0) Q(X^2): the family spans only (n-k)/2 dimensions, so one word can annihilate the
whole band.

But  x -> -x  is not the only fixed-point-free involution of mu_n.  The Mobius maps preserving
mu_n are the rotations x -> zeta x and the INVERSIONS x -> c/x.  The inversion has fixed points
iff x^2 = c is solvable in mu_n, i.e. iff c is a square; so for every NON-SQUARE c in mu_n
(there are n/2 of them) the map  iota_c : x -> c/x  is a fixed-point-free involution.

Its pairs are {y, c/y}, and  (X-y)(X-c/y) = X^2 - (y + c/y) X + c,  so an iota_c-symmetric set
has
        P_T(X) = X^m * Q( X + c/X ),   i.e.  span{ X^{m-i} (X^2+c)^i },
a JOUKOWSKI/CHEBYSHEV pullback -- exactly the second exceptional family of R170 (the fold's
involution quotient).  The span again has dimension (n-k)/2, so the same trick applies:

        ==>  there should be  1 + n/2  distinct crystals, all of the same size C(n/2-1, (n-k-2)/2).

This tests it at n = 16 (predicted count 35, as for the antipodal crystal).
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


def polymul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return r


def poly_from_roots(roots, p):
    c = [1]
    for r in roots:
        c = polymul(c, [(-r) % p, 1], p)
    return c


def nullspace(rows, ncol, p):
    """basis of {W : rows . W = 0} over F_p."""
    A = [r[:] for r in rows]
    piv, r = [], 0
    for c in range(ncol):
        pr = next((i for i in range(r, len(A)) if A[i][c] % p), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        iv = pow(A[r][c], p - 2, p)
        A[r] = [v * iv % p for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(ncol)]
        piv.append(c)
        r += 1
    free = [c for c in range(ncol) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncol
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-A[i][f]) % p
        basis.append(v)
    return basis


def run(n, k, p, mode, rng):
    """mode = 'antipodal' or ('inversion', c_exponent_odd)."""
    al = rootn(p, n)
    L = [pow(al, i, p) for i in range(n)]
    d = n - k - 1                       # |T|
    m = d // 2                          # number of pairs
    j0 = 0
    y0 = L[j0]
    if mode == "antipodal":
        pair = lambda i: (i + n // 2) % n
        # invariant basis: (X - y0) * X^{?} ... antipodal pairs give Q(X^2)
        base = [poly_from_roots([], p)]
        blocks = [[0] * (2 * i) + [1] for i in range(m + 1)]        # X^{2i}
    else:
        ce = mode[1]
        c = L[ce % n]
        pair = lambda i: (ce - i) % n
        # basis X^{m-i} (X^2 + c)^i
        blocks = []
        for i in range(m + 1):
            b = [1]
            for _ in range(i):
                b = polymul(b, [c % p, 0, 1], p)                     # X^2 + c
            b = [0] * (m - i) + b                                    # X^{m-i}
            blocks.append(b)
    lin = [(-y0) % p, 1]                                             # X - y0
    fam = [polymul(lin, b, p) for b in blocks]
    # rows: for each basis poly P,  sum_j c_j W_{j+1} = 0  ->  row[j] = c_j (W indexed 1..d+1)
    rows = [[(P[j] if j < len(P) else 0) for j in range(d + 1)] for P in fam]
    ns = nullspace(rows, d + 1, p)
    assert ns, "no admissible W"
    W1 = [0] * (d + 1)
    for b in ns:
        t = rng.randrange(1, p)
        W1 = [(x + t * y) % p for x, y in zip(W1, b)]
    W = [0] + W1                                                     # W[r] for r = 1..d+1

    good, sym = 0, 0
    for T in combinations(range(n), d):
        cT = poly_from_roots([L[i] for i in T], p)
        if sum(cT[j] * W[j + 1] for j in range(d + 1)) % p:
            continue
        good += 1
        Ts = set(T)
        if sum(1 for i in Ts if pair(i) in Ts) >= d - 1:
            sym += 1
    return good, sym, len(ns)


if __name__ == "__main__":
    rng = random.Random(11)
    n, k = 16, 8
    p = next(q for q in range(10 ** 5, 10 ** 5 + 50000) if q % n == 1 and is_prime(q))
    pred = comb(n // 2 - 1, (n - k - 2) // 2)
    print(f"n={n} k={k} p={p};  predicted crystal size C({n//2-1},{(n-k-2)//2}) = {pred}")
    print(f"fixed-point-free involutions of mu_{n}: x -> -x, and x -> c/x for the "
          f"{n//2} non-square c\n")
    g, s, dim = run(n, k, p, "antipodal", rng)
    print(f"  antipodal  x -> -x      : T-count = {g:>3}  (symmetric {s:>3})  "
          f"W-space dim {dim}")
    for ce in range(1, n, 2):                       # odd exponents = non-squares
        g, s, dim = run(n, k, p, ("inversion", ce), rng)
        flag = "MATCH" if g == pred else "differs"
        print(f"  inversion  x -> a^{ce:<2}/x     : T-count = {g:>3}  (symmetric {s:>3})  "
              f"W-space dim {dim}   {flag}")
    # control: an inversion with SQUARE c (has fixed points) should NOT give a clean crystal
    for ce in (0, 2):
        g, s, dim = run(n, k, p, ("inversion", ce), rng)
        print(f"  [control] square c = a^{ce}: T-count = {g:>3} (symmetric {s:>3})  "
              f"W-space dim {dim}")
