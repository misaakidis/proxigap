"""o026yb: the algebra that contains the carries, and its cellular automaton (notes/CONDITIONAL_THEOREM_20261022.md 9.41).

Additive algebra (no carries): A_d = F_2[z]/(1+z)^d = Z[zeta_N]/(2), N = 2d, the ring of Rule 60.  Carry algebra: its 2-adic lift
C_d = Z_2[zeta_N] = Z_2[pi]/(E(pi)), pi = 1 - zeta, E Eisenstein of degree d (the Witt lift of A_d).  Every element has a unique expansion
sum_i x_i pi^i with digits x_i in {0, 1}; the carries are the structure constant 2 = pi^d u, u a unit.

Claims (N = 16, d = 8, digits modulo pi^M with M = 48; exact arithmetic in Z[zeta_16]).
  1. [P] 2 = pi^d u with u = prod over odd k < N of [k]_zeta = prod (1 - zeta^k)/(1 - zeta), the product of the odd q-integers (cyclotomic units),
     since prod over odd k of (1 - zeta^k) = Phi_N(1) = 2.  The pi-adic digits of u are printed: the carry pattern of the ramified place.
  2. [P] Digit expansion: every element of Z[zeta]/pi^M has a unique {0,1}-digit string (division by pi is exact iff the coefficient sum is even),
     checked on 300 random elements by expansion and re-synthesis.
  3. [P] The carry rule: adding two digit strings position by position, a digit sum of 2 at position i is replaced by the pattern u starting
     at position i + d; the result equals the digit expansion of the exact sum (300 random pairs).  For d = 1 (Z_2, u = 1) this is binary addition.
  4. [P]/[T] The automaton: multiplication by 3 = 1 + 2 = 1 + pi^d u, i.e. x -> x + (u x shifted by d), Rule 60 at distance d plus carries.  For d = 1
     it is Wolfram's digits-of-3^n system.  In C_8 the digit string of 3^t for t < 128: digit i is periodic in t with a 2-power period that grows
     with i (the structured low digits, the Rule 30 left edge), printed for i < 48; the density of ones of the digit strings is printed.
  5. [P] Rule 30 is a full adder with the carry folded back: p xor (q or r) = (p + q + r mod 2) xor qr, the sum bit of the three-input add with the
     two-input carry qr added into the digit instead of propagated; the carry algebra propagates it d positions up.

Runtime: about 2 s.
"""
import itertools, math, random
import numpy as np

N, d, M = 16, 8, 48
rng = random.Random(4)

def zadd(x, y):
    return [a + b for a, b in zip(x, y)]
def zneg(x):
    return [-a for a in x]
def zmul(x, y):
    out = [0] * d
    for i, xi in enumerate(x):
        if xi:
            for j, yj in enumerate(y):
                if yj:
                    k = i + j
                    if k < d:
                        out[k] += xi * yj
                    else:
                        out[k - d] -= xi * yj
    return out
def zpow(x, n):
    r = [1] + [0] * (d - 1)
    for _ in range(n):
        r = zmul(r, x)
    return r
def zeta_pow(e):
    v = [0] * d; e %= N
    if e < d:
        v[e] = 1
    else:
        v[e - d] = -1
    return v
ONE = [1] + [0] * (d - 1)
ZETA = zeta_pow(1)
PI = zadd(ONE, zneg(ZETA))                                                              # 1 - zeta
def div_pi(a):
    """b with (1 - zeta) b = a; requires sum(a) even."""
    s = sum(a)
    assert s % 2 == 0, "not divisible by pi"
    b = [0] * d
    b[0] = (a[0] - sum(a[1:])) // 2
    for j in range(1, d):
        b[j] = b[j - 1] + a[j]
    assert zmul(PI, b) == a
    return b
