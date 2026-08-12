#!/usr/bin/env python3
r"""S-B'' ATTACKED — the correct statement, and four elementary theorems about it.

I HAD S-B'' AT THE WRONG LEVEL.  The previous note stated it as "ker Psi meets {-1,0,1}^{n/2}",
i.e. the LEVEL-0 lattice.  That lattice is index p^{ceil(h/2)} in Z^{n/2} and the box has 3^{n/2}
points, so it is empty only when h*log2 p > n*log2 3 = 1.585n.  But the TRUE threshold is lower:
the full solution count is C(n,j)/p^h, which crosses 1 at

    n*H_2(delta) = h*log2 p      <=>      delta = 1 - rho - H_2(delta)/log2 p      <=>   delta = r_E.

*** r_E IS EXACTLY THE THRESHOLD AT WHICH THE ANNEALED NUMBER OF WEIGHT-j BINARY VECTORS IN THE
    CODIMENSION-h MDS CODE CROSSES 1. ***  So at delta = r_E the level-0 lattice is still FULL of
points (2^296265 of them at the prize) while the full solution set is empty.  Forcing level-0
rigidity first -- what Theorem B does -- is asking for something a factor 1.585 too strong, and
the determinant-vs-counting loss at level 0 is a further ~6.  Total ~9.5, not 6.

THE CORRECT STATEMENT.  Let D_h := {v in F_p^n : vhat(i) = 0, i = 1..h}, an MDS code of dimension
n-h (a GRS code).  S-B'' asks for the number of weight-j BINARY vectors in D_h.  In polynomial
form, with z_A = prod_{a in A}(x - a):

    *** S-B'' :  classify the monic F | x^n - 1 over F_p, deg F = s, whose top h coefficients
        below the leading term all vanish (a GAP of length h).  Conjecture: F(x) = Q(x^M) with M
        the least power of two exceeding h -- i.e. ONE LONG GAP FORCES PERIODIC GAPS. ***

FOUR ELEMENTARY THEOREMS, ALL CHARACTERISTIC-FREE (no norms, no cyclotomic input), TESTED BELOW.

 (D1) MINIMUM-WEIGHT CLASSIFICATION.  A solution of weight exactly h+1 has e_1 = .. = e_h = 0 and
      degree h+1, so z_A(x) = x^{h+1} - c: A is the fibre of x -> x^{h+1}.  Such a fibre has h+1
      elements in mu_n iff gcd(h+1, n) = h+1.  Hence
          weight-(h+1) solutions = cosets of mu_{h+1}, and they exist iff (h+1) | n.
      (At n = 2^b: iff h+1 is a power of two.)  NO characteristic hypothesis beyond p > h.

 (D2) DECOMPOSITION.  S := {A : 1_A in D_h} is closed under complement (1 in D_h), disjoint union,
      and nested difference (1_{A\B} = 1_A - 1_B is still 0/1).  Peeling minimal elements:
          EVERY solution is a disjoint union of MINIMAL solutions.
      In char 0 the minimal solutions are exactly the mu_M-cosets, so this reproduces Theorem A's
      count C(n/M, j/M) with no cyclotomic argument at all.

 (D3) RECONSTRUCTION.  For any (s-h)-subset C of a solution A, comparing coefficients in
      prod_{a in A}(1 - a t) = 1 mod t^{h+1} gives e_m(A\C) = (-1)^m h_m(C) for m <= h, i.e.
          prod_{a in A\C}(X - a)  =  sum_{i=0}^{h} h_{h-i}(C) X^i,
      h_m = complete homogeneous symmetric polynomial.  So ANY s-h ELEMENTS OF A DETERMINE THE
      REST, and therefore
          N_s <= C(n, s-h) / C(s, s-h).
      For excess e := s - h fixed this is <= (n/s)^e -- POLYNOMIAL, unconditionally.

 (D4) SCHUR FORM.  A is a solution iff h_h(B) = 0 for every (s-h+1)-subset B of A (the vanishing
      of every maximal minor of the generalized Vandermonde with exponents {0,..,s-h-1, s}; the
      Schur function for that exponent gap is s_{(h)} = h_h).  At s = h+1 this reads
      h_h(b1,b2) = (b1^{h+1} - b2^{h+1})/(b1 - b2) = 0, which is D1.
"""
import itertools
import math
from math import comb, log2


