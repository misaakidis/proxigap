#!/usr/bin/env python3
"""
fold_bijection_audit.py -- adversarial numerical audit of the fold bijection
identity (fold_descent_contraction.md sec 1), checking for a HIDDEN NORMALISATION
/ arbitrary-base assumption of the kind that sank the rs-mca "all-bases rigidity"
theorem (there p_4(A)-p_4(B) = 4 e_1 Delta held a dyadic frequency fixed only when
e_1 = 0).

The claimed identity, for n = 2^v, mu_n = <g> <= F_p^x, fold a -> a^2, fibre {+-s}:
choose reps s_y = g^{i_y} with i_y in a HALF-WINDOW W of Z/n (one per antipodal
pair {i, i+n/2}); for a subset/multiset M put
    c_y = mult(s_y) + mult(-s_y),   d_y = mult(s_y) - mult(-s_y).
Then over F_p:
    EVEN:  p_{2j}(M)   = p_j(M^2)                 j = 1 .. floor(w/2)
    ODD:   p_{2j-1}(M) = sum_y d_y * g^{i_y(2j-1)} j = 1 .. ceil(w/2)

We check:
  (T1) the identity holds ON THE NOSE for random m-subsets, n = 8,16,32, several p,
       with NO normalisation (e_1 not set to 0, no root set to 1, no centring);
  (T2) it is INVARIANT under the choice of half-window rep (s_y <-> -s_y), i.e.
       base-free -- the acid test for a hidden base assumption;
  (T3) it is INVARIANT under dilation M -> lambda*M for lambda in mu_n (no
       dilation-normalisation is secretly required);
  (T4) the map M -> (M^2, d) is INJECTIVE (bijective onto its image) by direct
       enumeration at small n.
"""
import itertools, random
from sympy import isprime