def digits(x, M):
    """pi-adic digits x_0..x_(M-1) in {0,1} of x (exact), and the remainder x_M with x = sum x_i pi^i + pi^M x_M."""
    out = []
    for _ in range(M):
        bit = sum(x) % 2
        out.append(bit)
        x = div_pi(zadd(x, zneg(ONE)) if bit else x)
    return out, x
def synth(digs):
    x = [0] * d; p = ONE
    for b in digs:
        if b:
            x = zadd(x, p)
        p = zmul(p, PI)
    return x
def mod_piM(x, M):
    digs, _ = digits(x, M)
    return digs

# ---- claim 1: 2 = pi^d u, u = prod of odd q-integers
u = ONE
for k in range(1, N, 2):
    qk = [0] * d
    for j in range(k):                                                                  # [k]_zeta = 1 + zeta + ... + zeta^(k-1)
        qk = zadd(qk, zeta_pow(j))
    u = zmul(u, qk)
assert zmul(zpow(PI, d), u) == [2] + [0] * (d - 1)
udig, _ = digits(u, M)
print("claim 1: 2 = pi^%d u, u = prod_(k odd) [k]_zeta; pi-adic digits of u:" % d, "".join(map(str, udig)))
assert udig[0] == 1

# ---- claim 2: unique digit expansion
for _ in range(300):
    x = [rng.randint(-50, 50) for _ in range(d)]
    digs, rem = digits(x, M)
    assert synth(digs) == zadd(x, zneg(zmul(zpow(PI, M), rem)))
print("claim 2: pi-adic {0,1} digit expansion exact and unique mod pi^%d on 300 random elements" % M)

# ---- claim 3: the carry rule
def add_digits(xd, yd, M):
    """schoolbook addition of pi-adic digit strings with the carry pattern u injected d positions up."""
    acc = [a + b for a, b in zip(xd, yd)] + [0] * (M + 2 * d)
    out = []
    i = 0
    while i < M:
        v = acc[i]
        if v >= 2:
            q, r = divmod(v, 2)
            acc[i] = r
            for j, ub in enumerate(udig):                                             # 2 pi^i = pi^(i+d) u
                if i + d + j < len(acc):
                    acc[i + d + j] += q * ub
            v = r
        out.append(v); i += 1
    return out
for _ in range(300):
    x = [rng.randint(-30, 30) for _ in range(d)]; y = [rng.randint(-30, 30) for _ in range(d)]
    xd, _ = digits(x, M); yd, _ = digits(y, M)
    sd, _ = digits(zadd(x, y), M)
    assert add_digits(xd, yd, M)[:M - 2 * d] == sd[:M - 2 * d], "carry rule"
print("claim 3: digit addition with carries jumping %d positions as the pattern of u reproduces the exact sum (300 pairs)" % d)

# ---- claim 4: the x3 automaton
rows = []
x = ONE
for t in range(128):
    rows.append(digits(x, M)[0])
    x = [3 * c for c in x]
R = np.array(rows, dtype=np.int64)                                                      # 128 x M: digit i of 3^t
def period(col):
    for P in (1, 2, 4, 8, 16, 32, 64):
        if np.array_equal(col[:-P], col[P:]):
            return P
    return None
periods = [period(R[:, i]) for i in range(M)]
assert all(p is not None for p in periods) and all(p & (p - 1) == 0 for p in periods)
print("claim 4: digits of 3^t in C_%d: period in t of digit i, i < %d:" % (d, M), periods)
print("         density of ones in the digit strings of 3^t: %.3f; Z_2 case (d = 1): 3^t mod 2^k has period 2^(k-2)" % R.mean())
assert all(pow(3, 1 << (k - 2), 1 << k) == 1 for k in range(3, 12))
# ---- claim 5
for p_, q_, r_ in itertools.product((0, 1), repeat=3):
    assert (p_ ^ (q_ | r_)) == (((p_ + q_ + r_) % 2) ^ (q_ & r_))
print("claim 5: Rule 30 = sum bit of p + q + r xor the two-input carry qr: a full adder with the carry folded back into the digit")
print("o026yb: all claims hold")
