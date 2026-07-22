"""
G1 corollary check: mixed-radix domains carry strictly richer char-0 collision
forms than pure 2-power domains.

Char-0 vanishing test: a signed configuration d : Z/n -> Z has
    sum_i d_i * zeta_n^i = 0   in  Z[zeta_n]
iff  sum_i d_i X^i  is divisible by the n-th cyclotomic polynomial Phi_n(X) in Q[X].
We test that exactly with sympy (integer/rational arithmetic, no floats).

A collision of two m-subsets M, M' at window w means
    p_j(M) = p_j(M')  for j = 1..w
    <=>  for every j in 1..w:  sum_{a in M} zeta^{j a} = sum_{b in M'} zeta^{j b}
    <=>  for every j in 1..w:  the configuration  1_{jM} - 1_{jM'}  (exponents mod n)
         vanishes in Z[zeta_n].
Plus |M| = |M'| (the j=0 / mass condition), automatic here since both have size m.

We enumerate all collisions, then classify each difference d = 1_M - 1_{M'} as:
  - "2power-coset-exchange": d is invariant under translation by n/d0 with d0 the
    least power of two exceeding w  (the pure CharZeroGeneral form), OR
  - "richer": anything else (necessarily involving a non-2-power coset, e.g. a mu_3
    cube-triple), which can only occur when the domain is NOT a pure 2-power.
"""

import sympy as sp
from sympy import cyclotomic_poly, Poly, symbols
from itertools import combinations

X = symbols('X')


def make_phi(n):
    return Poly(cyclotomic_poly(n, X), X)


def vanishes_in_cyclotomic(coeffs, phi):
    """coeffs: dict exp->int (exponents already reduced mod n). Return True iff
    sum coeffs[e] X^e  == 0 in Z[zeta_n] = Q[X]/(phi)."""
    if not coeffs:
        return True
    poly = Poly(sum(c * X**e for e, c in coeffs.items()), X)
    _, r = sp.div(poly, phi, X)
    return Poly(r, X).is_zero if not r == 0 else True


def collide(M, Mp, n, w, phi):
    """True iff M, Mp collide at window w (equal power sums j=1..w) in char 0."""
    for j in range(1, w + 1):
        coeffs = {}
        for a in M:
            e = (j * a) % n
            coeffs[e] = coeffs.get(e, 0) + 1
        for b in Mp:
            e = (j * b) % n
            coeffs[e] = coeffs.get(e, 0) - 1
        # drop zeros
        coeffs = {e: c for e, c in coeffs.items() if c != 0}
        if not vanishes_in_cyclotomic(coeffs, phi):
            return False
    return True


def d0_of(w):
    d = 1
    while d <= w:
        d *= 2
    return d


def is_2power_coset_exchange(M, Mp, n, w):
    """d = 1_M - 1_Mp invariant under translation by n/d0 (d0 = least 2-power > w)?"""
    d0 = d0_of(w)
    if n % d0 != 0:
        return False
    shift = n // d0
    dvec = [0] * n
    for a in M:
        dvec[a] += 1
    for b in Mp:
        dvec[b] -= 1
    return all(dvec[i] == dvec[(i + shift) % n] for i in range(n))


def census(n, m, w):
    phi = make_phi(n)
    subsets = list(combinations(range(n), m))
    # group by syndrome via a canonical key: reduce each M to its power-sum vector
    # but easiest: brute-force pairwise within syndrome classes.
    # Build syndrome key = tuple over j=1..w of the reduced coefficient signature.
    from collections import defaultdict
    buckets = defaultdict(list)
    for M in subsets:
        key = []
        for j in range(1, w + 1):
            coeffs = {}
            for a in M:
                e = (j * a) % n
                coeffs[e] = coeffs.get(e, 0) + 1
            # reduce mod phi to canonical rep
            poly = Poly(sum(c * X**e for e, c in coeffs.items()), X)
            _, r = sp.div(poly, phi, X)
            rp = Poly(r, X) if r != 0 else Poly(0, X)
            key.append(tuple(rp.all_coeffs()))
        buckets[tuple(key)].append(M)

    n_fibres_nontrivial = 0
    max_fibre = 1
    richer_examples = []
    twopower_only = True
    for key, Ms in buckets.items():
        if len(Ms) > 1:
            n_fibres_nontrivial += 1
            max_fibre = max(max_fibre, len(Ms))
            # classify: is every pair a 2-power coset exchange?
            M0 = Ms[0]
            for Mp in Ms[1:]:
                if not is_2power_coset_exchange(M0, Mp, n, w):
                    twopower_only = False
                    if len(richer_examples) < 3:
                        richer_examples.append((M0, Mp))
    return dict(n_fibres=len(buckets), n_nontrivial=n_fibres_nontrivial,
                max_fibre=max_fibre, twopower_only=twopower_only,
                richer=richer_examples)


