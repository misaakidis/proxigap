#!/usr/bin/env python3
"""THE COMPLETE n'=16 RUNG-2 DECISION (Proxigap/Domain/ROUTES.md sec R2.10,
committed 51305b8). Supersedes the n'=16 portion of the R2.9 engine
(experiments/rung2_engine.py): R2.9's disjoint-D_i space was INCOMPLETE
(disjointification loses cardinality information when D_i genuinely
overlap); R2.10's generalized witness space is complete.

THE 5 TYPES (n'=16, k=8, j=5, d0=2j-(n'-k)=2). A pattern is given by PRIVATE
parts A1,A2,A3 (pairwise disjoint, sizes a1,a2,a3) ONLY -- the "shared"
positions and the leftover W do NOT need to be separately chosen: they only
determine the per-index DEGREE BUDGETS d_i via the share-vector formula, and
never appear in the matrix. This is confirmed by exact combinatorial count
against Proxigap/Domain/ROUTES.md's table (all 5 match on the nose):

  type  (a1,a2,a3)   (d1,d2,d3)   s        rows x cols   ordered patterns
  1     (5,5,5)      (2,2,2)      0        7 x 6         12,108,096
  2     (5,4,4)      (1,2,2)      1        6 x 5         50,450,400
  3     (4,4,4)      (1,1,1)      1(triple) 5 x 3         63,063,000
  4     (4,4,3)      (1,1,2)      2        5 x 4         50,450,400
  5     (3,3,3)      (1,1,1)      3        4 x 3         19,219,200
  TOTAL 195,291,096 ordered = 2^27.5, ~2^20.5 after symmetry.

RUNG 2 FAILS at (A1,A2,A3) of this type iff the (rows x cols) matrix M
(columns X^e*sigma_{A_i}, e < d_i) is rank-deficient (rank < cols). Every
kernel element has all P_i != 0 automatically (R2.9 sec 4's argument,
verbatim: if P_1=0 then sigma_{A2}P_2=-sigma_{A3}P_3 with A2,A3 disjoint
forces sigma_{A2} | P_3, impossible since deg sigma_{A2}=a2 > deg P_3 < d_3
<= a2 for every type here, max_i d_i < min_i a_i holding at n'=16).

SYMMETRY REDUCTION (translation + the restricted S3 that fixes UNEQUAL
sizes): each type has an "anchor" index (the one with a unique size, or
index 0 if all equal) fixed to contain domain-point 0 (translation-complete:
every orbit has a translate with 0 in the anchor); the remaining two
(equal-size, equal-budget) indices are further reduced by a canonical
ordering (their patterns are interchangeable, so WLOG A_i < A_j).

TWO-PRIME SCREEN at p=97, p=113 (NOT p=17 -- the q-sweep already
characterised p=17/mu_16=F_17* as the full-group artifact prime; using it
here would just re-find the known, already-refuted artifact). Any pattern
surviving BOTH gets EXACT Z[zeta_16] verification: Phi_16(X)=X^8+1 (a "nice"
modulus, as at n'=128's Phi_128), cyclotomic integers as 8 rational
coordinates, exact rank via a norm-based field inverse in Q(zeta_16).

EXPECTED: zero hits. A clean run proves 'RS[F,mu_16,8] is (5/16,2)-list-
decodable for every field of characteristic > 2^236, with an explicit
exceptional set of <= 2^27.5 primes below that' (R2.10 sec 3) -- conditional
ONLY on this run coming back clean, which this script determines exactly.

Exact modular arithmetic throughout; house conventions.
Run: python3 experiments/rung2_complete_n16.py
"""

import itertools
import time
from fractions import Fraction
from math import comb

N_NP, K = 16, 8

# (a1,a2,a3), (d1,d2,d3), s, anchor_idx (unique-size index, translation-fixed
# to contain point 0), swap_pair (the two equal-(a,d) indices, canonically ordered)
TYPES = [
    ("(5,5,5)/(2,2,2)",  (5, 5, 5), (2, 2, 2), 0, 0, (1, 2)),
    ("(5,4,4)/(1,2,2)",  (5, 4, 4), (1, 2, 2), 1, 0, (1, 2)),
    ("(4,4,4)/(1,1,1)T", (4, 4, 4), (1, 1, 1), 1, 0, (1, 2)),
    ("(4,4,3)/(1,1,2)",  (4, 4, 3), (1, 1, 2), 2, 2, (0, 1)),
    ("(3,3,3)/(1,1,1)",  (3, 3, 3), (1, 1, 1), 3, 0, (1, 2)),
]


# ============================================================
# exact GF(p) primitives
# ============================================================

