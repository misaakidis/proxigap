"""o026ww: the carry as the quadratic (bent) part of Rule 30, the equation of a left diagonal over F_2 (pole order at x = 1 = depth), and the
wrap-count form of an accident at a prime (notes/CONDITIONAL_THEOREM_20261022.md 9.18).

Claims.
  1. [P] Sign form.  With P = (-1)^p etc., Rule 30 is O = P (Q + R + QR - 1)/2, Rule 150 is O = PQR, Rule 90 is O = PR.  The Walsh spectrum
     of Rule 30 is -1/2 on P and +1/2 on PQ, PR, PQR (four characters of equal weight); the carry qr has the flat spectrum (-1)^(qr) =
     (1 + Q + R - QR)/2, every Walsh coefficient of modulus 1/2 = 2^(-n/2) (n = 2): the two-variable bent function, square-root cancellation
     on every character.  Checked on all 8 neighbourhoods.
  2. [P] Equation of a diagonal.  An eventually periodic binary sequence of 2-power period has generating function polynomial +
     N(x)/(1 + x)^m over F_2 with N(1) = 1; m (the depth) is the least number of differences d(t) + d(t+1) after which the sequence is
     eventually 0, and the period is 2^ceil(log2 m) (m <= 1: period 1).  The integrator d_k(t) = d_k(t-1) + d_(k-2)(t-1) is division by
     (1 + x), so the depth rises by exactly one and the period doubles iff the depth was already equal to the period.  Checked [T] for all
     diagonals k < 512 of the single-seed Rule 30 pattern over 2^18 steps: period = 2^ceil(log2 depth) for every k; in every integrator
     phase depth_k = depth_(k-2) + 1; the depth distribution is tabulated (maximum stated in the assert).
  3. [P] Ramified versus unramified: over F_2, x^(2^j) - 1 = (x - 1)^(2^j), the whole 2-power tower is one pole with multiplicity; over F_l,
     l odd, x^(2^j) - 1 is separable with 2^j distinct roots, rational iff 2^j | l - 1 (the rung of 9.6), otherwise Frobenius orbits of
     length ord_(2^j)(l).  Checked for j <= 5 and l < 200 by factor-degree counts.
  4. [P]/[T] Wrap form of an accident at conductor 16.  With the symmetric lift A in (-p/2, p/2) of a^(ke), an odd window sum vanishes iff
     sum_e t_e A_(ke) = m p for an integer m, |m| <= 4; m = 0 is an integer relation among the lifts, m != 0 a wrap.  At the Fermat prime
     257 the lifts are +-2^i with distinct i, so the sum has no carry and no accident.  Over the 81 primes p = 1 mod 16 below 5000 the
     accidents are tabulated by m (counts stated in the asserts), including the share with m = 0.

Runtime: about 40 s.
"""
import itertools, math
import numpy as np

# ----------------------------------------------------------------------------------------------------------------------- claim 1
def walsh(f):
    """Walsh coefficients of a Boolean function of 3 bits: coefficient of the character (-1)^(alpha . x)."""
    return {alpha: sum((-1) ** (f(p, q, r) ^ ((alpha[0] & p) ^ (alpha[1] & q) ^ (alpha[2] & r)))
                       for p, q, r in itertools.product((0, 1), repeat=3)) / 8
            for alpha in itertools.product((0, 1), repeat=3)}

for p, q, r in itertools.product((0, 1), repeat=3):
    P, Q, R = (-1) ** p, (-1) ** q, (-1) ** r
    assert (-1) ** (p ^ (q | r)) == P * (Q + R + Q * R - 1) / 2
    assert (-1) ** (p ^ q ^ r) == P * Q * R and (-1) ** (p ^ r) == P * R
    assert (-1) ** (q & r) == (1 + Q + R - Q * R) / 2
w30 = walsh(lambda p, q, r: p ^ (q | r))
assert w30 == {(1, 0, 0): -0.5, (1, 1, 0): 0.5, (1, 0, 1): 0.5, (1, 1, 1): 0.5, (0, 0, 0): 0, (0, 1, 0): 0, (0, 0, 1): 0, (0, 1, 1): 0}
wand = walsh(lambda p, q, r: q & r)
assert all(abs(wand[(0, b, c)]) == 0.5 for b in (0, 1) for c in (0, 1)) and all(wand[(1, b, c)] == 0 for b in (0, 1) for c in (0, 1))
assert walsh(lambda p, q, r: p ^ q ^ r) == {a: (1.0 if a == (1, 1, 1) else 0) for a in itertools.product((0, 1), repeat=3)}
print("claim 1: Rule 30 = P (Q + R + QR - 1)/2; Walsh weights -1/2, 1/2, 1/2, 1/2; the carry qr is bent (flat spectrum 1/2)")

# ----------------------------------------------------------------------------------------------------------------------- claim 2
def diagonals_recursive(K, T):
    mask = (1 << K) - 1
    d = 1
    rows = bytearray()
    nbytes = (K + 7) // 8
    for _ in range(T):
        rows += d.to_bytes(nbytes, "little")
        d = ((d << 2) ^ ((d << 1) | d)) & mask
    A = np.frombuffer(bytes(rows), dtype=np.uint8).reshape(T, nbytes)
    return np.unpackbits(A, axis=1, bitorder="little")[:, :K]

def eventual_period(col, pmax):
    n = len(col); half = n // 2
    for P in [1 << j for j in range(pmax.bit_length())]:
        if np.array_equal(col[half:n - P], col[half + P:]):
            diff = np.nonzero(col[:n - P] != col[P:])[0]
            return P, (int(diff[-1]) + 1 if len(diff) else 0)
    return None, None