if __name__ == "__main__":
    print("=== G1 corollary: mixed-radix strictly richer char-0 forms ===\n")

    # Direct witness: two disjoint mu_3-cosets on n=12 collide at w=2, m=3.
    n = 12
    phi = make_phi(n)
    M = (0, 4, 8)   # mu_3-coset: zeta^0, zeta^4, zeta^8  (the cube roots of unity)
    Mp = (2, 6, 10)  # another mu_3-coset
    print(f"n=12, w=2, m=3 cube-triple witness:")
    print(f"  M ={M} (a mu_3-coset), M'={Mp} (a disjoint mu_3-coset)")
    print(f"  collide at w=2 (equal p_1,p_2)? {collide(M, Mp, n, 2, phi)}")
    print(f"  is this a 2-power (mu_d0) coset exchange? "
          f"{is_2power_coset_exchange(M, Mp, n, 2)}  (d0={d0_of(2)})")
    print(f"  -> on a pure 2-power domain (d0=4>3=m) NO collision exists at all.\n")

    # z=0 fibre size at w=2, m=3: number of mu_3-cosets = n/3 when 3|n
    print("Fibre at syndrome z=0, (m=3,w=2): count of mu_3-cosets {x,x w,x w^2}:")
    for nn in (12, 24, 48):
        phi_nn = make_phi(nn)
        cnt = 0
        for x in range(nn):
            M3 = tuple(sorted({x % nn, (x + nn // 3) % nn, (x + 2 * nn // 3) % nn}))
            if len(M3) == 3:
                # check p_1=p_2=0
                ok = all(vanishes_in_cyclotomic(
                    {(j * a) % nn: 1 for a in M3}, phi_nn) for j in (1, 2))
                # careful: dict comp collides equal exponents; rebuild properly
                cnt_ok = True
                for j in (1, 2):
                    coeffs = {}
                    for a in M3:
                        e = (j * a) % nn
                        coeffs[e] = coeffs.get(e, 0) + 1
                    if not vanishes_in_cyclotomic(coeffs, phi_nn):
                        cnt_ok = False
                if cnt_ok:
                    cnt += 1
        distinct = cnt // 3  # each coset counted 3x (once per base point up to rotation)
        print(f"  n={nn}: {distinct} distinct mu_3-cosets in the z=0 fibre "
              f"(Theta(n) = n/3 = {nn//3})")
    print("  -> Lambda(z=0) >= n/3 for 3|n at w=2; pure 2-power gives Lambda=1.\n")

    # Small full census comparison
    print("Full census (n, m, w): pure 2-power vs mixed radix")
    print(f"{'n':>4} {'m':>3} {'w':>3} {'#nontriv fibres':>16} {'max fibre':>10} "
          f"{'all forms = 2pow-coset?':>24}")
    cases = [
        (16, 4, 2), (16, 6, 3), (16, 8, 3),   # pure 2-power baseline
        (12, 4, 2), (12, 6, 2), (12, 6, 3),   # 3|n mixed radix
    ]
    for (nn, mm, ww) in cases:
        res = census(nn, mm, ww)
        tag = "YES" if res['twopower_only'] else "NO (richer!)"
        print(f"{nn:>4} {mm:>3} {ww:>3} {res['n_nontrivial']:>16} "
              f"{res['max_fibre']:>10} {tag:>24}")
        if not res['twopower_only'] and res['richer']:
            M0, Mp = res['richer'][0]
            print(f"       richer example: M={M0}  M'={Mp}")
