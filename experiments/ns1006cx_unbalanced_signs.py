r"""Unbalanced signs.   Harness for notes/THE_ORTHOCENTRE_THEOREM_20260918.md section 135.
A record of a pair-free set T = (A, eps) is  e_j(T) = sum_r M_r zeta^r,  M_r = N_r^+ - N_r^-  (r mod h): in the direction r there are N_r = N_r^+ + N_r^- subset products,
N_r^+ of them with sign + and N_r^- with sign -; the sign of a product is (prod of the letters eps) * (-1)^(wrap), section 117.
  B1  Lam-Leung at 2^m, as a statement about signs: e_j(T) = 0 iff the signs are BALANCED in every direction (M_r = 0 for all r).  "Unbalanced signs" = the vector M itself
  B2  without frustration nothing cancels: if all subset products in every direction have the same sign (|M_r| = N_r) the record has sum |M_r| = C(t, j); cancellation needs
      both signs in one direction, and the letters alone cannot supply that for j = 1 (one product per direction): e_1 is never balanced
  B3  the census at n = 16 (all 6560 pair-free sets, every interior record): no record is balanced (K1 at this level); the least number of unbalanced directions, and the
      least total imbalance sum |M_r|, by (t, j); the imbalance is palindromic (mirror law) and sum_r M_r^2 is the mean square over the windings (section 124)
  B4  how much the letters can do: for a fixed fold A, the minimum over the 2^t sign choices of the number of unbalanced directions of e_2 -- never 0 (section 51), table by t
"""
import itertools, collections, cmath, math
from math import comb
h = 8; n = 16
def records(A, eps):
    """M[j][r] and N[j][r] (signed and unsigned counts of j-subset products in direction r)"""
    t = len(A); M = [[0] * h for _ in range(t + 1)]; Nn = [[0] * h for _ in range(t + 1)]; M[0][0] = Nn[0][0] = 1
    for a, e in zip(A, eps):
        for j in range(t, 0, -1):
            for r in range(h):
                if Nn[j - 1][r]:
                    k = r + a; s = e
                    if k >= h: k -= h; s = -s
                    M[j][k] += s * M[j - 1][r]; Nn[j][k] += Nn[j - 1][r]
    return M, Nn
def main():
    z = cmath.exp(1j * math.pi / h); table = collections.defaultdict(lambda: [10**9, 10**9, None]); cnt = 0; nofr = 0
    e2min = collections.defaultdict(lambda: 10**9)
    for t in range(1, h + 1):
        for A in itertools.combinations(range(h), t):
            best2 = 10**9
            for eps in itertools.product((1, -1), repeat=t):
                M, Nn = records(A, eps)
                for j in range(1, t):
                    unb = sum(1 for r in range(h) if M[j][r]); tot = sum(abs(x) for x in M[j])
                    assert unb >= 1, "B1/B3: a balanced record"                                   # K1 at n = 16
                    assert M[j] != [0] * h and sum(Nn[j]) == comb(t, j) and all(abs(M[j][r]) <= Nn[j][r] and (M[j][r] - Nn[j][r]) % 2 == 0 for r in range(h))
                    if all(abs(M[j][r]) == Nn[j][r] for r in range(h)): nofr += 1; assert tot == comb(t, j)   # B2: no frustration => no cancellation
                    key = (t, j)
                    if unb < table[key][0]: table[key][0] = unb
                    if tot < table[key][1]: table[key][1] = tot; table[key][2] = (A, eps)
                    cnt += 1
                if t >= 2: best2 = min(best2, sum(1 for r in range(h) if M[2][r])) if t > 2 else best2
                assert sum(1 for r in range(h) if M[1][r]) == t                                     # e_1: one product per direction, never balanced
            if t > 2: e2min[t] = min(e2min[t], best2)
    # mirror law and Parseval on one example
    A, eps = (0, 1, 3, 6), (1, -1, 1, 1); M, Nn = records(A, eps)
    for j in range(1, 4):
        val = [abs(sum(M[j][r] * cmath.exp(1j * math.pi * g * r / h) for r in range(h))) ** 2 for g in range(1, n, 2)]
        assert abs(sum(val) / h - sum(x * x for x in M[j])) < 1e-9
        assert sorted(abs(x) for x in M[j]) == sorted(abs(x) for x in M[4 - j])
    print(f"PASS B1-B3  n = 16: {cnt} records of all pair-free sets and all sign choices: none is balanced; records with no frustrated direction: {nofr} (sum |M_r| = C(t,j) there)")
    print("        least number of unbalanced directions / least total imbalance sum|M_r|, by (t, j):")
    for t in range(2, h + 1):
        print("         t =", t, " ".join(f"j={j}:{table[(t, j)][0]}/{table[(t, j)][1]}" for j in range(1, t)))
    print("PASS B4  best the letters can do for e_2 (least number of unbalanced directions over all folds and sign choices), t = 3..8:", [e2min[t] for t in range(3, h + 1)])
if __name__ == "__main__":
    main()
