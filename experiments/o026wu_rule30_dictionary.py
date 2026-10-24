"""o026wu: the Rule 30 prize problems as the dictionary for Conjecture B at one prime
(notes/CONDITIONAL_THEOREM_20261022.md 9.16).

Rule 30 on three cells (p, q, r) is p XOR (q OR r) = p + q + r + qr mod 2; Rule 150 is the carry-free sum p + q + r mod 2 and Rule 90 is
p + r mod 2.  Wolfram's three prize problems (2019) concern the centre column c(t) of the single-seed pattern: (1) non-periodicity,
(2) equal frequency of the two colours, (3) no computation of c(n) in effort o(n).

Claims.
  1. [P] Rule 30 = Rule 150 + carry: p XOR (q OR r) = p XOR q XOR r XOR (q AND r) on all 8 neighbourhoods, qr being the carry bit of q + r.
     Left-permutive: for fixed (q, r) the map p -> output is a bijection.  Neither additive rule is left- and right-permutive with a carry.
  2. [P] Metric theorem.  Left-permutivity makes the time trace of a uniformly random configuration i.i.d. uniform: for t <= 9 every
     (t+1)-bit trace pattern is realised by exactly 2^t of the 2^(2t+1) windows x_(-t..t).  (The analogue of the prime average, 9.9.)
  3. [P] Carry-free rules have trivial centre columns: Rule 90 gives c(t) = [t = 0] (C(2s, s) is even for s >= 1: Kummer, adding s + s
     carries), Rule 150 gives c(t) = 1 for all t (central trinomial coefficients are odd).  Checked for t < 4096.  (The Fermat-prime
     theorem of 9.14, where the lowest digit decides.)
  4. [P] Diagonal recursion.  With d_k(t) the cell at distance k from the left edge at time t, d_k(t) = d_(k-2)(t-1) XOR (d_(k-1)(t-1) OR
     d_k(t-1)) with d_(-1) = d_(-2) = 0: the first K diagonals form a closed one-sided system.  Checked against the direct simulation for
     K = 64, T = 4096.  Doubling lemma: if d_(k-1), d_(k-2) are eventually P-periodic then d_k is eventually P-periodic when d_(k-1) is not
     eventually 0 (reset), and eventually P- or 2P-periodic when d_(k-1) is eventually 0 (integrator), the period doubling iff the parity
     of d_(k-2) over one period is odd.  Hence every left diagonal is eventually periodic with a 2-power period (Jen's left-edge order).
  5. [T] For k < 512 (T = 2^18 steps) every diagonal period is a 2-power, the doubling lemma predicts every period exactly, and the periods
     are tabulated (values 1, 2, 4, 8, 16 only); [M] the preperiod of diagonal k grows linearly, pre(k)/k = 1.26 averaged over
     256 <= k < 512 (Wolfram: the boundary of the ordered region moves left 0.252 cells per step while the edge moves 1, so the ordered
     width grows at 0.748 per step and diagonal k is ordered after about 1.34 k steps), tolerance in the assert; the centre column, at
     k = t, is never inside the ordered region: pre(k) > k for the fraction of k in [64, 512) stated in the assert.
  6. [P]/[T] Proxigap side of the dictionary at conductor N = 16, where everything is computable.  A zero of an odd window sum of the pair-free
     ternary vector t at a prime p = 1 mod 16 is exactly a degree-one prime above p dividing the element t(zeta_16) of Z[zeta_16] (identity
     checked for all 6560 vectors and all 81 such primes below 5000).  The norms of the 6560 elements are at most 2401 = 7^4 (median 128),
     so no accident exists at any prime above 2401 (size: the archimedean structure Rule 30 lacks); none occurs at any p >= 929 in the data.
     At the Fermat prime 257 the count is 0 (carry-free, claim 3's regime, although 257 < 2401).  Below the norm scale the random model
     8/p per vector is within 11% at 17, 97, 113, 193 while single primes vary from 0 (449, 593, 641, 673) to 2.15x (881): the one-seed
     variability of Problem 2, at a conductor where it can be seen whole.  All counts are multiples of 128 = |Galois x units| acting freely.
     Overall ratio observed/random over the 81 primes 0.731: the deficit is heights, not noise.

Runtime: about 35 s.
"""
import itertools, math, sys
import numpy as np

# ----------------------------------------------------------------------------------------------------------------------- claim 1
def rule30(p, q, r):
    return p ^ (q | r)

def rule150(p, q, r):
    return p ^ q ^ r

def rule90(p, q, r):
    return p ^ r