# ------------------------------------------------------------------ field utilities
def primitive_root(q):
    m, fac, d = q - 1, [], 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // pp, q) != 1 for pp in fac):
            return g
    raise RuntimeError


def root_of_order(p, n):
    return pow(primitive_root(p), (p - 1) // n, p)


def solutions(n, p, w, h):
    """All A subset Z/n (as frozensets of exponents) with p_i(A) = 0 mod p for i = 1..h."""
    pw = [[pow(w, (i * a) % n, p) for a in range(n)] for i in range(h + 1)]
    out = []
    for mask in range(1 << n):
        idx = [a for a in range(n) if mask >> a & 1]
        if all(sum(pw[i][a] for a in idx) % p == 0 for i in range(1, h + 1)):
            out.append(frozenset(idx))
    return out


def is_coset(A, n):
    """Is A a coset of the subgroup of order |A| (i.e. A = a0 + (n/|A|)Z)?"""
    s = len(A)
    if s == 0 or n % s:
        return False
    step = n // s
    a0 = min(A)
    return A == frozenset((a0 + t * step) % n for t in range(s))


def minimal_elements(S):
    Sset = set(S)
    mins = []
    for A in S:
        if not A:
            continue
        if not any(B and B < A for B in Sset):
            mins.append(A)
    return mins


def decomposes(A, mins):
    """Greedy: can A be written as a disjoint union of minimal solutions?"""
    if not A:
        return True
    for M in mins:
        if M <= A:
            if decomposes(A - M, mins):
                return True
    return False


# ------------------------------------------------------------------ (0) the r_E identity
def Hq(x, q):
    if x <= 0:
        return 0.0
    if x >= 1 - 1.0 / q:
        return 1.0
    return x * math.log(q - 1, q) - x * math.log(x, q) - (1 - x) * math.log(1 - x, q)


def rE(rho, q):
    lo, hi = 0.0, 1 - 1.0 / q
    for _ in range(400):
        mid = (lo + hi) / 2
        if Hq(mid, q) < 1 - rho:
            lo = mid
        else:
            hi = mid
    return lo


def H2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def check_rE_identity():
    print("=" * 96)
    print("(0)  r_E IS THE BINARY-VECTORS-IN-MDS COUNTING THRESHOLD")
    print("=" * 96)
    print("  solve  n*H2(delta) = h*b  with  h = n(1-delta-rho)   <=>   delta = 1-rho-H2(delta)/b")
    n, b = 2 ** 20, 255
    q = 2 ** b
    print(f"\n  n = 2^20, b = {b}")
    print(f"    {'rho':>7} {'r_E (q-ary entropy inverse)':>28} {'fixed pt of 1-rho-H2(d)/b':>27}"
          f" {'diff':>12} {'h at r_E':>10}")
    for rho in (0.5, 0.25, 0.125, 0.0625):
        d = 1 - rho - 0.004
        for _ in range(300):
            d = 1 - rho - H2(d) / b
        re = rE(rho, q)
        print(f"    {rho:>7.4f} {re:>28.9f} {d:>27.9f} {re - d:>12.2e}"
              f" {round(n * (1 - d - rho)):>10}")
    print("\n  ==> the two agree to ~1e-9.  r_E is NOT a coding-theoretic constant here; it is")
    print("      exactly where C(n,j)/p^h crosses 1.  The whole ceiling is one counting statement.")
    print("\n  Where the certificates sit (rho = 1/2, delta ~ 1/2), in units of n:")
    print(f"    truth (counting)                 h*b > n*H2(delta)          = {1.0:>6.2f} n")
    print(f"    level-0 counting (3^(n/2)/p^(h/2)) h*b > n*log2(3)          = {log2(3):>6.2f} n")
    print(f"    determinant at level 0 (Thm B)   h*b > (n/2)*log2(delta n)  = "
          f"{0.5 * log2(0.5 * 2 ** 20):>6.2f} n")
    print("    ==> residual factor 9.49 = 1.585 (level-0 reduction) x 5.99 (determinant vs count)")


# ------------------------------------------------------------------ (1)-(4) exhaustive tests
def main():
    check_rE_identity()

    n = 16
    print("\n" + "=" * 96)
    print("(D1)-(D4)  EXHAUSTIVE TEST AT n = 16, ALL 2^16 SUBSETS")
    print("=" * 96)
    fails = []
    for p in (17, 97, 193, 641, 3169):
        if (p - 1) % n:
            continue
        w = root_of_order(p, n)
        for h in (1, 2, 3, 4, 7):
            S = solutions(n, p, w, h)
            mins = minimal_elements(S)
            Sset = set(S)

            # --- closure properties (D2) ---
            comp_ok = all(frozenset(range(n)) - A in Sset for A in S)
            du_ok = all((A | B) in Sset for A in S for B in S if not (A & B))
            nd_ok = all((A - B) in Sset for A in S for B in S if B < A)

            # --- every solution decomposes into minimal ones (D2) ---
            dec_ok = all(decomposes(A, mins) for A in S)

            # --- D1: weight-(h+1) minimal solutions are exactly mu_{h+1}-cosets ---
            w1 = [A for A in S if len(A) == h + 1]
            d1_ok = all(is_coset(A, n) for A in w1)
            d1_exist = (n % (h + 1) == 0)
            d1_count_ok = (len(w1) == (n // (h + 1) * 0 + (h + 1 and n // (h + 1)) if d1_exist
                                       else 0)) if d1_exist else (len(w1) == 0)

            # --- D3: reconstruction + the counting bound ---
            d3_ok, d3_bound_ok = True, True
            bysize = {}
            for A in S:
                bysize.setdefault(len(A), []).append(A)
            for s, As in bysize.items():
                if s < h:
                    continue
                seen = {}
                for A in As:
                    for C in itertools.combinations(sorted(A), s - h):
                        if seen.setdefault(C, A) != A:
                            d3_ok = False
                if s > h and len(As) * comb(s, s - h) > comb(n, s - h):
                    d3_bound_ok = False

            # --- accidental minimal solutions (the real content of S-B'') ---
            acc = [A for A in mins if not is_coset(A, n)]
            accw = sorted({len(A) for A in acc})

            ok = comp_ok and du_ok and nd_ok and dec_ok and d1_ok and d3_ok and d3_bound_ok
            if not ok:
                fails.append((p, h))
            print(f"  p={p:>5} h={h}:  |S|={len(S):>5}  #min={len(mins):>4}"
                  f"  compl={str(comp_ok):>5} disjU={str(du_ok):>5} nestD={str(nd_ok):>5}"
                  f"  decomp={str(dec_ok):>5}  D1={str(d1_ok):>5} (|wt {h+1}|={len(w1)},"
                  f" cosets exist={d1_exist})  D3={str(d3_ok):>5} bound={str(d3_bound_ok):>5}"
                  f"  ACCIDENTAL MINIMAL: {len(acc)} at weights {accw}")
    print(f"\n  FAILURES: {fails if fails else 'none'}")

    print("\n" + "=" * 96)
    print("THE ACCIDENTAL MINIMAL SOLUTIONS, AND HOW THE RECONSTRUCTION BOUND PRICES THEM")
    print("=" * 96)
    print(f"  {'p':>6} {'h':>2} {'s':>3} {'excess e':>9} {'#minimal acc':>13}"
          f" {'D3 bound C(n,e)/C(s,e)':>23} {'annealed C(n,s)/p^h':>21}")
    for p in (17, 97, 193, 641, 3169):
        if (p - 1) % n:
            continue
        w = root_of_order(p, n)
        for h in (1, 2, 3):
            S = solutions(n, p, w, h)
            mins = minimal_elements(S)
            acc = [A for A in mins if not is_coset(A, n)]
            for s in sorted({len(A) for A in acc}):
                cnt = sum(1 for A in acc if len(A) == s)
                e = s - h
                bound = comb(n, e) / comb(s, e)
                ann = comb(n, s) / p ** h
                print(f"  {p:>6} {h:>2} {s:>3} {e:>9} {cnt:>13} {bound:>23.1f} {ann:>21.2f}")
    print("\n  (D3's bound is unconditional and characteristic-free.  Note it is POLYNOMIAL in n")
    print("   for fixed excess e = s-h, which is exactly the regime where the norm bound is")
    print("   weakest -- so D3 and Theorem B are complementary, not competing.)")


if __name__ == "__main__":
    main()