_WITNESSES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for w in _WITNESSES:
        if n % w == 0:
            return n == w
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in _WITNESSES:
        if a >= n:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factor(n: int):
    fs, m, d = set(), n, 2
    while d * d <= m:
        if m % d == 0:
            fs.add(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.add(m)
    return fs


def find_primitive_root(p: int) -> int:
    fs = factor(p - 1)
    for h in range(2, p):
        if all(pow(h, (p - 1) // f, p) != 1 for f in fs):
            return h


def order_n_generator(p: int, n: int) -> int:
    G = find_primitive_root(p)
    gen = pow(G, (p - 1) // n, p)
    assert pow(gen, n, p) == 1
    for pf in factor(n):
        assert pow(gen, n // pf, p) != 1
    return gen


def domain(gen: int, m: int, p: int):
    return [pow(gen, i, p) for i in range(m)]


def sigma_coeffs(idx_set, pts, p):
    poly = [1]
    for i in idx_set:
        x = pts[i]
        newp = [0] * (len(poly) + 1)
        for e, c in enumerate(poly):
            newp[e] = (newp[e] - x * c) % p
            newp[e + 1] = (newp[e + 1] + c) % p
        poly = newp
    return poly


def rank_modp(M, p, ncols):
    A = [row[:] for row in M]
    nrows = len(A)
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if A[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        invp = pow(A[r][c], p - 2, p)
        A[r] = [(v * invp) % p for v in A[r]]
        for i in range(nrows):
            if i != r and A[i][c] % p != 0:
                f = A[i][c]
                A[i] = [(A[i][t] - f * A[r][t]) % p for t in range(ncols)]
        r += 1
        if r == nrows:
            break
    return r


def rank_test_typed(A1, A2, A3, pts, p, a_list, d_list, rows):
    cols = sum(d_list)
    sigmas = [sigma_coeffs(A, pts, p) for A in (A1, A2, A3)]
    M = [[0] * cols for _ in range(rows)]
    col0 = 0
    for bi, (sig, d) in enumerate(zip(sigmas, d_list)):
        for e in range(d):
            col = col0 + e
            for t, c in enumerate(sig):
                row = e + t
                if row < rows:
                    M[row][col] = c
        col0 += d
    rk = rank_modp(M, p, cols)
    return rk < cols, rk, cols


# ============================================================
# pattern generation: anchor (translation) + swap (S3-restricted) reduction
# ============================================================

def disjoint_triples_typed(n_atoms, sizes, anchor_idx, swap_pair):
    a = list(sizes)
    order = [anchor_idx] + [i for i in range(3) if i != anchor_idx]
    # order[0] is the anchor slot; build parts in this order, anchor contains 0
    others = list(range(1, n_atoms))
    for rest_anchor in itertools.combinations(others, a[order[0]] - 1):
        part0 = (0,) + rest_anchor
        remaining0 = [x for x in range(n_atoms) if x not in part0]
        for part1 in itertools.combinations(remaining0, a[order[1]]):
            remaining1 = [x for x in remaining0 if x not in part1]
            for part2 in itertools.combinations(remaining1, a[order[2]]):
                parts = [None, None, None]
                parts[order[0]], parts[order[1]], parts[order[2]] = part0, part1, part2
                i, j = swap_pair
                if parts[i] > parts[j]:
                    continue
                yield tuple(parts)


# ============================================================
# exact Z[zeta_16] verification (Phi_16 = X^8+1)
# ============================================================

DEG_16 = 8


def cyc_reduce_term(coeff, exp):
    """zeta^exp as a length-8 coordinate vector times coeff, reducing via
    zeta^16=1, zeta^8=-1."""
    e = exp % 16
    v = [0] * DEG_16
    if e < 8:
        v[e] = coeff
    else:
        v[e - 8] = -coeff
    return v


def cyc_from_zeta_power(e):
    return cyc_reduce_term(1, e)


def cyc_add(a, b):
    return [x + y for x, y in zip(a, b)]


def cyc_sub(a, b):
    return [x - y for x, y in zip(a, b)]


def cyc_scale(a, s):
    return [x * s for x in a]


def cyc_mul(a, b):
    res = [Fraction(0)] * DEG_16 if any(isinstance(x, Fraction) for x in a + b) else [0] * DEG_16
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j, bj in enumerate(b):
            if bj == 0:
                continue
            e = i + j
            c = ai * bj
            if e >= 8:
                res[e - 8] -= c
            else:
                res[e] += c
    return res


def cyc_galois_conj(a, t):
    """apply zeta -> zeta^t (t odd, 1<=t<=15) to a cyclotomic integer given
    in the power basis."""
    out = [Fraction(0)] * DEG_16 if any(isinstance(x, Fraction) for x in a) else [0] * DEG_16
    for i, ci in enumerate(a):
        if ci == 0:
            continue
        term = cyc_reduce_term(ci, i * t)
        out = cyc_add(out, term)
    return out


GALOIS_GROUP_16 = (1, 3, 5, 7, 9, 11, 13, 15)


def cyc_inverse(a):
    """exact inverse in Q(zeta_16) via the norm: a^{-1} = (prod_{t!=1}
    conj_t(a)) / N(a), N(a) = prod_t conj_t(a) in Q."""
    prod = [1] + [0] * (DEG_16 - 1)
    for t in GALOIS_GROUP_16:
        if t == 1:
            continue
        prod = cyc_mul(prod, cyc_galois_conj(a, t))
    norm_vec = cyc_mul(prod, a)
    assert all(c == 0 for c in norm_vec[1:]), "norm computation is not rational -- bug"
    norm = norm_vec[0]
    if norm == 0:
        return None
    return [Fraction(c, 1) / norm if not isinstance(c, Fraction) else c / norm for c in prod]


def cyc_is_zero(a):
    return all(c == 0 for c in a)


def exact_rank_zeta16(M_zeta, rows, cols):
    """Gaussian elimination over Q(zeta_16); M_zeta[r][c] are length-8
    coordinate lists (ints or Fractions)."""
    A = [[list(map(lambda x: Fraction(x), row[c])) for c in range(cols)] for row in [M_zeta[r] for r in range(rows)]]
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if not cyc_is_zero(A[i][c]):
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = cyc_inverse(A[r][c])
        A[r] = [cyc_mul(inv, A[r][t]) for t in range(cols)]
        for i in range(rows):
            if i != r and not cyc_is_zero(A[i][c]):
                fac = A[i][c]
                A[i] = [cyc_sub(A[i][t], cyc_mul(fac, A[r][t])) for t in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def exact_verify(A1, A2, A3, exps16, a_list, d_list, rows):
    """Build the syzygy matrix with EXACT cyclotomic-integer entries (16th
    roots of unity, no field reduction), return its exact rank over
    Q(zeta_16)."""
    cols = sum(d_list)

    def sigma_zeta(idx_set):
        poly = [[1] + [0] * (DEG_16 - 1)]
        for i in idx_set:
            zx = cyc_from_zeta_power(exps16[i])
            newp = [[0] * DEG_16 for _ in range(len(poly) + 1)]
            for e, c in enumerate(poly):
                newp[e] = cyc_sub(newp[e], cyc_mul(zx, c))
                newp[e + 1] = cyc_add(newp[e + 1], c)
            poly = newp
        return poly

    sigmas = [sigma_zeta(A) for A in (A1, A2, A3)]
    M = [[[0] * DEG_16 for _ in range(cols)] for _ in range(rows)]
    col0 = 0
    for bi, (sig, d) in enumerate(zip(sigmas, d_list)):
        for e in range(d):
            col = col0 + e
            for t, c in enumerate(sig):
                row = e + t
                if row < rows:
                    M[row][col] = c
        col0 += d
    rk = exact_rank_zeta16(M, rows, cols)
    return rk < cols, rk, cols


# ============================================================
# driver
# ============================================================

def run_type(label, a_list, d_list, s, anchor_idx, swap_pair, primes, pts_by_p,
            escalate_primes=()):
    rows = K - N_NP + sum(a_list) + s
    cols = sum(d_list)
    p0, p1 = primes
    t0 = time.time()
    n_tested = 0
    hits_p0 = 0
    survivors = []
    for A1, A2, A3 in disjoint_triples_typed(N_NP, a_list, anchor_idx, swap_pair):
        n_tested += 1
        hit0, rk0, C = rank_test_typed(A1, A2, A3, pts_by_p[p0], p0, a_list, d_list, rows)
        if not hit0:
            continue
        hits_p0 += 1
        hit1, rk1, _ = rank_test_typed(A1, A2, A3, pts_by_p[p1], p1, a_list, d_list, rows)
        if hit1:
            survivors.append((A1, A2, A3, rk0, rk1))
    dt = time.time() - t0
    print(f"  type {label}: a={a_list} d={d_list} s={s} matrix={rows}x{cols}")
    print(f"    patterns tested: {n_tested:,}   time={dt:.1f}s   "
          f"rate={n_tested / dt:.0f}/sec")
    print(f"    hits at p0={p0}: {hits_p0}  (mod-p-only artifacts filtered: "
          f"{hits_p0 - len(survivors)})   survive BOTH p0,p1: {len(survivors)}")
    for A1, A2, A3, rk0, rk1 in survivors:
        print(f"      *** SURVIVOR: A1={A1} A2={A2} A3={A3} rk_p0={rk0} rk_p1={rk1} ***")
    return {"rows": rows, "cols": cols, "n_tested": n_tested, "hits_p0": hits_p0,
           "survivors": survivors, "time": dt}


def main():
    print(__doc__.split("Run:")[0].rstrip())
    print()
    primes = [97, 113]
    for p in primes:
        assert is_prime(p) and (p - 1) % N_NP == 0, p
    print(f"screening primes: {primes} (p=17 deliberately excluded -- known "
          f"full-group artifact prime)")
    pts_by_p = {p: domain(order_n_generator(p, N_NP), N_NP, p) for p in primes}

    print(f"\ncombinatorial count check (vs ROUTES.md sec R2.10 table):")
    expect = [12108096, 50450400, 63063000, 50450400, 19219200]
    total_expected = 0
    for (label, a, d, s, anchor, swap), exp in zip(TYPES, expect):
        cnt = comb(N_NP, a[0]) * comb(N_NP - a[0], a[1]) * comb(N_NP - a[0] - a[1], a[2])
        total_expected += cnt
        print(f"  {label}: raw ordered count={cnt:,}  table says {exp:,}  "
              f"{'OK' if cnt == exp else '*** MISMATCH -- enumeration bug ***'}")
    print(f"  TOTAL raw ordered: {total_expected:,} (table: 195,291,096, "
          f"{'OK' if total_expected == 195291096 else 'MISMATCH'})")

    print("\n" + "=" * 92)
    print("COMPLETE ENUMERATION, ALL 5 TYPES (symmetry-reduced)")
    print("=" * 92)
    t_all0 = time.time()
    results = []
    all_survivors = []
    for label, a_list, d_list, s, anchor, swap in TYPES:
        res = run_type(label, a_list, d_list, s, anchor, swap, primes, pts_by_p)
        results.append((label, res))
        all_survivors += [(label,) + s_ for s_ in res["survivors"]]
    dt_all = time.time() - t_all0
    print(f"\ntotal time all 5 types: {dt_all:.1f}s ({dt_all / 60:.2f} min)")

    total_tested = sum(r["n_tested"] for _, r in results)
    total_hits_p0 = sum(r["hits_p0"] for _, r in results)
    total_survivors = sum(len(r["survivors"]) for _, r in results)
    print(f"\nTOTALS: {total_tested:,} patterns tested (symmetry-reduced), "
          f"{total_hits_p0:,} hits at p0, {total_survivors} survive both primes.")

    exact_hits = []
    if total_survivors > 0:
        print("\n" + "=" * 92)
        print("EXACT Z[zeta_16] VERIFICATION of two-prime survivors")
        print("=" * 92)
        exps16 = list(range(16))  # exponents of the canonical generator zeta_16
        for label, A1, A2, A3, rk0, rk1 in all_survivors:
            a_list, d_list, s = next((t[1], t[2], t[3]) for t in TYPES if t[0] == label)
            rows = K - N_NP + sum(a_list) + s
            hit_exact, rk_e, cols = exact_verify(A1, A2, A3, exps16, a_list, d_list, rows)
            print(f"  {label} A1={A1} A2={A2} A3={A3}: exact rank over "
                  f"Q(zeta_16) = {rk_e}/{cols}  "
                  f"{'*** GENUINE RUNG-2 VIOLATION, EXACT ***' if hit_exact else 'false positive (dies exactly)'}")
            if hit_exact:
                exact_hits.append((label, A1, A2, A3))

    print("\n" + "=" * 92)
    print("VERDICT")
    print("=" * 92)
    if not exact_hits:
        print("NO hit survives both mod-p primes AND exact Z[zeta_16] "
              "verification (or none reached exact verification because "
              "none survived two primes). Consistent with the DEFAULT "
              "(rung 2 holds).")
        print("\nTHE POSITIVE THEOREM (per R2.10 sec 3, conditional only on "
              "this clean run): RS[F, mu_16, 8] is (5/16, 2)-list-decodable "
              "for EVERY field F containing mu_16 of characteristic > 2^236, "
              "with NO exceptions, and for every prize-legal field outside "
              "an explicit set of <= 2^27.5 primes.")
    else:
        print(f"*** {len(exact_hits)} EXACT, DOUBLE-CONFIRMED RUNG-2 "
              f"VIOLATION(S) FOUND -- MAJOR RESULT, feeds RungTwo.lean's "
              f"certificate ***")
        for label, A1, A2, A3 in exact_hits:
            print(f"  {label}: A1={A1} A2={A2} A3={A3}")


if __name__ == "__main__":
    main()