def generator(p):
    m = p - 1
    fac, d, dd = set(), m, 2
    while dd * dd <= d:
        while d % dd == 0:
            fac.add(dd); d //= dd
        dd += 1
    if d > 1:
        fac.add(d)
    g = 2
    while any(pow(g, m // q, p) == 1 for q in fac):
        g += 1
    return g


def mu(n, p):
    """mu_n = <h>, returned as list [h^0, ..., h^{n-1}] (index = discrete log)."""
    assert (p - 1) % n == 0
    h = pow(generator(p), (p - 1) // n, p)
    return [pow(h, i, p) for i in range(n)]


def psum(elts, t, p):
    return sum(pow(x, t, p) for x in elts) % p


def half_window(n):
    # canonical half-window: exponents 0..n/2-1, one per antipodal pair {i,i+n/2}
    return list(range(n // 2))


def fold_rhs(M_idx, n, p, hpow, W, flip=None):
    """Compute (even preds, odd preds) from the fold data.
    M_idx: multiset of exponents (indices into mu_n).
    hpow[i] = h^i mod p.  W: chosen half-window exponents (one per pair).
    flip: optional set of window-positions y where we swap rep s_y <-> -s_y."""
    half = n // 2
    # multiplicity by exponent
    mult = {}
    for i in M_idx:
        mult[i % n] = mult.get(i % n, 0) + 1
    c = [0] * half
    d = [0] * half
    reps = list(W)  # exponent chosen as the + rep for pair y
    for y, iy in enumerate(reps):
        anti = (iy + half) % n
        mp = mult.get(iy, 0)   # mult of s_y
        mm = mult.get(anti, 0)  # mult of -s_y
        if flip and y in flip:
            iy_eff, mp, mm = anti, mm, mp
        else:
            iy_eff = iy
        reps[y] = iy_eff
        c[y] = mp + mm
        d[y] = mp - mm
    # even: p_{2j}(M) should equal sum_y c_y * (s_y^2)^j = sum_y c_y * h^{2 iy j}
    # odd:  p_{2j-1}(M) = sum_y d_y * h^{iy(2j-1)}
    return c, d, reps


def check_identity(n, p, m, w, trials, rng, W=None, flip=None, dilate=None):
    S = mu(n, p)
    hpow = S  # S[i] = h^i
    if W is None:
        W = half_window(n)
    half = n // 2
    for _ in range(trials):
        M_idx = rng.sample(range(n), m)  # a genuine m-SUBSET (distinct elements)
        if dilate is not None:
            M_idx = [(i + dilate) % n for i in M_idx]
        M = [S[i % n] for i in M_idx]
        c, d, reps = fold_rhs(M_idx, n, p, hpow, W, flip=flip)
        # EVEN check
        for j in range(1, w // 2 + 1):
            lhs = psum(M, 2 * j, p)
            rhs = sum(c[y] * hpow[(2 * reps[y] * j) % n] for y in range(half)) % p
            if lhs != rhs:
                return ("EVEN", j, M_idx, lhs, rhs)
        # ODD check
        for j in range(1, (w + 1) // 2 + 1):
            t = 2 * j - 1
            lhs = psum(M, t, p)
            rhs = sum(d[y] * hpow[(reps[y] * t) % n] for y in range(half)) % p
            if lhs != rhs:
                return ("ODD", t, M_idx, lhs, rhs)
    return None


def check_injectivity(n, p, m, w):
    """Enumerate all m-subsets; map each to (M^2 as multiset, d on half-window);
    verify the map is injective (no two subsets share the image)."""
    S = mu(n, p)
    half = n // 2
    seen = {}
    for comb in itertools.combinations(range(n), m):
        mult = {}
        for i in comb:
            mult[i] = 1
        # M^2 multiset = multiset of (2i mod n)
        m2 = tuple(sorted((2 * i) % n for i in comb))
        d = tuple((mult.get(y, 0) - mult.get((y + half) % n, 0)) for y in range(half))
        key = (m2, d)
        if key in seen:
            return ("COLLISION", seen[key], comb)
        seen[key] = comb
    return None


def main():
    rng = random.Random(20260721)
    print("=" * 90)
    print("FOLD BIJECTION AUDIT  (fold_descent_contraction.md sec 1)")
    print("=" * 90)

    cases = []
    for n in (8, 16, 32):
        k = 1
        ps = []
        while len(ps) < 2:
            cand = k * n + 1
            if isprime(cand) and cand > 3:
                ps.append(cand)
            k += 1
        for p in ps:
            cases.append((n, p))

    print("\n(T1) identity on the nose, random m-subsets, NO normalisation")
    print(f"  {'n':>4}{'p':>7}{'m':>4}{'w':>4}{'trials':>8}   result")
    for (n, p) in cases:
        for m in (max(2, n // 4), n // 2):
            if m > n:
                continue
            w = min(n - 1, m)  # test the full available power-sum range
            r = check_identity(n, p, m, w, 200, rng)
            print(f"  {n:>4}{p:>7}{m:>4}{w:>4}{200:>8}   "
                  f"{'OK' if r is None else 'FAIL '+str(r)}")

    print("\n(T2) base-freedom: identity invariant under rep swap s_y<->-s_y on a")
    print("     random subset of window positions (the acid test)")
    for (n, p) in cases:
        m = n // 2
        w = min(n - 1, m)
        half = n // 2
        flip = set(rng.sample(range(half), half // 2)) if half > 1 else set()
        r = check_identity(n, p, m, w, 200, rng, flip=flip)
        print(f"  n={n:>3} p={p:>6} m={m:>3} w={w:>3}  flipped {len(flip)} reps -> "
              f"{'OK (base-free)' if r is None else 'FAIL '+str(r)}")

    print("\n(T3) dilation-freedom: identity holds for M -> g^t * M (t random)")
    for (n, p) in cases:
        m = n // 2
        w = min(n - 1, m)
        t = rng.randrange(n)
        r = check_identity(n, p, m, w, 200, rng, dilate=t)
        print(f"  n={n:>3} p={p:>6} m={m:>3} w={w:>3}  dilate g^{t:<3} -> "
              f"{'OK' if r is None else 'FAIL '+str(r)}")

    print("\n(T4) injectivity of M -> (M^2, d), exhaustive at small n")
    for (n, p) in [(8, 17), (16, 17), (16, 97)]:
        for m in (2, 3, 4, n // 2):
            if m > n:
                continue
            r = check_injectivity(n, p, m, min(n - 1, m))
            print(f"  n={n:>3} p={p:>5} m={m:>3}  "
                  f"{'INJECTIVE' if r is None else 'FAIL '+str(r)}")


if __name__ == "__main__":
    main()