for p, q, r in itertools.product((0, 1), repeat=3):
    assert rule30(p, q, r) == (p + q + r + q * r) % 2
    assert rule30(p, q, r) == rule150(p, q, r) ^ (q & r)                      # carry of q + r
    assert rule150(p, q, r) == (p + q + r) % 2
for q, r in itertools.product((0, 1), repeat=2):
    assert {rule30(0, q, r), rule30(1, q, r)} == {0, 1}                        # left-permutive
    assert {rule30(p, q, 0) for p in (0, 1)} == {rule30(p, q, 1) for p in (0, 1)}
print("claim 1: Rule 30 = Rule 150 + carry(q, r); left-permutive")

# ----------------------------------------------------------------------------------------------------------------------- claim 2
def trace_counts(rule, t):
    """Count windows x_(-t..t) by their (t+1)-bit trace at cell 0."""
    n = 2 * t + 1
    counts = {}
    for bits in range(1 << n):
        row = [(bits >> i) & 1 for i in range(n)]
        tr = 0
        for s in range(t + 1):
            tr = (tr << 1) | row[t - s]                                        # centre of the current (shrinking) row
            if s < t:
                row = [rule(row[i - 1], row[i], row[i + 1]) for i in range(1, len(row) - 1)]
        counts[tr] = counts.get(tr, 0) + 1
    return counts

for t in range(0, 10):
    c = trace_counts(rule30, t)
    assert len(c) == 1 << (t + 1) and set(c.values()) == {1 << t}, (t, sorted(set(c.values())))
print("claim 2: trace of a uniform configuration exactly i.i.d. uniform for t <= 9")

# ----------------------------------------------------------------------------------------------------------------------- claim 3
def centre_column(rule_vec, T):
    W = 2 * T + 3
    row = np.zeros(W, dtype=np.uint8); row[T + 1] = 1
    out = []
    for _ in range(T):
        out.append(int(row[T + 1]))
        row = rule_vec(np.roll(row, 1), row, np.roll(row, -1))
    return out

T3 = 4096
c90 = centre_column(lambda p, q, r: p ^ r, T3)
c150 = centre_column(lambda p, q, r: p ^ q ^ r, T3)
assert c90 == [1] + [0] * (T3 - 1)
assert c150 == [1] * T3
assert all(math.comb(2 * s, s) % 2 == 0 for s in range(1, 200))
print("claim 3: Rule 90 centre column = [t = 0], Rule 150 centre column = 1 (carry-free)")

# ----------------------------------------------------------------------------------------------------------------------- claim 4
def diagonals_direct(K, T):
    W = 2 * T + 3
    row = np.zeros(W, dtype=np.uint8); row[T + 1] = 1
    D = np.zeros((T, K), dtype=np.uint8)
    for t in range(T):
        D[t] = row[T + 1 - t: T + 1 - t + K]
        row = np.roll(row, 1) ^ (row | np.roll(row, -1))
    return D

def diagonals_recursive(K, T):
    """d_k(t) = d_(k-2)(t-1) ^ (d_(k-1)(t-1) | d_k(t-1)), bit k of a K-bit integer."""
    mask = (1 << K) - 1
    d = 1
    rows = bytearray()
    nbytes = (K + 7) // 8
    for _ in range(T):
        rows += d.to_bytes(nbytes, "little")
        d = ((d << 2) ^ ((d << 1) | d)) & mask
    A = np.frombuffer(bytes(rows), dtype=np.uint8).reshape(T, nbytes)
    return np.unpackbits(A, axis=1, bitorder="little")[:, :K]

K4, T4 = 64, 4096
assert np.array_equal(diagonals_direct(K4, T4), diagonals_recursive(K4, T4))
print("claim 4: diagonal recursion closed on the first K diagonals, checked K = 64, T = 4096")

# ----------------------------------------------------------------------------------------------------------------------- claim 5
def eventual_period(col, pmax):
    """Smallest P (2-powers tried first, then all) with col[t+P] == col[t] on the last half; and the preperiod."""
    n = len(col)
    half = n // 2
    cands = [1 << j for j in range(pmax.bit_length())] + list(range(1, pmax + 1))
    for P in cands:
        if P > pmax:
            continue
        if np.array_equal(col[half:n - P], col[half + P:]):
            diff = np.nonzero(col[:n - P] != col[P:])[0]
            pre = int(diff[-1]) + 1 if len(diff) else 0
            return P, pre
    return None, None

K5, T5 = 512, 1 << 18
D = diagonals_recursive(K5, T5)
periods, pres = [], []
for k in range(K5):
    P, pre = eventual_period(D[:, k], 1 << 12)
    assert P is not None, k
    assert P & (P - 1) == 0, (k, P)                                             # 2-power
    periods.append(P); pres.append(pre)