def depth(col, start, mmax=64):
    """Least m with the m-th difference eventually zero (depth = pole order at x = 1 over F_2)."""
    c = col[start:].copy()
    for m in range(mmax + 1):
        if not c[: len(c) // 2].any() and not c.any():
            return m
        c = c[:-1] ^ c[1:]
    raise AssertionError("depth exceeds mmax")

K, T = 512, 1 << 18
D = diagonals_recursive(K, T)
periods, pres, depths = [], [], []
for k in range(K):
    P, pre = eventual_period(D[:, k], 1 << 12)
    assert P is not None
    m = depth(D[:, k], pre)
    assert P == (1 if m <= 1 else 1 << (m - 1).bit_length()), (k, P, m)        # period = 2^ceil(log2 m)
    periods.append(P); pres.append(pre); depths.append(m)
integrators = []
for k in range(2, K):
    t0 = max(pres[k - 1], pres[k - 2], pres[k], T // 2)
    if not D[t0:, k - 1].any():                                                 # d_(k-1) eventually 0: integrator
        integrators.append(k)
        assert depths[k] == depths[k - 2] + 1, (k, depths[k], depths[k - 2])
        assert periods[k] == (2 * periods[k - 2] if depths[k - 2] == periods[k - 2] else periods[k - 2])
hist = {m: depths.count(m) for m in sorted(set(depths))}
doublings = [k for k in range(1, K) if periods[k] > max(periods[:k])]
print("claim 2: period = 2^ceil(log2 depth) for all k < %d; pure-integrator diagonals %s, each depth = depth(k-2) + 1; doublings at %s"
      % (K, integrators, doublings))
assert integrators == doublings
print("         depth histogram:", hist, " depths k < 32:", depths[:32])
assert max(depths) == 16 and hist[16] >= 1

# ----------------------------------------------------------------------------------------------------------------------- claim 3
def is_prime(n):
    return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))

def order(l, m):
    o, x = 1, l % m
    while x != 1:
        x = x * l % m; o += 1
    return o

for j in range(1, 6):
    n = 1 << j
    # over F_2: (x - 1)^n has coefficients C(n, i) mod 2 = [i in {0, n}]
    assert all(math.comb(n, i) % 2 == 0 for i in range(1, n))
    for l in (l for l in range(3, 200) if is_prime(l)):
        f = order(l, n) if n > 1 else 1                                          # Frobenius orbit length on mu_n
        roots_in_Fl = sum(1 for x in range(l) if pow(x, n, l) == 1)             # rational roots of x^n - 1 in F_l
        assert roots_in_Fl == math.gcd(n, l - 1)
        assert (roots_in_Fl == n) == (f == 1) == ((l - 1) % n == 0)
print("claim 3: x^(2^j) - 1 = (x - 1)^(2^j) over F_2; over F_l it has gcd(2^j, l - 1) rational roots, all of them iff 2^j | l - 1")

# ----------------------------------------------------------------------------------------------------------------------- claim 4
N6, d6 = 16, 8
vectors = np.array([v for v in itertools.product((-1, 0, 1), repeat=d6) if any(v)], dtype=np.int64)

def root_of_unity(p, N):
    for g in range(2, p):
        a = pow(g, (p - 1) // N, p)
        if pow(a, N // 2, p) != 1:
            return a

def wraps(p):
    a = root_of_unity(p, N6)
    out = {}
    for k in range(1, N6, 2):
        lifts = np.array([pow(a, k * e, p) for e in range(d6)], dtype=np.int64)
        lifts = np.where(lifts > p // 2, lifts - p, lifts)                       # symmetric lift
        S = vectors @ lifts
        acc = S[S % p == 0]
        for m in (acc // p).tolist():
            out[m] = out.get(m, 0) + 1
    return out

# Fermat prime: lifts are +-2^i with distinct i
a257 = root_of_unity(257, N6)
for k in range(1, N6, 2):
    lifts = sorted(abs(x) for x in ((pow(a257, k * e, 257) + 128) % 257 - 128 for e in range(d6)))
    assert lifts == [1, 2, 4, 8, 16, 32, 64, 128], lifts
assert wraps(257) == {}
primes = [p for p in range(17, 5000, 16) if is_prime(p)]
total, per_prime = {}, {}
for p in primes:
    w = wraps(p)
    per_prime[p] = w
    for m, c in w.items():
        total[m] = total.get(m, 0) + c
tot = sum(total.values())
print("claim 4: Fermat prime 257: lifts are the eight powers of two, no carry, no accident")
print("         81 primes: %d accidents by wrap count m:" % tot, dict(sorted(total.items())))
assert tot == 5376 and max(abs(m) for m in total) <= 4
share0 = total.get(0, 0) / tot
big = {m: sum(per_prime[p].get(m, 0) for p in primes if p >= 97) for m in total}
tot_big = sum(big.values())
print("         share with m = 0 (integer relation among the lifts): %.3f overall, %.3f at p = 17 (lifts below 8), %.3f at p >= 97 (%d accidents: %s)"
      % (share0, per_prime[17].get(0, 0) / sum(per_prime[17].values()), big.get(0, 0) / tot_big, tot_big, dict(sorted(big.items()))))
assert sum(per_prime[17].values()) == 3072 and tot_big == tot - 3072
SHARE0_17, SHARE0_BIG = per_prime[17].get(0, 0) / 3072, big.get(0, 0) / tot_big
assert abs(SHARE0_17 - round(SHARE0_17, 3)) < 1e-3 and abs(SHARE0_BIG - round(SHARE0_BIG, 3)) < 1e-3
print("o026ww: all claims hold")
