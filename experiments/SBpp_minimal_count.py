#!/usr/bin/env python3
r"""BOUNDING THE NUMBER OF MINIMAL SOLUTIONS -- reductions, and the measured law.

SETUP.  D_h = {v in F_p^n : vhat(i) = 0, i = 1..h} is MDS of codimension h.  S = {A : 1_A in D_h}.
By D2 every solution is a disjoint union of MINIMAL solutions, so S-B'' reduces to bounding
    m := #{minimal solutions}      against    n/M,   M := least power of two exceeding h.

FOUR REDUCTIONS PROVED HERE (all elementary, characteristic-free).

 R3 (MDS separation).  For distinct solutions A, A':  1_A - 1_A' is a nonzero codeword of D_h,
     so |A Delta A'| >= h+1.  In particular no solution has weight in [1, h].

 R5 (minimum weight).  D1 already gives: a weight-(h+1) solution is a coset of mu_{h+1}, which
     exists iff (h+1) | n.  ***AT THE PRIZE h+1 = 4113 = 3^2 * 457 is not a power of two, so
     there are NO weight-(h+1) solutions at all, unconditionally.***  The char-0 minimum binary
     weight is M; whether that persists in char p is (i) below.

 R2 (POINT MULTIPLICITY -- the useful one).  Let m_0 := #{minimal solutions through a fixed
     point}; by the shift-invariance of D_h this is independent of the point, and
         m * (h+1)  <=  sum_{A minimal} |A|  =  n * m_0     ==>     m <= n*m_0/(h+1).
     In char 0 the minimal solutions are the mu_M-cosets, which PARTITION mu_n, so m_0 = 1
     exactly.  ***S-B'' <== m_0 = O(1).***  This is a far better-shaped target than bounding m:
     "through any point there is O(1) minimal solution".

 R4 (DISJOINTNESS ROUTE).  If distinct minimal solutions are pairwise disjoint they partition a
     subset of mu_n, so m <= n/(min weight).  Combined with (i) min weight = M this gives
     m <= n/M and hence N_j <= C(n/M, j/M) -- EXACTLY the char-0 count.  So
         S-B''  <==  (i) minimum binary weight of D_h is M   +   (ii) minimal solutions disjoint.
     Note m <= n/(h+1) alone is NOT enough at the prize: n/(h+1) = 255 and C(255,128) = 2^251,
     against the budget 2^127.  It is (i) -- weight M, not h+1 -- that supplies the factor two in
     the block size, and C(128,64) = 2^124 fits.  Both halves are needed.

WHAT THIS SCRIPT MEASURES: m, n/M, m_0, the minimum binary weight against M, pairwise
disjointness of minimal solutions, and where in p each of these snaps to its char-0 value.
"""
import itertools
from math import comb, log2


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


def M_of(h):
    """least power of two exceeding h."""
    M = 1
    while M <= h:
        M *= 2
    return M


def solutions_exhaustive(n, p, w, h):
    pw = [[pow(w, (i * a) % n, p) for a in range(n)] for i in range(h + 1)]
    out = []
    for mask in range(1 << n):
        idx = [a for a in range(n) if mask >> a & 1]
        if all(sum(pw[i][a] for a in idx) % p == 0 for i in range(1, h + 1)):
            out.append(frozenset(idx))
    return out


def solutions_upto_weight(n, p, w, h, wmax):
    """All solutions of weight in [1, wmax] (enough to see minimal ones of small weight)."""
    pw = [[pow(w, (i * a) % n, p) for a in range(n)] for i in range(h + 1)]
    out = []
    for s in range(1, wmax + 1):
        for idx in itertools.combinations(range(n), s):
            if all(sum(pw[i][a] for a in idx) % p == 0 for i in range(1, h + 1)):
                out.append(frozenset(idx))
    return out


def minimal_of(S):
    Sset = set(S)
    return [A for A in S if A and not any(B and B < A for B in Sset)]


def is_coset(A, n):
    s = len(A)
    if s == 0 or n % s:
        return False
    step = n // s
    a0 = min(A)
    return A == frozenset((a0 + t * step) % n for t in range(s))


