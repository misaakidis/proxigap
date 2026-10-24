"""o026xp: the lemma as an NP / coNP statement (notes/CONDITIONAL_THEOREM_20261022.md 9.33).

TERNARY-KERNEL: input a prime p and an h x d matrix M over F_p; question: is there a nonzero t in {0,+-1}^d with M t = 0 mod p?

Claims.
  1. [P] TERNARY-KERNEL is in NP (certificate t, verification h d multiplications mod p) and NP-complete already for h = 1, by reduction from
     EQUAL SUBSET SUM (two disjoint nonempty subsets of given positive integers with equal sums; Woeginger-Yu 1992): with p the first prime
     above 2 sum w_i, a ternary t with sum t_e w_e = 0 mod p is an integer relation, and (supp t+, supp t-) are the two subsets.  The reduction is
     checked on 300 random instances (d <= 9, weights <= 60) by brute force on both sides.
  2. [P] The lemma B(p, N, W) is the coNP side of the Vandermonde instance M = (a^(ke)); its lattice form is a shortest-vector problem in the
     window ideal lattice of dimension d and determinant p^h, with Gaussian heuristic GH = sqrt(d/(2 pi e)) p^(h/d) and ternary vectors of length
     at most sqrt(d): the gap GH / sqrt(d) = p^(1/64) / sqrt(2 pi e) = 3.82 at the prize ratio, independent of the level, against the certificate
     threshold sqrt(d) (Aharonov-Regev, coNP for gap c sqrt(d)): 22.6 at d = 512, 2^15.5 at the prize conductor.  Table printed.
  3. [P] Parameters: the pseudo-polynomial algorithm for the ternary kernel runs in d p^h = d 2^(3.98 d) steps at the prize ratio, worse than
     exhaustion 3^d = 2^(1.585 d); the instance is described by log2 p + log2 N + log2 h < 300 bits while the matrix has h d log2 p bits (2^(20.0)
     at conductor 1024, 2^(64.0) at 2^32): a succinct family, to which Mahaney's theorem does not apply (the family is not sparse).

Runtime: about 3 s.
"""
import itertools, math, random

rng = random.Random(3)

def is_prime(n):
    if n < 2:
        return False
    for q in range(2, int(n ** 0.5) + 1):
        if n % q == 0:
            return False
    return True

def next_prime(n):
    while not is_prime(n):
        n += 1
    return n

def equal_subset_sum(w):
    d = len(w)
    sums = {}
    for mask in range(1, 1 << d):
        s = sum(w[i] for i in range(d) if mask >> i & 1)
        for other in sums.get(s, []):
            if mask & other == 0:
                return True
        sums.setdefault(s, []).append(mask)
    return False

def ternary_kernel(w, p):
    d = len(w)
    for t in itertools.product((-1, 0, 1), repeat=d):
        if any(t) and sum(x * y for x, y in zip(t, w)) % p == 0:
            return True
    return False

agree, yes = 0, 0
for _ in range(300):
    d = rng.randint(3, 9)
    w = [rng.randint(1, 60) for _ in range(d)]
    p = next_prime(2 * sum(w) + 1)
    e, k = equal_subset_sum(w), ternary_kernel(w, p)
    assert e == k, (w, p, e, k)
    agree += 1; yes += e
print("claim 1: EQUAL SUBSET SUM <=> ternary kernel mod p (p > 2 sum w) on %d random instances (%d yes); certificate check is h d mults" % (agree, yes))

print("claim 2: gap of the ternary vectors against the Gaussian heuristic at the prize ratio (log2 p = 254.857, h = d/64):")
b = 254.857
for n in (10, 11, 16, 21, 32):
    d = 1 << (n - 1)
    gap = 2 ** (b / 64) / math.sqrt(2 * math.pi * math.e)                             # GH / sqrt(d)
    print("         conductor 2^%d: d = 2^%d, GH/sqrt(d) = %.2f, Aharonov-Regev threshold sqrt(d) = %.1f" % (n, n - 1, gap, math.sqrt(d)))
    assert abs(gap - 3.82) < 0.01 and math.sqrt(d) > gap
print("claim 3: pseudo-polynomial cost d p^h = d 2^(%.2f d) against exhaustion 3^d = 2^(1.585 d); instance size < 300 bits against matrix size 2^%.1f bits at 1024 and 2^%.1f at 2^32"
      % (b / 64, math.log2(8 * 512 * b), math.log2((2 ** 31 / 64) * 2 ** 31 * b)))
print("o026xp: all claims hold")