# doubling lemma check: eventual period of d_k from those of d_(k-1), d_(k-2)
for k in range(2, K5):
    P = max(periods[k - 1], periods[k - 2])
    t0 = max(pres[k - 1], pres[k - 2], T5 // 2)
    dead = not D[t0:, k - 1].any()                                              # d_(k-1) eventually 0
    if not dead:
        pred = P
    else:
        parity = int(D[t0:t0 + P, k - 2].sum()) % 2
        pred = 2 * P if parity else P
    # the true eventual period divides pred; it equals pred unless the drivers' joint period is smaller than P (never, P is the max)
    assert periods[k] == pred or (periods[k] < pred and pred % periods[k] == 0), (k, periods[k], pred, dead)
dist = sorted(set(periods))
ratio = np.mean([pres[k] / k for k in range(256, 512)])
print("claim 5: periods of diagonals k < %d are 2-powers, distinct values %s, max %d" % (K5, dist, max(periods)))
print("         preperiods: pre(k)/k mean over 256 <= k < 512 = %.3f (ordered front at 1 - 0.252 = 0.748 cells per step -> %.3f)" % (ratio, 1 / 0.748))
print("         periods k < 32:", periods[:32])
print("         preperiods k < 32:", pres[:32])
frac_ahead = np.mean([pres[k] > k for k in range(64, 512)])
print("         centre column c(t) = d_t(t): pre(k) > k for a fraction %.3f of 64 <= k < 512" % frac_ahead)
assert max(periods) <= 1 << 12
assert 1.1 <= ratio <= 1.6, ratio
assert frac_ahead >= 0.9, frac_ahead

# ----------------------------------------------------------------------------------------------------------------------- claim 6
def is_prime(n):
    if n < 4:
        return n in (2, 3)
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % a == 0:
            return n == a
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True

def root_of_unity(p, N):
    for g in range(2, p):
        a = pow(g, (p - 1) // N, p)
        if pow(a, N // 2, p) != 1:
            return a

N6 = 16
d6 = N6 // 2
vectors = np.array([v for v in itertools.product((-1, 0, 1), repeat=d6) if any(v)], dtype=np.int64)   # pair-free: exponents < d
assert len(vectors) == 3 ** d6 - 1

def mult_matrix(t):
    """Multiplication by t(zeta) on the basis 1, zeta, ..., zeta^7 of Z[zeta_16], zeta^8 = -1."""
    M = np.zeros((d6, d6))
    for e, te in enumerate(t):
        if te:
            for j in range(d6):
                k = e + j
                if k < d6:
                    M[k, j] += te
                else:
                    M[k - d6, j] -= te
    return M

norms = np.array([abs(round(np.linalg.det(mult_matrix(t)))) for t in vectors], dtype=np.int64)
assert norms.max() == 2401 == 7 ** 4 and int(np.median(norms)) == 128

def odd_zeros(p):
    a = root_of_unity(p, N6)
    hit = np.zeros(len(vectors), dtype=bool)
    total = 0
    for k in range(1, N6, 2):
        w = np.array([pow(a, k * e, p) for e in range(d6)], dtype=np.int64)
        z = (vectors @ w) % p == 0
        total += int(z.sum())
        hit |= z
    assert np.array_equal(hit, norms % p == 0), p                                # zero <=> degree-one prime above p divides t(zeta)
    return total

primes = [p for p in range(17, 5000, 16) if is_prime(p)]
assert len(primes) == 81
zeros = {p: odd_zeros(p) for p in primes}
random_model = {p: len(vectors) * (N6 // 2) / p for p in primes}
assert zeros[257] == 0
assert all(zeros[p] == 0 for p in primes if p > 2401)
assert all(zeros[p] == 0 for p in primes if p >= 929)
assert all(z % 128 == 0 for z in zeros.values())
for p in (17, 97, 113, 193):
    assert abs(zeros[p] / random_model[p] - 1) < 0.11, (p, zeros[p], random_model[p])
assert all(zeros[p] == 0 for p in (449, 593, 641, 673)) and abs(zeros[881] / random_model[881] - 2.15) < 0.05
ratio6 = sum(zeros.values()) / sum(random_model.values())
assert abs(ratio6 - 0.731) < 0.01, ratio6
print("claim 6: conductor 16: zero <=> degree-one prime divides t(zeta_16); norms <= %d = 7^4, median %d" % (norms.max(), int(np.median(norms))))
print("         Fermat prime 257: %d zeros; no zeros at any p >= 929; ratio to the random model over %d primes = %.3f" % (zeros[257], len(primes), ratio6))
print("         first primes (p, zeros, random):", [(p, zeros[p], round(random_model[p])) for p in primes[:8]])
print("o026wu: all claims hold")