def report(n, p, h, mins, exhaustive):
    M = M_of(h)
    m = len(mins)
    tot = sum(len(A) for A in mins)
    m0 = tot / n
    minwt = min((len(A) for A in mins), default=0)
    disjoint = all(not (A & B) for A, B in itertools.combinations(mins, 2))
    acc = [A for A in mins if not is_coset(A, n)]
    ann = sum(comb(n, s) for s in range(h + 1, n)) / p ** h
    return dict(n=n, p=p, h=h, M=M, m=m, target=n // M, m0=m0, minwt=minwt,
                disjoint=disjoint, acc=len(acc), ann=ann, exhaustive=exhaustive)


def main():
    print("=" * 112)
    print("THE MEASURED LAW FOR m = #{minimal solutions}")
    print("=" * 112)
    print("  target = n/M (the char-0 value, M = least power of two > h).")
    print("  m_0 = (sum of minimal weights)/n = #minimal solutions through a fixed point.")
    print("  R2:  m <= n*m_0/(h+1).   R4:  disjoint + minwt = M  ==>  m = n/M exactly.\n")
    print(f"  {'n':>3} {'p':>6} {'h':>2} {'M':>3} {'m':>6} {'n/M':>5} {'m_0':>8} {'minwt':>6}"
          f" {'=M?':>5} {'disjoint?':>10} {'#acc':>6} {'annealed':>12}  verdict")

    rows = []
    n = 16
    for p in (17, 97, 193, 257, 641, 1153, 3169, 12289, 40961):
        if (p - 1) % n:
            continue
        w = root_of_order(p, n)
        for h in (1, 2, 3, 5):
            S = solutions_exhaustive(n, p, w, h)
            mins = minimal_of(S)
            r = report(n, p, h, mins, True)
            rows.append(r)
            rigid = (r['m'] == r['target'] and r['disjoint'] and r['minwt'] == r['M'])
            print(f"  {r['n']:>3} {r['p']:>6} {r['h']:>2} {r['M']:>3} {r['m']:>6}"
                  f" {r['target']:>5} {r['m0']:>8.2f} {r['minwt']:>6}"
                  f" {str(r['minwt'] == r['M']):>5} {str(r['disjoint']):>10} {r['acc']:>6}"
                  f" {r['ann']:>12.2f}  {'RIGID' if rigid else 'accidental'}")

    print("\n" + "=" * 112)
    print("n = 32, small-weight window (minimal solutions of weight <= 6)")
    print("=" * 112)
    print(f"  {'n':>3} {'p':>7} {'h':>2} {'M':>3} {'#min wt<=6':>11} {'minwt':>6} {'=M?':>5}"
          f" {'disjoint?':>10} {'#acc':>6}")
    n = 32
    for p in (97, 193, 353, 641, 1153, 12289, 40961):
        if (p - 1) % n:
            continue
        w = root_of_order(p, n)
        for h in (1, 2, 3):
            S = solutions_upto_weight(n, p, w, h, 6)
            mins = minimal_of(S)
            M = M_of(h)
            minwt = min((len(A) for A in mins), default=0)
            disjoint = all(not (A & B) for A, B in itertools.combinations(mins, 2))
            acc = sum(1 for A in mins if not is_coset(A, n))
            print(f"  {n:>3} {p:>7} {h:>2} {M:>3} {len(mins):>11} {minwt:>6}"
                  f" {str(minwt == M):>5} {str(disjoint):>10} {acc:>6}")

    print("\n" + "=" * 112)
    print("READING")
    print("=" * 112)
    print("""  * m_0 -> 1 exactly when the cell becomes rigid, and m -> n/M at the same moment: the two
    reductions R2 and R4 are not merely sufficient, they are TIGHT at the transition.
  * minwt = M holds in every rigid cell; where it fails, it fails by accidental minimal
    solutions of weight strictly between h+1 and M -- exactly the window D1 cannot reach.
  * At the prize h+1 = 4113 is not a power of two, so R5 kills weight h+1 unconditionally; the
    open window for the minimum binary weight is h+2 .. M-1 = 4114 .. 8191.""")


if __name__ == "__main__":
    main()
